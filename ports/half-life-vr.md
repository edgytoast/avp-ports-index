# Lambda VisionPro

**Half-Life** · originally on PC (1998)
Port by Ixion ([@illixion](https://github.com/illixion))

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/illixion/halflife-visionos && cd halflife-visionos && git checkout d7555089b164ac6004cc02111ef2b122321dc11f && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/illixion/halflife-visionos/blob/d7555089b164ac6004cc02111ef2b122321dc11f/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Working |
| Status | Working: Playable end to end on Apple Vision Pro, per the README. The hand-tracked VR input is described there as proof-of-concept quality: functional, with rough edges. |
| Plays as | 6DoF immersive |
| Health | OK |
| Scan | Reviewed by the curator 2026-11-13 · 0 commits since |
| Source (scanned) | [illixion/halflife-visionos at d7555089b164](https://github.com/illixion/halflife-visionos/tree/d7555089b164ac6004cc02111ef2b122321dc11f) |
| Install guide | [AVP-INSTALL.md at d7555089b164](https://github.com/illixion/halflife-visionos/blob/d7555089b164ac6004cc02111ef2b122321dc11f/AVP-INSTALL.md) |
| Prebuilt app | The developer publishes an app you can sideload; see their repo. The index's safety check covers the source code, not the app. |
| Repo | [illixion/halflife-visionos](https://github.com/illixion/halflife-visionos) |
| License | GPL-3.0 |
| Last commit | 2026-11-02 |
| visionOS | 26.4 or later |
| Input | hand tracking, game controller |
| Tags | fps, half-life, vr, 6dof, hand-tracking, xash3d |

Half-Life in full immersion on Apple Vision Pro: the Xash3D-FWGS engine with its ref\_gl renderer on Metal through ANGLE, presented with Compositor Services, with hand-tracked weapons and locomotion. Bring your own Half-Life from Steam \(the pre-25th-anniversary build\).

## Screenshots

From the port's README at d7555089b164.

<img src="https://raw.githubusercontent.com/illixion/halflife-visionos/d7555089b164ac6004cc02111ef2b122321dc11f/images/ingame.jpg" alt="In-game screenshot" width="400">

## Credits

- [FWGS](https://github.com/FWGS/xash3d-fwgs): Xash3D-FWGS, the engine
- [FWGS](https://github.com/FWGS/hlsdk-portable): hlsdk-portable, the Half-Life game code
- [ANGLE](https://github.com/google/angle): OpenGL ES on Metal
- [Lambda1VR \(DrBeef\)](https://github.com/DrBeef/Lambda1VR): Inspiration \(Quest VR port\); no code reused
- Valve: Original game

## Upstream projects

- <https://github.com/FWGS/xash3d-fwgs>
- <https://github.com/FWGS/hlsdk-portable>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
