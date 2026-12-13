# Euro Truck Simulator 2 VR on Apple Vision Pro

**Euro Truck Simulator 2** · originally on PC (2012)
Port by [@KiiWiiMeow](https://github.com/KiiWiiMeow)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/KiiWiiMeow/EuroTruckSimulator2VR-VisionPro && cd EuroTruckSimulator2VR-VisionPro && git checkout b78dc8dc4d0e62b1f0f5cb37e2a644e84cfb8bf9 && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/KiiWiiMeow/EuroTruckSimulator2VR-VisionPro/blob/b78dc8dc4d0e62b1f0f5cb37e2a644e84cfb8bf9/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Working |
| Status | Working: The developer reports it plays well: career, in-cab driving, Route Advisor, saves, sound and Sense controllers, smooth on Ultra with cab mirrors off. Built for game v1.62.2.1. Needs a paid Apple Developer account. Not tested by the curator. |
| Plays as | 6DoF immersive |
| Health | ⚠ May have issues (since 2026-12-13) |
| Scan | Scanned 2026-12-07 · 0 commits since |
| Source (scanned) | [KiiWiiMeow/EuroTruckSimulator2VR-VisionPro at b78dc8dc4d0e](https://github.com/KiiWiiMeow/EuroTruckSimulator2VR-VisionPro/tree/b78dc8dc4d0e62b1f0f5cb37e2a644e84cfb8bf9) |
| Install guide | [AVP-INSTALL.md at b78dc8dc4d0e](https://github.com/KiiWiiMeow/EuroTruckSimulator2VR-VisionPro/blob/b78dc8dc4d0e62b1f0f5cb37e2a644e84cfb8bf9/AVP-INSTALL.md) |
| Repo | [KiiWiiMeow/EuroTruckSimulator2VR-VisionPro](https://github.com/KiiWiiMeow/EuroTruckSimulator2VR-VisionPro) |
| License | MIT |
| Last commit | 2026-12-05 |
| visionOS | 26.0 or later |
| Input | game controller |
| Tags | euro-truck-simulator-2, ets2, vr, 6dof, driving, simulation, steam, aot-recompilation |

The Windows PC version of Euro Truck Simulator 2 in full VR on Apple Vision Pro itself, with no PC or streaming: your Mac recompiles your own Steam copy for Apple silicon once, and the headset drives it with PS VR2 Sense controllers or a gamepad.

## Credits

- [KiiWiiMeow](https://github.com/KiiWiiMeow/EuroTruckSimulator2VR-VisionPro): The visionOS port
- [gseddon](https://github.com/gseddon/Skyrim-VR-Vision-Pro): Skyrim VR on Apple Vision Pro, the VXRuntime port it builds on
- [Ag3497120](https://github.com/Ag3497120/VeRantyx): VeRantyx, the x86-64 to ARM64 recompiler and Windows layer
- [Supreeeme](https://github.com/Supreeeme/xrizer): xrizer, OpenVR on OpenXR
- [shinyquagsire23](https://github.com/shinyquagsire23/Klepton): Klepton, the source of its visionOS OpenXR provider
- SCS Software: Original game

## Upstream projects

- <https://github.com/gseddon/Skyrim-VR-Vision-Pro>
- <https://github.com/Ag3497120/VeRantyx>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
