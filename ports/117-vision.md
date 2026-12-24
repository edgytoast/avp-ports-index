# 117

**Halo: Combat Evolved**
Port by Zach Schwendiman ([@zschwendi](https://github.com/zschwendi))

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/zschwendi/117-vision && cd 117-vision && git checkout bda9e46216c884e6f439eddd19d0ba9ccd0ccac8 && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/zschwendi/117-vision/blob/bda9e46216c884e6f439eddd19d0ba9ccd0ccac8/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Partially working |
| Status | Partially working: Windowed play is stable per the developer. Immersive mode has remaining bugs; tracked input targets on-foot campaign play. Vehicles and turrets use conventional controls. |
| Plays as | 2D, 6DoF immersive |
| Health | OK |
| Scan | Scanned 2026-12-21 · 0 commits since |
| Source (scanned) | [zschwendi/117-vision at bda9e46216c8](https://github.com/zschwendi/117-vision/tree/bda9e46216c884e6f439eddd19d0ba9ccd0ccac8) |
| Install guide | [AVP-INSTALL.md at bda9e46216c8](https://github.com/zschwendi/117-vision/blob/bda9e46216c884e6f439eddd19d0ba9ccd0ccac8/AVP-INSTALL.md) |
| Prebuilt app | The developer publishes an app you can sideload; see their repo. The index's safety check covers the source code, not the app. |
| Repo | [zschwendi/117-vision](https://github.com/zschwendi/117-vision) |
| License | Custom license |
| Last commit | 2026-12-20 |
| visionOS | 26.0 or later |
| Input | game controller |

Native Halo: Combat Evolved port based on Master Chef, with windowed and immersive Vision Pro play, PSVR2 Sense tracked aiming and optional iCloud save sync.

## Screenshots

From the port's README at bda9e46216c8.

<img src="https://raw.githubusercontent.com/zschwendi/117-vision/bda9e46216c884e6f439eddd19d0ba9ccd0ccac8/docs/assets/117-sense-rifle-combat.png" alt="Halo gameplay on Vision Pro with a visible hand and PSVR2 Sense controller aiming the assault rifle" width="400">
<img src="https://raw.githubusercontent.com/zschwendi/117-vision/bda9e46216c884e6f439eddd19d0ba9ccd0ccac8/docs/assets/117-sense-sniper-scope.png" alt="A visible PSVR2 Sense controller beneath the sniper scope during gameplay" width="400">
<img src="https://raw.githubusercontent.com/zschwendi/117-vision/bda9e46216c884e6f439eddd19d0ba9ccd0ccac8/docs/assets/117-sense-grenade-throw.png" alt="A visible hand and PSVR2 Sense controller during a grenade throwing gesture" width="400">

## Credits

- [Master Chef](https://github.com/mitchaiet/master-chef): Executable translation, native runtime, Metal renderer and visionOS port

## Upstream projects

- <https://github.com/mitchaiet/master-chef>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
