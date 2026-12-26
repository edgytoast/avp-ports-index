# WiiCompiled Vision

**Mario Kart Wii** · originally on Wii (2008)
Port by [@iChris4](https://github.com/iChris4)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/iChris4/Wiicompiled_VR && cd Wiicompiled_VR && git checkout df362e054fc73c6647e9251f0d8bb39b5038ff20 && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/iChris4/Wiicompiled_VR/blob/df362e054fc73c6647e9251f0d8bb39b5038ff20/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Working |
| Status | Working: Runs on Apple Vision Pro \(tested on visionOS 26.6.1\): the game opens in its own window and immersive races enter and leave on their own. The docs call the port experimental; comfort, frame timing and hand driving are still being tuned. Needs Xcode 26. |
| Plays as | 2D, 3D immersive, 6DoF immersive |
| Health | OK |
| Scan | Scanned 2026-12-04 · 0 commits since |
| Source (scanned) | [iChris4/Wiicompiled_VR at df362e054fc7](https://github.com/iChris4/Wiicompiled_VR/tree/df362e054fc73c6647e9251f0d8bb39b5038ff20) |
| Install guide | [AVP-INSTALL.md at df362e054fc7](https://github.com/iChris4/Wiicompiled_VR/blob/df362e054fc73c6647e9251f0d8bb39b5038ff20/AVP-INSTALL.md) |
| Repo | [iChris4/Wiicompiled_VR](https://github.com/iChris4/Wiicompiled_VR) |
| License | GPL-3.0 |
| Last commit | 2026-12-02 |
| visionOS | 2.0 or later |
| Input | game controller, hand tracking |
| Tags | racing, kart, mario-kart, wii, recompilation, vr, first-person, hand-tracking |

Mario Kart Wii on Apple Vision Pro through WiiCompiled, a static recompilation with no emulator: 6DoF stereo races, from the chase camera or a life-size cockpit, with the game in its own window beside your other apps. Bring your own PAL disc image.

## Screenshots

From the port's README at df362e054fc7.

<img src="https://raw.githubusercontent.com/iChris4/Wiicompiled_VR/df362e054fc73c6647e9251f0d8bb39b5038ff20/docs/images/wiicompiled-vr-logo.png" alt="Mario Kart WiiCompiled VR logo (logo by Inkwreck)" width="400">

## Credits

- [iChris4](https://github.com/iChris4/Wiicompiled_VR): WiiCompiled Vision, the Apple Vision Pro port
- [Trevorbilt](https://trevorbilt.com): Install guide and AVP Ports Index listing
- [WiiCompiled](https://github.com/patchzyy/Wiicompiled): The Mario Kart Wii static recompilation this fork builds on
- [Aurora](https://github.com/encounter/aurora): GameCube and Wii graphics layer
- [Dawn](https://dawn.googlesource.com/dawn): WebGPU implementation under Aurora
- [heurazy](https://github.com/heurazy/mario-kart-wii-VR-port): mario-kart-wii-VR-port, source of the cockpit wheel and hand steering
- [Dolphin Emulator](https://github.com/dolphin-emu/dolphin): Hardware reference, DSP coefficient ROM and WiiConnect24 bootstrap files
- [Retro Rewind \(ZPL\)](https://wiki.tockdom.com/wiki/Retro_Rewind): The supported mod distribution
- Nintendo: Original game

## Upstream projects

- <https://github.com/iChris4/Wiicompiled_VR>
- <https://github.com/patchzyy/Wiicompiled>
- <https://github.com/encounter/aurora>
- <https://github.com/heurazy/mario-kart-wii-VR-port>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
