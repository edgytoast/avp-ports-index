# PrimedGun 2.0

**Metroid Prime** · originally on GameCube (2002)
Port by [@iChris4](https://github.com/iChris4)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/iChris4/MetroidPrimePortVR && cd MetroidPrimePortVR && git checkout 91bcb93ae55e9978211d4b32c7df58fc215ae573 && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/iChris4/MetroidPrimePortVR/blob/91bcb93ae55e9978211d4b32c7df58fc215ae573/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Working |
| Status | Working: Played on a headset with PS VR2 Sense controllers \(the Frigate and beyond\) and a DualSense, per the developers. Stereo comfort, frame pacing and Joy-Con hand tracking are not yet checked there. Needs a paid developer account. Not tested by the curator. |
| Plays as | 6DoF immersive |
| Health | OK |
| Scan | Scanned 2026-12-27 · 28 commits since |
| Source (scanned) | [iChris4/MetroidPrimePortVR at 91bcb93ae55e](https://github.com/iChris4/MetroidPrimePortVR/tree/91bcb93ae55e9978211d4b32c7df58fc215ae573) |
| Install guide | [AVP-INSTALL.md at 91bcb93ae55e](https://github.com/iChris4/MetroidPrimePortVR/blob/91bcb93ae55e9978211d4b32c7df58fc215ae573/AVP-INSTALL.md) |
| Repo | [iChris4/MetroidPrimePortVR](https://github.com/iChris4/MetroidPrimePortVR) |
| License | CC0-1.0 |
| Last commit | 2027-01-01 |
| visionOS | 26.0 or later |
| Input | game controller, hand tracking |
| Tags | metroid, metroid-prime, gamecube, decompilation, vr, first-person, shooter |

Metroid Prime in native VR, built from the PrimeDecomp decompilation with no emulator: a 6DoF arm cannon that follows your Sense controller or Joy-Con, room-scale movement, and randomizer and Archipelago support. By Nobbie and iChris4. Bring your own disc image.

## Credits

- [Nobbie and iChris4](https://github.com/iChris4/MetroidPrimePortVR): PrimedGun 2.0, including the Apple Vision Pro build
- [Nobbie](https://github.com/Nobbie248/PrimedGun): The original PrimedGun
- PrimeDecomp: The Metroid Prime decompilation the game is built from
- Odran's MetroidPrimePort: Native port the engine builds on
- [Aurora](https://github.com/encounter/aurora): GameCube graphics layer
- [Dawn](https://dawn.googlesource.com/dawn): WebGPU implementation under Aurora
- [Wiicompiled VR](https://github.com/iChris4/Wiicompiled_VR): OpenXR and visionOS layer
- Nintendo and Retro Studios: Original game

## Upstream projects

- <https://github.com/Nobbie248/PrimedGun>
- <https://github.com/iChris4/Wiicompiled_VR>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
