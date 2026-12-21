"""The stage2-scan report job (spec §8.4, §6.3): apply a scan result in PR or rescan mode.

It runs with if: always(), so a failed, cancelled or timed-out scan job still produces an
`error` here and no PR is left at stage2:scanning. A `declined` scan (the agent refused to review,
decision 63) never passes: a rescan is retried soon, a PR goes back in the queue until its scans
run out.
"""

from __future__ import annotations

import datetime as dt
import json
import os
from dataclasses import dataclass
from pathlib import Path

from . import approvals, blocklist, lifecycle, messages, safety_check, store, validate
from .gate import (
    DECLINED,
    NO_VERDICT_TITLE,
    STAGE1,
    STAGE2,
    WAITING,
    latest_check,
    stage2_marker,
)
from .lifecycle import DECAY, LISTED, PULLED
from .sync import pin

NO_WORK = "no work"                      # safety_check.review's decline_signal for a session that showed no work
NO_VERDICT_LEAD = "**Gemini finished without a verdict**"
DECLINE_RETRY = dt.timedelta(hours=2)    # a declined rescan is tried again this soon,
DECLINE_QUICK_TRIES = 3                  # until it has declined this many times in a row;
ERROR_RETRY = dt.timedelta(hours=24)     # then it waits as long as after an error
ERROR_QUIET_TRIES = 3                    # a rescan that couldn't finish is retried quietly, DECLINE_RETRY apart, and
                                         # opens a triage note only on this many in a row (decision 71)
PROVIDER_QUICK_TRIES = 3                 # a review Google cancelled itself (an agent outage) never counts against the
                                         # port or opens a note: a rescan retries DECLINE_RETRY apart this many times,
                                         # then ERROR_RETRY apart until the agent works again (decision 72)
UNCHANGED_FLAG_TRIES = 1                 # a rescan flagged only on files unchanged since the last pass is retried
                                         # quietly this many times, DECLINE_RETRY apart, before it flags (decision 74)
PROVIDER_PR_TRIES = 6                    # a PR goes back in the queue this many times in a row for it, then such
                                         # endings count like any other unfinished review


@dataclass
class Inputs:
    mode: str
    pr: int | None
    head_sha: str | None
    linked_repo: str
    linked_commit: str
    entry_id: str | None
    repo_id: int
    base_commit: str | None
    counted: bool

    @classmethod
    def from_env(cls) -> "Inputs":
        env = os.environ
        mode = validate.choice(env.get("INPUT_MODE"), ("pr", "rescan"), "mode")
        return cls(
            mode=mode,
            pr=validate.pr_number(env.get("INPUT_PR")) if mode == "pr" else None,
            head_sha=validate.sha(env.get("INPUT_HEAD_SHA")) if mode == "pr" else None,
            linked_repo=validate.repo_name(env.get("INPUT_LINKED_REPO")),
            linked_commit=validate.sha(env.get("INPUT_LINKED_COMMIT")),
            entry_id=validate.entry_id(env.get("INPUT_ENTRY_ID")) if env.get("INPUT_ENTRY_ID") else None,
            repo_id=validate.positive_int(env.get("INPUT_REPO_ID"), "repo id"),
            base_commit=validate.sha(env.get("INPUT_BASE_COMMIT")) if mode == "rescan" else None,
            counted=validate.boolean(env.get("INPUT_COUNTED", "false")),
        )

    @property
    def external_id(self) -> str:
        return f"{self.repo_id}@{self.linked_commit}"

    @property
    def repo_url(self) -> str:
        return f"https://github.com/{self.linked_repo}"


def load_outcome(path: Path, scan_result: str, policy: dict) -> dict:
    """Read the scan artifact. Anything missing or malformed is an error."""
    if scan_result != "success" or not path.is_file():
        return {"result": "error", "reason": f"the scan job ended {scan_result or 'without a result'}"}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError:
        return {"result": "error", "reason": "the scan artifact couldn't be read"}
    if not isinstance(data, dict):
        return {"result": "error", "reason": "the scan artifact couldn't be read"}
    result = data.get("result")
    if result == "deferred":
        return {"result": "deferred", "reason": data.get("reason", "")}
    if result == "declined":
        # The agent refused to review, or finished without a verdict and without showing any work (the "no work"
        # signal, which can't tell the two apart). Whatever else the artifact holds, this is never a pass.
        diagnostics = data.get("diagnostics") if isinstance(data.get("diagnostics"), dict) else {}
        signal = NO_WORK if diagnostics.get("decline_signal") == NO_WORK else "wording"
        return {"result": "declined", "reason": str(data.get("reason") or "")[:safety_check.EXCERPT_CHARS],
                "session_url": data.get("session_url"), "minutes": data.get("minutes"), "signal": signal}
    text = json.dumps(data.get("verdict")) if data.get("verdict") else None
    verdict, problem = safety_check.check_verdict(text, safety_check.verdict_schema())
    out = {"result": "error", "reason": data.get("reason") or problem, "session_url": data.get("session_url"),
           "minutes": data.get("minutes")}
    diagnostics = data.get("diagnostics") if isinstance(data.get("diagnostics"), dict) else {}
    if diagnostics.get("provider") is True:
        out["provider"] = True  # Google cancelled the review itself (an agent outage); dropped again on a verdict
    if verdict is not None:
        threshold = int(policy["stage2"]["confidence_threshold"])
        out.update(result=safety_check.decide(verdict, threshold), verdict=verdict, reason="")
        out.pop("provider", None)
    return out


def no_work(outcome: dict) -> bool:
    """A `declined` result on the no-work signal: the agent finished without a verdict and without showing any
    work. Calibration showed working sessions may show only their messages, so that may not be a refusal at
    all, and it's never worded as one."""
    return outcome.get("signal") == NO_WORK


def decline_summary(outcome: dict) -> str:
    if no_work(outcome):
        lead = (f"{NO_VERDICT_LEAD} and without showing any work on the repository; it may have declined, or just "
                "not printed its verdict. Its last message (untrusted text):")
    else:
        lead = "Gemini declined to review this repository, so there is no verdict. Its reply (untrusted text):"
    return "\n".join([lead, "", validate.fence(outcome.get("reason") or "(no message)")])


def verdict_summary(outcome: dict, threshold: int) -> str:
    if outcome.get("result") == "declined":
        return decline_summary(outcome)
    verdict = outcome.get("verdict")
    if not verdict:
        return f"No valid verdict: {validate.md_inline(outcome.get('reason') or 'unknown error', 300)}"
    lines = [f"**Confidence:** {verdict['safe_confidence']} (threshold {threshold})",
             f"**Steering attempt:** {'yes' if verdict['steering_attempt'] else 'no'}", "",
             "Summary from the automated review (untrusted text):", "", validate.fence(verdict.get("summary", "")), ""]
    findings = verdict.get("findings") or []
    cleared = outcome.get("approved_files") or []
    if cleared:
        files = ", ".join(f"`{validate.md_inline(f['path'], 200)}` (SHA-256 `{f['sha256'][:12]}`)" for f in cleared)
        lines += ["", f"**Passed on approved files:** every finding above info is on a file the curator approved "
                      f"with these exact bytes: {files}.", ""]
    if findings:
        rows = []
        for f in findings[:50]:
            where = f.get("file", "") + (f":{f['line']}" if f.get("line") is not None else "")
            rows.append(f"- [{f.get('severity')}] {where} ({f.get('category', '')}): {f.get('explanation', '')}")
        lines += ["Findings (untrusted text):", "", validate.fence("\n".join(rows))]
    else:
        lines.append("No findings.")
    return "\n".join(lines)


def triage_body(inputs: Inputs, outcome: dict, threshold: int, what: str) -> str:
    session = outcome.get("session_url")
    return "\n".join([
        f"**{what}** for `{inputs.entry_id}` ({inputs.linked_repo} at `{inputs.linked_commit}`).", "",
        verdict_summary(outcome, threshold), "",
        f"Scan session (opens for the owner's account only): {session}" if session else "No scan session link.",
        "", "Kill switch actions: `restore` (relist or resume rescans at the current pin), "
            "`approve` (accept the flagged commit), `pull`, `takedown`.",
    ])


def decline_body(inputs: Inputs, outcome: dict, declines: int, retry_at: dt.datetime) -> str:
    """The triage note for a declined rescan (spec §6.3)."""
    session = outcome.get("session_url")
    when = store.iso(retry_at)
    where = f"the new commit of `{inputs.entry_id}` ({inputs.linked_repo} at `{inputs.linked_commit}`)"
    if no_work(outcome):
        headline = (f"{NO_VERDICT_LEAD} on {where}, and without showing any work on the repository; it may have "
                    "declined, or just not printed its verdict.")
        quoted = "Gemini's last message (untrusted text):"
    else:
        headline, quoted = f"**Gemini declined to review** {where}.", "Gemini's reply (untrusted text):"
        headline += " This note stays open even if a later try passes, so you can look at the refusal."
    tries = f"{declines} {'try' if declines == 1 else 'tries'} in a row without a verdict"
    if declines < DECLINE_QUICK_TRIES:
        plan = (f"This happens now and then. The rescan will try again after {when} ({tries}). The entry stays "
                "listed at the commit already reviewed; nothing to do.")
    else:
        plan = (f"That's {tries}, so it now waits a day between tries: the next is after {when}. You may want to "
                "look: open the session below, or review the commit yourself. The entry stays listed at the commit "
                "already reviewed. Kill switch `rescan` resets the count and tries again at once; it changes nothing "
                "else.")
    return "\n".join([
        headline, "", plan, "", quoted, "",
        validate.fence(outcome.get("reason") or "(no message)"), "",
        f"Scan session (opens for the owner's account only): {session}" if session else "No scan session link.",
    ])


def apply_rescan_flag(rt, state: store.State, inputs: Inputs, outcome: dict, threshold: int) -> None:
    """The rescan-mode flag effects (spec §6.3), also used for a PR flag on a same-repo edit."""
    entry_id = inputs.entry_id
    health = state.health_record(entry_id)
    health["flagged_commit"] = inputs.linked_commit
    health["flagged_files"] = approvals.flagged_files(outcome.get("verdict")) or []
    health["rescan_hold"] = True
    health["scan_declines"] = 0  # the agent did review this commit
    health["scan_errors"] = 0
    health["scan_unchanged_flags"] = 0
    health["scan_refused"] = False
    blocklist.add_flag(state, rt.salt, inputs.repo_id)
    record = state.lifecycle[entry_id]
    if not record.get("owner_approved") and record.get("status") == LISTED:
        lifecycle.transition(state, entry_id, PULLED, "stage2")
        what = "Automated review flagged a new commit; the entry was pulled"
    elif record.get("status") == DECAY:
        what = "Automated review flagged the commit its repo came back with; the entry stays on the Unavailable ports record"
    else:
        what = "Automated review flagged a new commit; the entry stays listed at the commit you reviewed"
    rt.upsert_triage(entry_id, triage_body(inputs, outcome, threshold, what))


def run(rt, inputs: Inputs, outcome: dict) -> tuple[str, list[int]]:
    """Apply the result. Returns (result, PR numbers for the merge step)."""
    threshold = int(rt.policy["stage2"]["confidence_threshold"])
    outcome = clear_approved(rt, inputs, outcome)
    result = outcome["result"]
    if inputs.mode == "rescan":
        rescan(rt, inputs, outcome, threshold)
        return result, []
    return result, pr_mode(rt, inputs, outcome, threshold)


def clear_approved(rt, inputs: Inputs, outcome: dict) -> dict:
    """A flag whose findings above low are all on files the curator approved, byte for byte, is a pass
    (decision 62). A changed file, any other finding or any failure to check keeps the flag."""
    if outcome.get("result") != "flag":
        return outcome
    state = store.State.load(rt.root)
    cleared = approvals.clearance(state, inputs.entry_id, inputs.repo_id, inputs.linked_repo, inputs.linked_commit,
                                  outcome.get("verdict"), rt.policy, rt.http)
    if cleared is None:
        return outcome
    rt.summary(f"Flag cleared: {len(cleared)} curator-approved file(s) with unchanged SHA-256.")
    return {**outcome, "result": "pass", "approved_files": cleared}


def pr_mode(rt, inputs: Inputs, outcome: dict, threshold: int) -> list[int]:
    number = inputs.pr
    result = outcome["result"]
    pr = rt.gh.pr(number)
    labels = {label["name"] for label in pr.get("labels") or []}
    bot_state = messages.read_state(messages.find_bot_comment(rt, number))
    mine = bot_state.get("scanning") in (None, inputs.external_id)
    increment = 1 if inputs.counted and result in ("pass", "flag") else 0  # a decline or an error isn't their fault
    scans = int(bot_state.get("scans") or 0) + increment
    clear_scanning = {"scanning": None} if mine else {}

    def swap(remove: tuple[str, ...], add: tuple[str, ...]) -> None:
        for label in remove:
            if label in labels:
                rt.gh.remove_label(number, label)
        rt.gh.add_labels(number, [a for a in add if a not in labels])

    if result == "deferred":
        if pr.get("state") == "open" and mine:
            swap(("stage2:scanning",), ("stage2:queued",))
        return []
    if result == "declined":
        return _pr_declined(rt, inputs, outcome, pr, bot_state, scans, mine, swap)
    if result == "flag":
        _record_flag(rt, inputs, outcome, threshold)
    if pr.get("state") != "open":
        messages.upsert(rt, number, scans=scans, **clear_scanning)
        return []
    head = pr["head"]["sha"]
    current = (latest_check(rt, head, STAGE1) or {}).get("external_id")
    summary = verdict_summary(outcome, threshold)

    if result == "pass":
        confidence = outcome["verdict"]["safe_confidence"]
        passed = dict(bot_state.get("passed") or {})
        passed[inputs.external_id] = confidence
        if current != inputs.external_id:
            if mine:
                swap(("stage2:scanning",), ("stage2:queued",))
            messages.upsert(rt, number, scans=scans, passed=passed, **clear_scanning)
            return []
        title = (f"Passed: confidence {confidence}, findings only on curator-approved files"
                 if outcome.get("approved_files") else f"Passed: confidence {confidence} (threshold {threshold})")
        rt.gh.create_check(head, STAGE2, conclusion="success", title=title,
                           summary=summary + "\n\n" + stage2_marker(kind="scan", confidence=confidence),
                           external_id=inputs.external_id)
        swap(("stage2:scanning", "stage2:queued"), ("stage2:pass",))
        messages.upsert(rt, number, scans=scans, passed=passed, **clear_scanning)
        return [number]

    if result == "flag":
        rt.gh.create_check(head, STAGE2, conclusion="failure", title=WAITING,
                           summary=summary + "\n\n" + stage2_marker(
                               kind="result", result="flag", files=approvals.flagged_files(outcome.get("verdict")) or []),
                           external_id=inputs.external_id)
        swap(("stage2:scanning", "stage2:queued", "stage2:pass"), ("stage2:flagged", "needs-owner"))
        name = _entry_name(rt, inputs)
        pointers = messages.flag_pointers(outcome.get("verdict"))
        text = messages.render("flag", rt.root, name=name, repo=inputs.linked_repo, pointers=pointers, rows=[])
        messages.upsert(rt, number, text, scans=scans, flagged=inputs.external_id, flag_pointers=pointers,
                        flag_repo=inputs.linked_repo, **clear_scanning)
        return []

    if not mine or current != inputs.external_id:
        # A newer scan was dispatched, or the PR now links another commit and is queued again.
        messages.upsert(rt, number, scans=scans, **clear_scanning)
        return []
    # The review didn't finish (timeout, Google stopping it, a dropped connection). That isn't the contributor's
    # doing and usually works on a later try, so the PR goes back in the queue, an hour later, until it has had
    # per_pr_max_scans errors (counted on their own, `owner:scan` or not, so it can't loop); only then does the
    # curator hear about it (decision 71). Nothing is merged without a passing review.
    provider = int(bot_state.get("provider_errors") or 0) + 1 if outcome.get("provider") else 0
    if provider and provider <= PROVIDER_PR_TRIES:
        # Google cancelled the review itself (decision 72): back in the queue an hour later, not counted.
        swap(("stage2:scanning",), ("stage2:queued",))
        messages.upsert(rt, number, scans=scans, provider_errors=provider, errored_at=store.iso(store.utcnow()),
                        **clear_scanning)
        rt.summary(f"#{number}: Google cancelled the review on its side; back in the queue, not counted "
                   f"({provider} in a row).")
        return []
    errors = int(bot_state.get("errors") or 0) + 1
    errored = {"errors": errors, "errored_at": store.iso(store.utcnow()), "provider_errors": provider}
    if errors < int(rt.policy["stage2"]["per_pr_max_scans"]):
        swap(("stage2:scanning",), ("stage2:queued",))
        messages.upsert(rt, number, scans=scans, **errored, **clear_scanning)
        rt.summary(f"#{number}: the review didn't finish ({outcome.get('reason') or 'no reason'}); back in the "
                   f"queue ({errors} in a row).")
        return []
    rt.gh.create_check(head, STAGE2, conclusion="failure", title="Safety check error; waiting for the curator",
                       summary=summary + "\n\n" + stage2_marker(kind="result", result="error"),
                       external_id=inputs.external_id)
    swap(("stage2:scanning", "stage2:queued"), ("needs-owner",))
    messages.upsert(rt, number, messages.render("owner-review", rt.root, name=_entry_name(rt, inputs)),
                    scans=scans, **errored, **clear_scanning)
    return []


def _pr_declined(rt, inputs: Inputs, outcome: dict, pr: dict, bot_state: dict, scans: int, mine: bool,
                 swap) -> list[int]:
    """The agent declined to review. That isn't the contributor's doing, so it isn't charged to their scans; the
    PR goes back in the queue while it has had fewer than `per_pr_max_scans` declines (counted on their own,
    `owner:scan` or not, so it can't loop forever), then the curator decides."""
    number = inputs.pr
    max_scans = int(rt.policy["stage2"]["per_pr_max_scans"])
    # The count and time live in the bot comment, so pushes can't reset them: the dispatcher holds a PR at the
    # cap (as it does at the scan cap) and waits an hour after each decline before sending it back to the agent.
    declined = {"declines": int(bot_state.get("declines") or 0) + 1, "declined_at": store.iso(store.utcnow()),
                "decline_signal": NO_WORK if no_work(outcome) else "wording"}  # how the dispatcher words its limit
    declines = declined["declines"]
    clear_scanning = {"scanning": None} if mine else {}
    head = pr["head"]["sha"]
    if (pr.get("state") != "open" or not mine
            or (latest_check(rt, head, STAGE1) or {}).get("external_id") != inputs.external_id):
        # Closed, a newer scan was dispatched, or the PR now links another commit and is queued again.
        messages.upsert(rt, number, scans=scans, **declined, **clear_scanning)
        return []
    if declines < max_scans:
        swap(("stage2:scanning",), ("stage2:queued",))
        messages.upsert(rt, number, scans=scans, **declined, **clear_scanning)
        what = "finished without a verdict" if no_work(outcome) else "declined to review"
        rt.summary(f"#{number}: Gemini {what}; back in the queue ({declines} in a row).")
        return []
    rt.gh.create_check(head, STAGE2, conclusion="failure", title=NO_VERDICT_TITLE if no_work(outcome) else DECLINED,
                       summary=decline_summary(outcome) + "\n\n" + stage2_marker(kind="result", result="declined"),
                       external_id=inputs.external_id)
    swap(("stage2:scanning", "stage2:queued"), ("needs-owner",))
    messages.upsert(rt, number, messages.render("owner-review", rt.root, name=_entry_name(rt, inputs)),
                    scans=scans, **declined, **clear_scanning)
    return []


def _entry_name(rt, inputs: Inputs) -> str:
    entries, _ = store.load_entries(rt.root)
    if inputs.entry_id and inputs.entry_id in entries:
        return entries[inputs.entry_id].get("name", inputs.entry_id)
    return inputs.entry_id or inputs.linked_repo


def _record_flag(rt, inputs: Inputs, outcome: dict, threshold: int) -> None:
    """PR-mode flag: remember the repo; a same-repo edit of a listed entry gets the rescan effects."""
    def mutate() -> None:
        state = store.State.load(rt.root)
        blocklist.add_flag(state, rt.salt, inputs.repo_id)
        record = state.lifecycle.get(inputs.entry_id or "") or {}
        if record.get("status") == LISTED and record.get("repo_id") == inputs.repo_id:
            apply_rescan_flag(rt, state, inputs, outcome, threshold)
        state.save()
    rt.commit(mutate, f"stage2: flag on PR #{inputs.pr}")


def rescan(rt, inputs: Inputs, outcome: dict, threshold: int) -> None:
    result = outcome["result"]
    if result == "deferred":
        rt.summary(f"Rescan of {inputs.entry_id} deferred; it stays a candidate.")
        return

    unchanged = (approvals.unchanged_since(inputs.linked_repo, inputs.base_commit, inputs.linked_commit,
                                           outcome.get("verdict"), rt.http)
                 if result == "flag" else None)

    def mutate() -> None:
        state = store.State.load(rt.root)
        record = state.lifecycle.get(inputs.entry_id) or {}
        health = state.health.get(inputs.entry_id) or {}
        returning = record.get("status") == DECAY and health.get("relist_pending")
        if ((record.get("status") != LISTED and not returning) or record.get("repo_id") != inputs.repo_id
                or health.get("scanned_commit") != inputs.base_commit or health.get("rescan_hold")):
            rt.summary(f"Rescan result for {inputs.entry_id} discarded: the entry changed during the scan.")
            return
        if result == "pass":
            repo = rt.gh.repo_by_id(inputs.repo_id)
            entries, _ = store.load_entries(rt.root)
            confidence = outcome["verdict"]["safe_confidence"]
            declined_before = int(health.get("scan_declines") or 0)
            refused_before = bool(health.get("scan_refused"))
            pin(rt, state, inputs.entry_id, inputs.linked_commit, "automated", confidence, repo,
                entries.get(inputs.entry_id))
            if returning:  # its repo came back with new commits (health.revisit): listed again on a pass
                lifecycle.transition(state, inputs.entry_id, LISTED, "stage2")
            health = state.health_record(inputs.entry_id)
            health["scan_declines"] = 0
            health["scan_errors"] = 0
            health["scan_provider_errors"] = 0
            health["scan_unchanged_flags"] = 0
            health["scan_refused"] = False
            again = " on a later try" if declined_before else ""
            passed = (f"Gemini reviewed `{inputs.linked_commit}`{again} and it passed (confidence {confidence}), so "
                      "the entry is listed at that commit.")
            if refused_before:
                # The agent refused on an earlier try: that's worth the curator's look, so the note stays open (decision 66).
                rt.note_triage(inputs.entry_id, passed + " This note stays open because Gemini refused to review an "
                                                         "earlier try; close it when you've had a look.")
            elif not health.get("flagged_commit"):
                # A pass at the pin settles an earlier "couldn't finish" or "no work" note: close it (decision 66).
                # A note about a flag stays open; a flag holds rescans anyway.
                rt.close_triage(inputs.entry_id, passed + " Nothing more is needed here.")
        elif result == "flag" and unchanged and int(health.get("scan_unchanged_flags") or 0) < UNCHANGED_FLAG_TRIES:
            # Every file the flag rests on has the same bytes as at the last passing scan (decision 74): the
            # listing stays at its reviewed pin and the rescan is retried quietly, as after an error.
            health = state.health_record(inputs.entry_id)
            health["scan_unchanged_flags"] = int(health.get("scan_unchanged_flags") or 0) + 1
            health["rescan_after"] = store.iso(store.utcnow() + DECLINE_RETRY)
            rt.summary(f"Rescan of {inputs.entry_id} flagged only files unchanged since `{inputs.base_commit}` "
                       f"passed ({', '.join(unchanged)}); trying again after {health['rescan_after']}.")
        elif result == "flag":
            apply_rescan_flag(rt, state, inputs, outcome, threshold)
        elif result == "declined":
            health = state.health_record(inputs.entry_id)
            declines = int(health.get("scan_declines") or 0) + 1
            retry_at = store.utcnow() + (DECLINE_RETRY if declines < DECLINE_QUICK_TRIES else ERROR_RETRY)
            health["scan_declines"] = declines
            health["rescan_after"] = store.iso(retry_at)
            if not no_work(outcome):
                health["scan_refused"] = True
            rt.upsert_triage(inputs.entry_id, decline_body(inputs, outcome, declines, retry_at))
        elif outcome.get("provider"):
            # Google cancelled the review itself (decision 72): nothing the curator can act on, and nothing about
            # the port, so it never opens a note or adds to the "couldn't finish" count. The listing stays at its
            # reviewed pin, so retrying lists nothing unreviewed; after a few quick tries, a long outage is tried daily.
            health = state.health_record(inputs.entry_id)
            outages = int(health.get("scan_provider_errors") or 0) + 1
            health["scan_provider_errors"] = outages
            health["rescan_after"] = store.iso(store.utcnow() + (DECLINE_RETRY if outages < PROVIDER_QUICK_TRIES
                                                                  else ERROR_RETRY))
            rt.summary(f"Rescan of {inputs.entry_id}: Google cancelled the review on its side; trying again after "
                       f"{health['rescan_after']} ({outages} in a row, not counted against the port).")
        else:
            # The listing stays at its reviewed pin meanwhile, so a quiet retry lists nothing unreviewed.
            health = state.health_record(inputs.entry_id)
            errors = int(health.get("scan_errors") or 0) + 1
            health["scan_errors"] = errors
            if errors < ERROR_QUIET_TRIES:
                health["rescan_after"] = store.iso(store.utcnow() + DECLINE_RETRY)
                rt.summary(f"Rescan of {inputs.entry_id} didn't finish ({outcome.get('reason') or 'no reason'}); "
                           f"trying again after {health['rescan_after']} ({errors} in a row).")
            else:
                health["rescan_after"] = store.iso(store.utcnow() + ERROR_RETRY)
                rt.upsert_triage(inputs.entry_id, triage_body(
                    inputs, outcome, threshold, f"The automated rescan couldn't finish ({errors} tries in a row)"))
        state.save()

    rt.commit(mutate, f"stage2: rescan {inputs.entry_id} {result}")
