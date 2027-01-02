# F-Zero GX Recomp

**F-Zero GX** · originally on GameCube (2003)
Port by [@ethannicholas](https://github.com/ethannicholas)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/edgytoast/fzerogx-recomp && cd fzerogx-recomp && git checkout dd82df3ce9b5be39484d7cd96c892a76158ccb2c && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/edgytoast/fzerogx-recomp/blob/dd82df3ce9b5be39484d7cd96c892a76158ccb2c/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Working |
| Status | Working: Played on a headset and complete from start to finish, with sound and music, per the developer. Needs your own bundle ID and an Apple developer account \(paid recommended: it uses Extended Virtual Addressing\). Not tested by the curator. |
| Plays as | 6DoF immersive |
| Health | OK |
| Scan | Scanned 2027-01-02 · 0 commits since |
| Source (scanned) | [edgytoast/fzerogx-recomp at dd82df3ce9b5](https://github.com/edgytoast/fzerogx-recomp/tree/dd82df3ce9b5be39484d7cd96c892a76158ccb2c) |
| Install guide | [AVP-INSTALL.md at dd82df3ce9b5](https://github.com/edgytoast/fzerogx-recomp/blob/dd82df3ce9b5be39484d7cd96c892a76158ccb2c/AVP-INSTALL.md) |
| Repo | [edgytoast/fzerogx-recomp](https://github.com/edgytoast/fzerogx-recomp) |
| License | MIT |
| Last commit | 2027-01-01 |
| visionOS | 26.0 or later |
| Input | game controller |
| Tags | f-zero, f-zero-gx, gamecube, recompilation, racing, vr |

F-Zero GX as a static recompilation to native code, no emulator: races all around you in stereo at full speed, in chase or cockpit view. Plays standalone with a gamepad or PS VR2 Sense controllers. Bring your own disc image. Listed from a copy with an install guide.

## Credits

- [Ethan Nicholas](https://github.com/ethannicholas/fzerogx-recomp): fzerogx-recomp and gcn-recomp, including the Apple Vision Pro build
- [Trevorbilt](https://trevorbilt.com): Install guide and AVP Ports Index listing
- [gcn-recomp](https://github.com/ethannicholas/gcn-recomp): The GameCube recompiler, runtime and visionOS frontend
- [decomp-toolkit](https://github.com/encounter/decomp-toolkit): The function layout in analysis/
- [ANGLE](https://chromium.googlesource.com/angle/angle): OpenGL ES on Metal
- Nintendo, Sega and Amusement Vision: Original game

## Upstream projects

- <https://github.com/ethannicholas/fzerogx-recomp>
- <https://github.com/ethannicholas/gcn-recomp>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
