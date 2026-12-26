# Mario 64 MR for Apple Vision Pro

**Super Mario 64** · originally on Nintendo 64 (1996)
Port by [@mikedinicola](https://github.com/mikedinicola)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/mikedinicola/mario64mr && cd mario64mr && git checkout 144d3981dcf62a6b2a0322abd3480c0ee6fd4c57 && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/mikedinicola/mario64mr/blob/144d3981dcf62a6b2a0322abd3480c0ee6fd4c57/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Working |
| Status | Working: A work in progress, in the developer's words. They say it runs perfectly on an M2 Vision Pro. Flying and swimming characters aren't playable yet. Not tested by the curator. |
| Plays as | 2D, 3D immersive, 3D tabletop |
| Health | OK |
| Scan | Scanned 2026-12-23 · 0 commits since |
| Source (scanned) | [mikedinicola/mario64mr at 144d3981dcf6](https://github.com/mikedinicola/mario64mr/tree/144d3981dcf62a6b2a0322abd3480c0ee6fd4c57) |
| Install guide | [AVP-INSTALL.md at 144d3981dcf6](https://github.com/mikedinicola/mario64mr/blob/144d3981dcf62a6b2a0322abd3480c0ee6fd4c57/AVP-INSTALL.md) |
| Repo | [mikedinicola/mario64mr](https://github.com/mikedinicola/mario64mr) |
| License | Custom license |
| Last commit | 2026-12-23 |
| visionOS | 26.0 or later |
| Input | game controller, hand tracking, keyboard and mouse |
| Tags | super-mario-64, mario, nintendo, n64, platformer, mixed-reality, decompilation, hand-tracking |

A second Vision Pro take on Mario 64 MR: play Super Mario 64 in a window or as a diorama on your table, carry Mario into your room, play as anyone from a Goomba to Bowser, or fill a table with up to 128 Marios. Takes texture packs. Built from your own US ROM.

## Credits

- [mikedinicola](https://github.com/mikedinicola/mario64mr): The Apple Vision Pro version
- [Lucas Martinic](https://github.com/lucas-martinic/mario64mr): Mario 64 MR, the project this is forked from
- [zlinoliver](https://github.com/zlinoliver/mario64mr-vision): Mario 64 MR Vision, the source of its frame interpolation and pinch smoothing
- Nintendo: Original game

## Upstream projects

- <https://github.com/lucas-martinic/mario64mr>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
