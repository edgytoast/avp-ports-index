# RetroArch for Apple Vision Pro

**NES, SNES, N64, PlayStation and more** · originally on Other (1983)
Emulator by [@rebelancap](https://github.com/rebelancap)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/edgytoast/RetroArch-visionos && cd RetroArch-visionos && git checkout 052478b5e84712d617d400c8bbdcd2d6281cadb2 && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/edgytoast/RetroArch-visionos/blob/052478b5e84712d617d400c8bbdcd2d6281cadb2/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Working |
| Status | Working: 13 cores, all without JIT. Nintendo 64 runs on an interpreter, so demanding games may not hold full speed. NES 3D mode needs a 3dSen profile you supply. Not tested by the curator. |
| Plays as | 2D, 3D tabletop |
| Health | OK |
| Scan | Scanned 2026-12-24 · 0 commits since |
| Source (scanned) | [edgytoast/RetroArch-visionos at 052478b5e847](https://github.com/edgytoast/RetroArch-visionos/tree/052478b5e84712d617d400c8bbdcd2d6281cadb2) |
| Install guide | [AVP-INSTALL.md at 052478b5e847](https://github.com/edgytoast/RetroArch-visionos/blob/052478b5e84712d617d400c8bbdcd2d6281cadb2/AVP-INSTALL.md) |
| Prebuilt app | The developer publishes an app you can sideload; see their repo. The index's safety check covers the source code, not the app. |
| Repo | [edgytoast/RetroArch-visionos](https://github.com/edgytoast/RetroArch-visionos) |
| License | GPL-3.0 |
| Last commit | 2026-12-24 |
| visionOS | 26.0 or later |
| Input | game controller |
| Tags | emulator, retroarch, nes, snes, n64, ps1, stereo-3d |

A native visionOS build of RetroArch with 13 cores, from NES and SNES to N64, PlayStation, DS, Sega systems, DOS and arcade. Its 3D mode turns NES games into dioramas in your room in the style of 3dSen, with Sense controllers as the Zapper. Bring your own games, BIOS files and profiles.

## Screenshots

From the port's repo at 052478b5e847.

<img src="https://raw.githubusercontent.com/edgytoast/RetroArch-visionos/052478b5e84712d617d400c8bbdcd2d6281cadb2/images/duck-hunt-3d.jpg" alt="Screenshot of RetroArch for Apple Vision Pro" width="400">

## Credits

- [rebelancap](https://github.com/rebelancap/RetroArch-visionos): The visionOS port and 3D mode
- [Trevorbilt](https://trevorbilt.com): Install guide and AVP Ports Index listing
- [libretro](https://www.retroarch.com): RetroArch and its cores

## Upstream projects

- <https://github.com/rebelancap/RetroArch-visionos>
- <https://github.com/libretro/RetroArch>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
