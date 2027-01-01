# nxnative

**Nintendo Switch and Switch 2 games** · originally on Other (2017)
Emulator by [@KateWilkins](https://github.com/KateWilkins)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/KateWilkins/nxnative && cd nxnative && git checkout 48d1aa6ae8373872197400ed91dc87ba71987bb9 && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/KateWilkins/nxnative/blob/48d1aa6ae8373872197400ed91dc87ba71987bb9/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Working |
| Status | Working: Native visionOS Metal 4 build with stereo 3D and Flat HUD. Offline PSO prewarm works on M2 and M5 Vision Pro after fixing the visionOS Metal 4 archive admission check. Microphone capture ported to visionOS. Tested: OoT \(2D/3D\), Odyssey \(2D/3D\), BotW \(2D/3D\), BoxBoy \(2D\). |
| Plays as | 2D, 3D shared space (stereo) |
| Health | OK |
| Scan | Reviewed by the curator 2027-01-01 · 161 commits since |
| Source (scanned) | [KateWilkins/nxnative at 48d1aa6ae837](https://github.com/KateWilkins/nxnative/tree/48d1aa6ae8373872197400ed91dc87ba71987bb9) |
| Install guide | [AVP-INSTALL.md at 48d1aa6ae837](https://github.com/KateWilkins/nxnative/blob/48d1aa6ae8373872197400ed91dc87ba71987bb9/AVP-INSTALL.md) |
| Repo | [KateWilkins/nxnative](https://github.com/KateWilkins/nxnative) |
| License | MIT |
| Last commit | 2027-01-01 |
| visionOS | 27.0 or later |
| Input | game controller, hand tracking |
| Tags | switch, switch-2, stereo-3d, curved-screen |

Turns Nintendo Switch and Switch 2 games you own into native Apple Vision Pro apps, each in a window you can curve, with an optional stereo 3D portal. It isn't an emulator: the game's own code runs on the Apple chip. Bring your own games.

## Credits

- [Kate Wilkins](https://github.com/KateWilkins/nxnative): The Apple Vision Pro fork
- [seedds](https://github.com/seedds/nxnative): nxnative, the original project

## Upstream projects

- <https://github.com/seedds/nxnative>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
