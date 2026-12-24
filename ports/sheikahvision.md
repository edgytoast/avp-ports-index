# SheikahVision

**The Legend of Zelda: Breath of the Wild** · originally on Other (2017)
Port by [@zlinoliver](https://github.com/zlinoliver)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/zlinoliver/BotW-SheikahVision && cd BotW-SheikahVision && git checkout 3a39c9171af84d6008dd57e02b7fd6fd3ec56e8e && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/zlinoliver/BotW-SheikahVision/blob/3a39c9171af84d6008dd57e02b7fd6fd3ec56e8e/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Developer-verified |
| Status | Developer-verified: Beta. Played end to end on Apple Vision Pro M5 \(visionOS 27\), recommended. M2: playable at about 30 fps, 22.5 once warm \(hardware limit\), community-tested. Needs PS VR2 Sense controllers. The Mac installer builds the app from your own game files; no game data or prebuilt app. |
| Plays as | 6DoF immersive |
| Health | OK |
| Scan | Scanned 2026-11-23 · 0 commits since |
| Source (scanned) | [zlinoliver/BotW-SheikahVision at 3a39c9171af8](https://github.com/zlinoliver/BotW-SheikahVision/tree/3a39c9171af84d6008dd57e02b7fd6fd3ec56e8e) |
| Install guide | [AVP-INSTALL.md at 3a39c9171af8](https://github.com/zlinoliver/BotW-SheikahVision/blob/3a39c9171af84d6008dd57e02b7fd6fd3ec56e8e/AVP-INSTALL.md) |
| Repo | [zlinoliver/BotW-SheikahVision](https://github.com/zlinoliver/BotW-SheikahVision) |
| Developer site | <https://sheikahvision.com> |
| License | Custom license |
| Last commit | 2026-11-23 |
| visionOS | 26.0 or later |
| Input | game controller |
| Tags | zelda, breath-of-the-wild, wiiu, vr, static-recompilation, motion-controls |

Breath of the Wild in first-person VR on Apple Vision Pro, running natively on the headset: the Wii U executable is statically recompiled on your Mac, graphics run on Metal, motion controls follow BetterVR. No emulator, no PC, no streaming.

## Screenshots

From the port's README at 3a39c9171af8.

<img src="https://raw.githubusercontent.com/zlinoliver/BotW-SheikahVision/3a39c9171af84d6008dd57e02b7fd6fd3ec56e8e/docs/images/controls.png" alt="Controls: both PS VR2 Sense controllers and the body gestures" width="400">
<img src="https://raw.githubusercontent.com/zlinoliver/BotW-SheikahVision/3a39c9171af84d6008dd57e02b7fd6fd3ec56e8e/docs/images/architecture.png" alt="Architecture: static recompilation on the Mac, then the VR layer, game logic, Wii U runtime, graphics and visionOS on the headset" width="400">

## Credits

- [zlinoliver](https://github.com/zlinoliver/BotW-SheikahVision): SheikahVision, the visionOS port and Mac installer
- [Crementif](https://github.com/Crementif/BotW-BetterVR): BetterVR, the PC VR mod whose methods and research the VR layer follows
- [Ishaan Kalra](https://github.com/IshaanKalra2103/BotWRecomp): BotWRecomp, the static recompilation this port is built on
- [Cemu](https://github.com/cemu-project/Cemu): Latte, the graphics layer, running on Metal
- [Glovebox](https://github.com/glovebox-vr/glovebox): Glovebox, the Mac installer SheikahVision's installer is modelled on
- Nintendo: Original game

## Upstream projects

- <https://github.com/IshaanKalra2103/BotWRecomp>
- <https://github.com/Crementif/BotW-BetterVR>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
