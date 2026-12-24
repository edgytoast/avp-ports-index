# Embrace

**Vampire: The Masquerade, Bloodlines** · originally on PC (2004)
Port by A. Cervantez ([@Ywach404](https://github.com/Ywach404))

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/Ywach404/embrace && cd embrace && git checkout bddf9dde0deffae58e01ca29b9395db636b867eb && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/Ywach404/embrace/blob/bddf9dde0deffae58e01ca29b9395db636b867eb/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Developer-verified |
| Status | Developer-verified: Plays in full-view 6DoF stereo with a Metal renderer, head look, hand-aimed weapons and tracked PS VR2 Sense controllers. |
| Plays as | 2D, 3D immersive, 6DoF immersive |
| Health | OK |
| Scan | Scanned 2026-12-02 · 0 commits since |
| Source (scanned) | [Ywach404/embrace at bddf9dde0def](https://github.com/Ywach404/embrace/tree/bddf9dde0deffae58e01ca29b9395db636b867eb) |
| Install guide | [AVP-INSTALL.md at bddf9dde0def](https://github.com/Ywach404/embrace/blob/bddf9dde0deffae58e01ca29b9395db636b867eb/AVP-INSTALL.md) |
| Repo | [Ywach404/embrace](https://github.com/Ywach404/embrace) |
| License | MIT |
| Last commit | 2026-12-02 |
| visionOS | 27.0 or later |
| Input | game controller |
| Tags | rpg, first-person, metal |

A native visionOS port of Vampire: The Masquerade, Bloodlines by A. Cervantez, in full-view stereo with your head as the camera and weapons aimed by hand.

## Screenshots

From the port's repo at bddf9dde0def.

<img src="https://raw.githubusercontent.com/Ywach404/embrace/bddf9dde0deffae58e01ca29b9395db636b867eb/docs/media/embrace-downtown.gif" alt="Screenshot of Embrace" width="400">
<img src="https://raw.githubusercontent.com/Ywach404/embrace/bddf9dde0deffae58e01ca29b9395db636b867eb/docs/media/hand-aimed-rifle.jpg" alt="Screenshot of Embrace" width="400">
<img src="https://raw.githubusercontent.com/Ywach404/embrace/bddf9dde0deffae58e01ca29b9395db636b867eb/docs/media/third-person-street.jpg" alt="Screenshot of Embrace" width="400">

## Credits

- [Bloodlines Porter](https://github.com/OlehPetrykUA/bloodlines-porter): Native runtime and recompiler toolchain \(MIT\)
- [DXVK \(jm2 fork\)](https://github.com/jm2/dxvk): D3D9 shader front end \(Zlib\)
- [dxbc-spirv](https://github.com/doitsujin/dxbc-spirv): Shader bytecode to SPIR-V \(MIT\)
- [SPIRV-Cross](https://github.com/KhronosGroup/SPIRV-Cross): SPIR-V to Metal Shading Language \(Apache-2.0\)
- [SDL](https://github.com/libsdl-org/SDL): Platform layer \(Zlib\)
- [FFmpeg](https://github.com/FFmpeg/FFmpeg): Bink movie playback \(LGPL-2.1-or-later\)

## Upstream projects

- <https://github.com/OlehPetrykUA/bloodlines-porter>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
