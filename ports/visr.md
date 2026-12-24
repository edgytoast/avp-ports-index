# VISR

**Halo: Combat Evolved** · originally on Xbox (2001)
Port by [@steverice](https://github.com/steverice)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/VISR-CE/visr && cd visr && git checkout f040bb74940af970c0f92e014ae0053ce3ce7e0a && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/VISR-CE/visr/blob/f040bb74940af970c0f92e014ae0053ce3ce7e0a/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Developer-verified |
| Status | Developer-verified: Plays in a window on visionOS 2 or later. Enter VR \(stereo around you, or the 3D theater screen\) needs visionOS 26 or later, and PlayStation VR2 Sense aiming needs visionOS 27, per the install guide. |
| Plays as | 2D, 3D immersive, 6DoF immersive |
| Health | OK |
| Scan | Scanned 2026-11-25 · 1593 commits since |
| Source (scanned) | [VISR-CE/visr at f040bb74940a](https://github.com/VISR-CE/visr/tree/f040bb74940af970c0f92e014ae0053ce3ce7e0a) |
| Install guide | [AVP-INSTALL.md at f040bb74940a](https://github.com/VISR-CE/visr/blob/f040bb74940af970c0f92e014ae0053ce3ce7e0a/AVP-INSTALL.md) |
| Prebuilt app | The developer publishes an app you can sideload; see their repo. The index's safety check covers the source code, not the app. |
| Repo | [VISR-CE/visr](https://github.com/VISR-CE/visr) |
| License | Apache-2.0 |
| Last commit | 2026-12-23 |
| visionOS | 2.0 or later |
| Input | game controller |
| Tags | fps, sci-fi, metal, vr, multiplayer |

Native Metal port of Halo: Combat Evolved for Apple Vision Pro and other Apple devices. Head-tracked stereo, foveated rendering, a 3D theater screen and PlayStation VR2 Sense controller aiming. Bring your own disc image of the original Xbox release.

## Screenshots

From the port's README at f040bb74940a.

<img src="https://raw.githubusercontent.com/VISR-CE/visr/f040bb74940af970c0f92e014ae0053ce3ce7e0a/docs/images/readme-banner.png" alt="VISR: the app icon, a helmet with a gold visor, beside the VISR wordmark on a dark teal grid" width="400">

## Credits

- [punpckhdq](https://github.com/punpckhdq/halo): Decompilation
- [bnunu](https://github.com/bnunu/halo-1): Decompilation fork
- [OpenCE](https://github.com/OpenCommunityEdition/OpenCE): Native desktop ports
- [NicholasDominici](https://github.com/NicholasDominici/halo-ce-ios): Original iOS port

## Upstream projects

- <https://github.com/punpckhdq/halo>
- <https://github.com/bnunu/halo-1>
- <https://github.com/OpenCommunityEdition/OpenCE>
- <https://github.com/NicholasDominici/halo-ce-ios>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
