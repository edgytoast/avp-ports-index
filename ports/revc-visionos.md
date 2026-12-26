# reVC for visionOS

**Grand Theft Auto: Vice City** · originally on PlayStation 2 (2002)
Port by [@LowRiderXR](https://github.com/LowRiderXR)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/LowRiderXR/revc-visionos-app && cd revc-visionos-app && git checkout 9d5c1ae0a7ec61d1d387b42ea396ef50e265816c && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/LowRiderXR/revc-visionos-app/blob/9d5c1ae0a7ec61d1d387b42ea396ef50e265816c/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Developer-verified |
| Status | Developer-verified: Own code \(launcher, renderer\) is MIT; the reVC engine itself has no license and is published as-is. Requires the player's own classic PC copy of Vice City \(not the Definitive Edition\). Tested on Apple Vision Pro M2 and M5. |
| Plays as | 6DoF immersive |
| Health | OK |
| Scan | Scanned 2026-11-19 · 0 commits since |
| Source (scanned) | [LowRiderXR/revc-visionos-app at 9d5c1ae0a7ec](https://github.com/LowRiderXR/revc-visionos-app/tree/9d5c1ae0a7ec61d1d387b42ea396ef50e265816c) |
| Install guide | [AVP-INSTALL.md at 9d5c1ae0a7ec](https://github.com/LowRiderXR/revc-visionos-app/blob/9d5c1ae0a7ec61d1d387b42ea396ef50e265816c/AVP-INSTALL.md) |
| Repo | [LowRiderXR/revc-visionos-app](https://github.com/LowRiderXR/revc-visionos-app) |
| License | Custom license |
| Last commit | 2026-11-18 |
| visionOS | 27.0 or later |
| Input | game controller |
| Tags | gta, vice-city, vr, decompilation |

Native Vision Pro port of reVC, the reverse-engineered GTA Vice City engine: stereo rendering in a full immersive space, head tracking, foveated rendering, game-controller input, and a launcher for settings, save games and the game data. Bring your own classic PC copy.

## Credits

- re3 project: reVC, the reverse-engineered engine
- [librw](https://github.com/aap/librw): RenderWare reimplementation
- [ANGLE](https://chromium.googlesource.com/angle/angle): OpenGL ES to Metal
- [Klepton](https://github.com/shinyquagsire23/Klepton): Reference for Compositor Services and ANGLE
- [OpenAL Soft](https://github.com/kcat/openal-soft): Audio

## Upstream projects

- <https://github.com/LowRiderXR/revc-visionos>
- <https://github.com/LowRiderXR/librw-visionos>
- <https://github.com/LowRiderXR/visionos-angle-kit>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
