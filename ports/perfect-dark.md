# Perfect Dark

**Perfect Dark** · originally on Nintendo 64 (2000)
Port by [@rebelancap](https://github.com/rebelancap)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/edgytoast/perfect-dark-ios && cd perfect-dark-ios && git checkout 56f4349f9ca710b74d4a5766b1b8e520a4a90e83 && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/edgytoast/perfect-dark-ios/blob/56f4349f9ca710b74d4a5766b1b8e520a4a90e83/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Working |
| Status | Working |
| Plays as | 2D, 3D immersive |
| Health | OK |
| Scan | Scanned 2026-12-23 · 0 commits since |
| Source (scanned) | [edgytoast/perfect-dark-ios at 56f4349f9ca7](https://github.com/edgytoast/perfect-dark-ios/tree/56f4349f9ca710b74d4a5766b1b8e520a4a90e83) |
| Install guide | [AVP-INSTALL.md at 56f4349f9ca7](https://github.com/edgytoast/perfect-dark-ios/blob/56f4349f9ca710b74d4a5766b1b8e520a4a90e83/AVP-INSTALL.md) |
| Prebuilt app | The developer publishes an app you can sideload; see their repo. The index's safety check covers the source code, not the app. |
| Repo | [edgytoast/perfect-dark-ios](https://github.com/edgytoast/perfect-dark-ios) |
| License | Custom license |
| Last commit | 2026-12-22 |
| visionOS | 26.0 or later |
| Input | game controller |
| Tags | fps, first-person, n64, decompilation, stereo-3d, dabs-mod, xbla |

Perfect Dark on Apple Vision Pro: the decompilation through the PC port and Dab's Mod, on Metal. A 2D window or a stereoscopic 3D screen in your room, with optional Xbox 360 \(XBLA\) art and GoldenEye 007 \(GE Plus\) from your own copies. Bring your own ROM. Listed from a copy with an install guide.

## Screenshots

From the port's README at 56f4349f9ca7.

<img src="https://raw.githubusercontent.com/edgytoast/perfect-dark-ios/56f4349f9ca710b74d4a5766b1b8e520a4a90e83/docs/screenshots/vision-pro-airbase-xbla.jpg" alt="Perfect Dark on Apple Vision Pro — Air Base, XBLA art" width="400">

## Credits

- [rebelancap](https://github.com/rebelancap/perfect-dark-ios): The iOS and visionOS port
- [Trevorbilt](https://trevorbilt.com): Install guide and AVP Ports Index listing
- [DabDavis](https://github.com/DabDavis/perfect-dark-dabs-mod): Dab's Mod, the fork this port is built on
- [Perfect Dark PC port](https://github.com/perfect-dark-pc-port/perfect_dark): Platform layer, Fast3D renderer and CLI
- [n64decomp](https://github.com/n64decomp/perfect_dark): Perfect Dark decompilation
- [ANGLE](https://chromium.googlesource.com/angle/angle): OpenGL ES on Metal
- [SDL2](https://libsdl.org): Windowing, input and audio
- Rare / Microsoft: Original game

## Upstream projects

- <https://github.com/rebelancap/perfect-dark-ios>
- <https://github.com/DabDavis/perfect-dark-dabs-mod>
- <https://github.com/perfect-dark-pc-port/perfect_dark>
- <https://github.com/n64decomp/perfect_dark>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
