# PrimedGun Echoes

**Metroid Prime 2: Echoes** · originally on GameCube (2004)
Port by [@iChris4](https://github.com/iChris4)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/iChris4/MetroidPrime2PortVR && cd MetroidPrime2PortVR && git checkout 4e59cd13d22ca2d89361580e76fa635fc20142ff && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/iChris4/MetroidPrime2PortVR/blob/4e59cd13d22ca2d89361580e76fa635fc20142ff/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Working |
| Status | Working: Builds, installs and starts on the headset at 90 fps; played there with PS VR2 Sense controllers, per the developer. Stereo gameplay, frame pacing, comfort and Joy-Con hand tracking not yet checked on a headset. Beta. Needs a paid developer account. Not tested by the curator. |
| Plays as | 6DoF immersive |
| Health | OK |
| Scan | Scanned 2026-12-22 · 13 commits since |
| Source (scanned) | [iChris4/MetroidPrime2PortVR at 4e59cd13d22c](https://github.com/iChris4/MetroidPrime2PortVR/tree/4e59cd13d22ca2d89361580e76fa635fc20142ff) |
| Install guide | [AVP-INSTALL.md at 4e59cd13d22c](https://github.com/iChris4/MetroidPrime2PortVR/blob/4e59cd13d22ca2d89361580e76fa635fc20142ff/AVP-INSTALL.md) |
| Repo | [iChris4/MetroidPrime2PortVR](https://github.com/iChris4/MetroidPrime2PortVR) |
| License | CC0-1.0 |
| Last commit | 2026-12-24 |
| visionOS | 26.0 or later |
| Input | game controller, hand tracking |
| Tags | metroid, metroid-prime, gamecube, decompilation, vr, first-person, shooter |

Metroid Prime 2: Echoes in native VR, built from the PrimeDecomp Echoes decompilation with no emulator: PrimedGun's 6DoF arm cannon on a Sense controller or Joy-Con, room-scale movement, and look to lock-on with a gamepad. By iChris4, on Odrannnn's Echoes Unbound. Bring your own disc image.

## Credits

- [iChris4](https://github.com/iChris4/MetroidPrime2PortVR): PrimedGun Echoes, including the Apple Vision Pro build
- [Nobbie and iChris4](https://github.com/iChris4/MetroidPrimePortVR): PrimedGun's VR experience and controls
- Odrannnn: Echoes Unbound, the native port this builds on
- PrimeDecomp: The Metroid Prime 2 decompilation the game is built from
- [Aurora](https://github.com/encounter/aurora): GameCube graphics layer
- [Dawn](https://dawn.googlesource.com/dawn): WebGPU implementation under Aurora
- [Wiicompiled VR](https://github.com/iChris4/Wiicompiled_VR): OpenXR and visionOS layer
- Nintendo and Retro Studios: Original game

## Upstream projects

- <https://github.com/iChris4/MetroidPrimePortVR>
- <https://github.com/Nobbie248/PrimedGun>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
