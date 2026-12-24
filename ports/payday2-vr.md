# PAYDAY 2 VR on Apple Vision Pro

**PAYDAY 2** · originally on PC (2013)
Port by [@icykona](https://github.com/icykona)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/icykona/Payday-2-Vision-Pro-Native && cd Payday-2-Vision-Pro-Native && git checkout 6cd05c780d238b56c88090a7e0f8858e3836c5cf && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/icykona/Payday-2-Vision-Pro-Native/blob/6cd05c780d238b56c88090a7e0f8858e3836c5cf/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Working |
| Status | Working: The developer reports full VR play in Crime.Net Offline with an AI crew: menus, safehouse, heists, Sense controllers, saves and audio. Online multiplayer doesn't work. Needs a paid Apple Developer account. Not tested by the curator. |
| Plays as | 6DoF immersive |
| Health | ⚠ May have issues (since 2026-12-24) |
| Scan | Scanned 2026-12-21 · 0 commits since |
| Source (scanned) | [icykona/Payday-2-Vision-Pro-Native at 6cd05c780d23](https://github.com/icykona/Payday-2-Vision-Pro-Native/tree/6cd05c780d238b56c88090a7e0f8858e3836c5cf) |
| Install guide | [AVP-INSTALL.md at 6cd05c780d23](https://github.com/icykona/Payday-2-Vision-Pro-Native/blob/6cd05c780d238b56c88090a7e0f8858e3836c5cf/AVP-INSTALL.md) |
| Repo | [icykona/Payday-2-Vision-Pro-Native](https://github.com/icykona/Payday-2-Vision-Pro-Native) |
| License | MIT |
| Last commit | 2026-12-16 |
| visionOS | 26.0 or later |
| Input | game controller |
| Tags | payday-2, vr, 6dof, shooter, heist, steam, aot-recompilation |

The Windows PC version of PAYDAY 2 VR on Apple Vision Pro itself, with no PC or streaming: your Mac recompiles your own Steam copy for Apple silicon once, and the headset runs solo heists with an AI crew on PS VR2 Sense controllers.

## Credits

- [icykona](https://github.com/icykona/Payday-2-Vision-Pro-Native): The visionOS port
- [gseddon](https://github.com/gseddon/Skyrim-VR-Vision-Pro): Skyrim VR on Apple Vision Pro, the VXRuntime port it builds on
- [Ag3497120](https://github.com/Ag3497120/VeRantyx): VeRantyx, the x86-64 to ARM64 recompiler and Windows layer
- [Supreeeme](https://github.com/Supreeeme/xrizer): xrizer, OpenVR on OpenXR
- [shinyquagsire23](https://github.com/shinyquagsire23/Klepton): Klepton, the source of its visionOS OpenXR provider
- OVERKILL Software / Starbreeze: Original game

## Upstream projects

- <https://github.com/gseddon/Skyrim-VR-Vision-Pro>
- <https://github.com/Ag3497120/VeRantyx>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
