# Dusklight

**The Legend of Zelda: Twilight Princess** · originally on GameCube (2006)
Port by Kate Wilkins ([@KateWilkins](https://github.com/KateWilkins))

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/KateWilkins/dusklight && cd dusklight && git checkout a02357e0cc01a3f242470743481d6547ac4c39f6 && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/KateWilkins/dusklight/blob/a02357e0cc01a3f242470743481d6547ac4c39f6/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Developer-verified |
| Status | Developer-verified: Runs on Apple Vision Pro in 2D, in a per-eye 3D window, and in a head-tracked 3D Portal. Needs a game controller. |
| Plays as | 2D, 3D shared space, 3D shared space (stereo) |
| Health | OK |
| Scan | Scanned 2026-12-30 · 6 commits since |
| Source (scanned) | [KateWilkins/dusklight at a02357e0cc01](https://github.com/KateWilkins/dusklight/tree/a02357e0cc01a3f242470743481d6547ac4c39f6) |
| Install guide | [AVP-INSTALL.md at a02357e0cc01](https://github.com/KateWilkins/dusklight/blob/a02357e0cc01a3f242470743481d6547ac4c39f6/AVP-INSTALL.md) |
| Repo | [KateWilkins/dusklight](https://github.com/KateWilkins/dusklight) |
| License | CC0-1.0 |
| Last commit | 2026-12-31 |
| visionOS | 26.0 or later |
| Input | game controller |
| Tags | zelda, twilight-princess, gamecube, wii, stereo-3d, portal, decompilation |

Twilight Princess on Apple Vision Pro as a native visionOS app built on TwilitRealm's Dusklight reimplementation. Play in a 2D window, in a per-eye stereo 3D window, or through a head-tracked 3D Portal in mixed immersion. Bring your own GameCube or Wii disc image.

## Screenshots

From the port's README at a02357e0cc01.

<img src="https://raw.githubusercontent.com/KateWilkins/dusklight/a02357e0cc01a3f242470743481d6547ac4c39f6/res/logo.png" alt="Logo" width="400">
<img src="https://raw.githubusercontent.com/KateWilkins/dusklight/a02357e0cc01a3f242470743481d6547ac4c39f6/assets/aurora-powered.png" alt="Powered by Aurora" width="400">

## Credits

- [Twilit Realm](https://github.com/TwilitRealm/dusklight): Dusklight, the Twilight Princess reimplementation this fork is built on
- [zeldaret](https://github.com/zeldaret/tp): Twilight Princess decompilation
- [encounter](https://github.com/encounter/aurora): Aurora, the GameCube and Wii graphics, input and disc layer
- [Kate Wilkins](https://github.com/KateWilkins/dusklight): The Apple Vision Pro fork

## Upstream projects

- <https://github.com/TwilitRealm/dusklight>
- <https://github.com/zeldaret/tp>
- <https://github.com/encounter/aurora>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
