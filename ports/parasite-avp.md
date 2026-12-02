# Parasite AVP

**Parasite Eve** · originally on PlayStation (1998)
Port by A. Cervantez ([@Ywach404](https://github.com/Ywach404))

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/Ywach404/parasite-avp && cd parasite-avp && git checkout 61c43ec7db0111f099824813b6e578abaa5ee61b && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/Ywach404/parasite-avp/blob/61c43ec7db0111f099824813b6e578abaa5ee61b/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Developer-verified |
| Status | Developer-verified: Each room stands on your table as a 3D model built live from the running game, with the game's screen mounted beside it. Played with PS VR2 Sense controllers in rooms across the game, battles included; Disc 2 not yet reached. US discs only. |
| Plays as | 2D, 3D tabletop |
| Health | OK |
| Scan | Scanned 2026-12-02 · 0 commits since |
| Source (scanned) | [Ywach404/parasite-avp at 61c43ec7db01](https://github.com/Ywach404/parasite-avp/tree/61c43ec7db0111f099824813b6e578abaa5ee61b) |
| Install guide | [AVP-INSTALL.md at 61c43ec7db01](https://github.com/Ywach404/parasite-avp/blob/61c43ec7db0111f099824813b6e578abaa5ee61b/AVP-INSTALL.md) |
| Repo | [Ywach404/parasite-avp](https://github.com/Ywach404/parasite-avp) |
| License | MIT |
| Last commit | 2026-12-02 |
| visionOS | 26.0 or later |
| Input | game controller |
| Tags | rpg, tabletop, diorama, pre-rendered, realitykit, psyz, ps-vr2-sense |

Parasite Eve as a diorama on your table, by A. Cervantez: a native visionOS port that stands each pre-rendered room up as a 3D model, with the characters, the battle's range dome and the menus in the room, and the game's own screen beside it. Bring your own discs.

## Screenshots

From the port's repo at 61c43ec7db01.

<img src="https://raw.githubusercontent.com/Ywach404/parasite-avp/61c43ec7db0111f099824813b6e578abaa5ee61b/media/museum.gif" alt="Screenshot of Parasite AVP" width="400">
<img src="https://raw.githubusercontent.com/Ywach404/parasite-avp/61c43ec7db0111f099824813b6e578abaa5ee61b/media/battle-and-results.gif" alt="Screenshot of Parasite AVP" width="400">
<img src="https://raw.githubusercontent.com/Ywach404/parasite-avp/61c43ec7db0111f099824813b6e578abaa5ee61b/media/soho-street.gif" alt="Screenshot of Parasite AVP" width="400">

## Credits

- [A. Cervantez](https://github.com/Ywach404/parasite-avp): The Apple Vision Pro port, the diorama and the capture behind it
- [parasite-eve-pc](https://github.com/khasinski/parasite-eve-pc): The native port of the game that this app wraps
- [PsyZ](https://github.com/khasinski/parasite-eve-psyz): PlayStation runtime library
- [SDL](https://github.com/libsdl-org/SDL): Platform layer \(Zlib\)

## Upstream projects

- <https://github.com/khasinski/parasite-eve-pc>

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
