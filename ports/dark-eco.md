# Dark Eco

**Jak and Daxter**
Port by Zach Schwendiman ([@zschwendi](https://github.com/zschwendi))

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/zschwendi/dark-eco && cd dark-eco && git checkout f4be973817c26257ff638a1ebd43ede23f96f8a7 && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/zschwendi/dark-eco/blob/f4be973817c26257ff638a1ebd43ede23f96f8a7/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Partially working |
| Status | Partially working: Windowed Jak and Daxter is stable per the developer. This public v2.0 source exposes 2D Comfort mode. The separate experimental immersive build has remaining bugs and is not included in this entry. |
| Plays as | 2D |
| Health | OK |
| Scan | Scanned 2026-11-16 · 0 commits since |
| Source (scanned) | [zschwendi/dark-eco at f4be973817c2](https://github.com/zschwendi/dark-eco/tree/f4be973817c26257ff638a1ebd43ede23f96f8a7) |
| Install guide | [AVP-INSTALL.md at f4be973817c2](https://github.com/zschwendi/dark-eco/blob/f4be973817c26257ff638a1ebd43ede23f96f8a7/AVP-INSTALL.md) |
| Prebuilt app | The developer publishes an app you can sideload; see their repo. The index's safety check covers the source code, not the app. |
| Repo | [zschwendi/dark-eco](https://github.com/zschwendi/dark-eco) |
| Branch | `v2.0` |
| License | No license stated |
| Last commit | 2026-11-15 |
| visionOS | 26.5 or later |
| Input | game controller |

Native Apple OpenGOAL port with a Dark Eco launcher, on-device import of user-supplied Jak and Daxter data, Metal graphics and controller support. This entry covers the public windowed Vision Pro build.

## Screenshots

From the port's README at f4be973817c2.

<img src="https://raw.githubusercontent.com/zschwendi/dark-eco/f4be973817c26257ff638a1ebd43ede23f96f8a7/docs/media/dark-eco-vision-pro.gif" alt="Jak 1 immersive gameplay recorded by Zach on Apple Vision Pro" width="400">

## Credits

- [OpenGOAL](https://github.com/open-goal/jak-project): GOAL language tools, reconstructed game code and runtime
- [jak-pad](https://github.com/zschwendi/jak-pad): Pinned Apple-platform OpenGOAL engine fork

## Upstream projects

- <https://github.com/open-goal/jak-project>
- <https://github.com/zschwendi/jak-pad>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
