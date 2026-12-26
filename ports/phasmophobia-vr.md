# Phasmophobia VR on Apple Vision Pro

**Phasmophobia** · originally on PC (2020)
Port by [@icykona](https://github.com/icykona)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/icykona/Phasmophobia-Vision-Pro-Native && cd Phasmophobia-Vision-Pro-Native && git checkout f1651224f9d66be1bd4d7e23bbf8a0b9fd5b5a50 && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/icykona/Phasmophobia-Vision-Pro-Native/blob/f1651224f9d66be1bd4d7e23bbf8a0b9fd5b5a50/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Partially working |
| Status | Partially working: Experimental, per the developer: lobby, truck, ghost hunts, sound, saves and Sense controllers run on the headset. Singleplayer is tested far more than online, and new areas can pause once for shaders. Needs a paid Apple Developer account. Not tested by the curator. |
| Plays as | 6DoF immersive |
| Health | ⚠ May have issues (since 2026-12-24) |
| Scan | Reviewed by the curator 2026-12-21 · 0 commits since |
| Source (scanned) | [icykona/Phasmophobia-Vision-Pro-Native at f1651224f9d6](https://github.com/icykona/Phasmophobia-Vision-Pro-Native/tree/f1651224f9d66be1bd4d7e23bbf8a0b9fd5b5a50) |
| Install guide | [AVP-INSTALL.md at f1651224f9d6](https://github.com/icykona/Phasmophobia-Vision-Pro-Native/blob/f1651224f9d66be1bd4d7e23bbf8a0b9fd5b5a50/AVP-INSTALL.md) |
| Repo | [icykona/Phasmophobia-Vision-Pro-Native](https://github.com/icykona/Phasmophobia-Vision-Pro-Native) |
| License | MIT |
| Last commit | 2026-12-16 |
| visionOS | 26.0 or later |
| Input | game controller |
| Tags | phasmophobia, vr, 6dof, horror, co-op, steam, unity, aot-recompilation |

The Windows PC version of Phasmophobia in full VR on Apple Vision Pro itself, with no PC or streaming: your Mac recompiles your own Steam copy for Apple silicon once, and the headset runs the ghost hunt with PS VR2 Sense controllers.

## Credits

- [icykona](https://github.com/icykona/Phasmophobia-Vision-Pro-Native): The visionOS port
- [gseddon](https://github.com/gseddon/Skyrim-VR-Vision-Pro): Skyrim VR on Apple Vision Pro, the VXRuntime port it builds on
- [Ag3497120](https://github.com/Ag3497120/VeRantyx): VeRantyx, the x86-64 to ARM64 recompiler and Windows layer
- [Supreeeme](https://github.com/Supreeeme/xrizer): xrizer, OpenVR on OpenXR
- [shinyquagsire23](https://github.com/shinyquagsire23/Klepton): Klepton, the source of its visionOS OpenXR provider
- Kinetic Games: Original game

## Upstream projects

- <https://github.com/gseddon/Skyrim-VR-Vision-Pro>
- <https://github.com/Ag3497120/VeRantyx>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
