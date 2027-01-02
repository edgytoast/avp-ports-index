<!-- trevorbilt:brand:start -->
<img src="https://trevorbilt.com/assets/logo-BdrEikAq.png" alt="Trevorbilt" width="200">

# AVP Ports Index, curated by trevorbilt

Curated by Trevor "Toast" ([@edgytoast](https://github.com/edgytoast)) · [trevorbilt.com](https://trevorbilt.com)
<!-- trevorbilt:brand:end -->

A list of games people have lovingly coaxed onto Apple Vision Pro. Every port here was built by someone in the community, standing on years of reverse-engineering and porting work by other someones, and this index exists so that work doesn't quietly disappear into an old Discord channel. It hosts nothing but links, credits and install guides, so you'll bring your own copy of the game (and a little patience with Xcode).

> **Read before installing.** Most entries here are *not* human-reviewed. Each listing either passed automated checks or was reviewed by the curator, and is labeled accordingly. The automated checks confirm that the linked source repo exists and is public, has an install guide (`AVP-INSTALL.md`), its links resolve, and no disc images or other known game-data file types were found; anything that looked like archives or prebuilt downloads went to the curator. Each entry shows its license as stated; some ports have a custom license or none. An AI agent (Google's Jules until November 2026, now the Gemini API's Antigravity agent) reviewed the specific commit linked as **Source (scanned)** for signs of malicious code, paying closest attention to its build scripts; build that commit to get what was reviewed, and check the "commits since scan" count. Building a port runs its build scripts on your Mac with your permissions. Automation **cannot** confirm a port runs on Apple Vision Pro, does not vet third-party code downloaded during the build, may not read every file, and can miss malicious code. Sideloading is at your own discretion. Some developers also publish prebuilt apps; the safety check covers the source code, never the apps. This index hosts no games, ports, emulators or binaries. You must own the game and supply your own legally obtained game files, then build from the linked repo.

## How to install a port

1. Own the original game and prepare your own files as the port describes.
2. Have a Mac with the Xcode version the port lists.
3. Get the exact code that was scanned with the clone command on the port's page (it checks out the scanned commit, with submodules). Then follow the port's install guide (pinned link) from its build steps onward. Skip only the guide's step that clones or downloads this port's own repo, since that would fetch the latest code, which may not have been scanned. Keep every other step, including ones that download dependencies.
4. Build to your Vision Pro with your Apple ID. With a free developer account, sideloaded apps need re-signing periodically.
5. For extra caution, build from a separate macOS user account, since build scripts run with your permissions.

## What the labels mean

**Trust**, from highest to lowest:

- **✔ Verified by trevorbilt:** the curator ran the port on Apple Vision Pro. "Repo updated since" means the port has newer scanned code than the commit the curator tested.
- **Developer-verified:** the port's developer ran the current build on Apple Vision Pro, end to end.
- **Working:** the contributor reports it runs and is playable.
- **Partially working:** playable with notable bugs or missing features.
- **Not working:** does not currently run; listed for preservation.

Everything below "Verified by trevorbilt" is self-reported by whoever submitted the port.

**Plays as:** how the port plays on Vision Pro. A port can have several:

- **2D:** a flat picture, in a window beside your other apps or on a virtual screen.
- **3D immersive:** a stereo 3D screen in front of you, with your other apps put away, seen from the game's camera.
- **3D shared space:** the game's 3D world with real depth, in a window beside your other apps. Lean and you see around things.
- **3D shared space (stereo):** a stereo 3D picture seen from the game's camera, in a window beside your other apps. It has depth, but leaning doesn't show you around things.
- **3D tabletop:** the game's world as a miniature in your room, in real 3D you can walk around, with your other apps put away.
- **6DoF immersive:** inside the game world, all around you, with your head as the camera (first person or a chase view).
- **6DoF progressive:** the same, through a portal the Digital Crown widens and narrows.

**Curator's own port:** built by the curator, so you know who made it.

**Health:** "OK", or "⚠ May have issues" when the daily check found a problem. The port stays listed while its developer has time to fix it.

**Scan:** "Scanned <date> · N commits since" means the automated safety check covered the commit the links point to, and the repo has N newer commits that haven't been reviewed. "Reviewed by the curator" means the curator looked at that commit instead.

**TestFlight:** the developer's public beta on Apple's TestFlight, when the port's repo links one. It installs the developer's own build, which the safety check doesn't cover. "Beta full" means it isn't taking new testers right now. The daily check looks for the link and confirms it on Apple's site.

## Ports

Checking back in? [See what's new](WHATS-NEW.md): every port added or changed since day one, newest first. To hear about new ports each week, **Watch** this repo and pick **Custom**, then **Releases**.

| Game | Port | Developer | Plays as | Trust | Health | License | Last commit | Scan | Install guide | TestFlight |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| The Legend of Zelda: Twilight Princess | [Dusklight](ports/dusklight.md) | Kate Wilkins ([@KateWilkins](https://github.com/KateWilkins)) | 2D, 3D shared space, 3D shared space (stereo) | Developer-verified | OK | CC0-1.0 | 2026-12-31 | Scanned 2027-01-01 · 0 commits since | [AVP-INSTALL.md](https://github.com/KateWilkins/dusklight/blob/eb78256ad899bb64dd43fe010fdc25e6351e6a75/AVP-INSTALL.md) |  |
| Halo: Combat Evolved | [VISR](ports/visr.md) | [@steverice](https://github.com/steverice) | 2D, 3D immersive, 6DoF immersive | Developer-verified | OK | Apache-2.0 | 2026-12-31 | Scanned 2026-11-25 · 2202 commits since | [AVP-INSTALL.md](https://github.com/VISR-CE/visr/blob/f040bb74940af970c0f92e014ae0053ce3ce7e0a/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| Parasite Eve | [Parasite AVP](ports/parasite-avp.md) | A. Cervantez ([@Ywach404](https://github.com/Ywach404)) | 2D, 3D tabletop | Developer-verified | OK | MIT | 2026-12-02 | Scanned 2026-12-03 · 0 commits since | [AVP-INSTALL.md](https://github.com/Ywach404/parasite-avp/blob/5866a4f7a03caf7af0891ca14ecb6386d70a19d3/AVP-INSTALL.md) |  |
| Vampire: The Masquerade, Bloodlines | [Embrace](ports/embrace.md) | A. Cervantez ([@Ywach404](https://github.com/Ywach404)) | 2D, 3D immersive, 6DoF immersive | Developer-verified | OK | MIT | 2026-12-02 | Scanned 2026-12-02 · 0 commits since | [AVP-INSTALL.md](https://github.com/Ywach404/embrace/blob/bddf9dde0deffae58e01ca29b9395db636b867eb/AVP-INSTALL.md) |  |
| The Legend of Zelda: Breath of the Wild | [SheikahVision](ports/sheikahvision.md) | [@zlinoliver](https://github.com/zlinoliver) | 6DoF immersive | Developer-verified | OK | Custom license | 2026-11-23 | Scanned 2026-11-23 · 0 commits since | [AVP-INSTALL.md](https://github.com/zlinoliver/BotW-SheikahVision/blob/3a39c9171af84d6008dd57e02b7fd6fd3ec56e8e/AVP-INSTALL.md) |  |
| Grand Theft Auto: Vice City | [reVC for visionOS](ports/revc-visionos.md) | [@LowRiderXR](https://github.com/LowRiderXR) | 6DoF immersive | Developer-verified | OK | Custom license | 2026-11-18 | Scanned 2026-11-19 · 0 commits since | [AVP-INSTALL.md](https://github.com/LowRiderXR/revc-visionos-app/blob/9d5c1ae0a7ec61d1d387b42ea396ef50e265816c/AVP-INSTALL.md) |  |
| Quake | [QuakeAVP](ports/quakeavp.md) | A.Cervantez ([@Ywach404](https://github.com/Ywach404)) | 6DoF immersive | Developer-verified | OK | GPL-2.0 | 2026-11-17 | Scanned 2026-11-17 · 0 commits since | [AVP-INSTALL.md](https://github.com/Ywach404/QuakeAVP/blob/d953ffee02c39307e1f56e0f622830ec489ca7d3/AVP-INSTALL.md) |  |
| Wave Race: Blue Storm | [Wave Race: Blue Storm Recomp](ports/bluestorm-recomp.md) | [@ethannicholas](https://github.com/ethannicholas) | 6DoF immersive | Working | OK | MIT | 2027-01-01 | Scanned 2027-01-02 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/bluestorm-recomp/blob/9f36688979556fa306c2c47751f75818dee5a3ee/AVP-INSTALL.md) |  |
| F-Zero GX | [F-Zero GX Recomp](ports/fzerogx-recomp.md) | [@ethannicholas](https://github.com/ethannicholas) | 6DoF immersive | Working | OK | MIT | 2027-01-01 | Scanned 2027-01-02 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/fzerogx-recomp/blob/dd82df3ce9b5be39484d7cd96c892a76158ccb2c/AVP-INSTALL.md) |  |
| Metroid Prime 2: Echoes | [PrimedGun Echoes](ports/primedgun-echoes.md) | [@iChris4](https://github.com/iChris4) | 6DoF immersive | Working | OK | CC0-1.0 | 2027-01-01 | Scanned 2026-12-22 · 29 commits since | [AVP-INSTALL.md](https://github.com/iChris4/MetroidPrime2PortVR/blob/4e59cd13d22ca2d89361580e76fa635fc20142ff/AVP-INSTALL.md) |  |
| Metroid Prime | [PrimedGun 2.0](ports/primedgun.md) | [@iChris4](https://github.com/iChris4) | 6DoF immersive | Working | OK | CC0-1.0 | 2027-01-01 | Scanned 2027-01-02 · 0 commits since | [AVP-INSTALL.md](https://github.com/iChris4/MetroidPrimePortVR/blob/0c706a06792f139cf8db8023b9d31faa3fb7575c/AVP-INSTALL.md) |  |
| Star Trek: Voyager – The Arcade Game | [Voyager Arcade](ports/voyager-arcade-decomp.md) | [@kristenadd](https://github.com/kristenadd) | 2D | Working | OK | MIT | 2026-12-28 | Scanned 2026-12-28 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/voyager-arcade-decomp/blob/7729f66232c0c261c868fa2c5c656575430716fc/AVP-INSTALL.md) |  |
| GRID Legends | [GridLegendsVisionPro](ports/grid-legends-vision-pro.md) | [@kristenadd](https://github.com/kristenadd) | 2D | Working | OK | MIT | 2026-12-28 | Scanned 2026-12-28 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/grid-legends-vision-pro/blob/6fa628ffdb8e5aa5ea1afe476e52f77ac4537a2a/AVP-INSTALL.md) |  |
| Mario Kart Wii | [WiiCompiled Vision](ports/wiicompiled-vr.md) | [@iChris4](https://github.com/iChris4) | 2D, 3D immersive, 6DoF immersive | Working | OK | GPL-3.0 | 2026-12-27 | Scanned 2026-12-28 · 0 commits since | [AVP-INSTALL.md](https://github.com/iChris4/Wiicompiled_VR/blob/409722a030c817c354c8f97892d15c80a30a83c0/AVP-INSTALL.md) |  |
| World of Warcraft | [Slashplayed](ports/slashplayed.md) | [@paulstraw](https://github.com/paulstraw) | 2D | Working | OK | MIT | 2026-12-27 | Scanned 2026-12-27 · 0 commits since | [README.md](https://github.com/paulstraw/slashplayed/blob/8f77a0a4304f55bff8fffdbb97cdada1edcfc63f/README.md#get-started) · prebuilt app (not safety-checked) |  |
| Perfect Dark | [Perfect Dark](ports/perfect-dark.md) | [@rebelancap](https://github.com/rebelancap) | 2D, 3D immersive | Working | OK | Custom license | 2026-12-25 | Scanned 2026-12-26 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/perfect-dark-ios/blob/42f1253c1755705b8400ed7f60cd66512131df4d/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| Super Mario 64 | [Mario 64 MR for Apple Vision Pro](ports/mario64mr-visionos.md) | [@mikedinicola](https://github.com/mikedinicola) | 2D, 3D immersive, 3D tabletop | Working | OK | Custom license | 2026-12-23 | Scanned 2026-12-23 · 0 commits since | [AVP-INSTALL.md](https://github.com/mikedinicola/mario64mr/blob/144d3981dcf62a6b2a0322abd3480c0ee6fd4c57/AVP-INSTALL.md) |  |
| Super Mario 64 | [Mario 64 MR Vision](ports/mario64mr-vision.md) | [@zlinoliver](https://github.com/zlinoliver) | 2D, 3D immersive, 3D tabletop | Working | OK | Custom license | 2026-12-22 | Scanned 2026-12-22 · 0 commits since | [AVP-INSTALL.md](https://github.com/zlinoliver/mario64mr-vision/blob/1cd5e8bf08640e5e6ac30e7262abebfb6abd6bb8/AVP-INSTALL.md) |  |
| Daytona USA | [Daytona Vision](ports/daytona-vision.md) | [@djfumberger](https://github.com/djfumberger) | 2D, 3D immersive | Working | OK | GPL-3.0 | 2026-12-21 | Scanned 2026-12-21 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/daytona-vision/blob/0c0ccbb37f7f2f9d71009f12f54016e81adb9b85/AVP-INSTALL.md) |  |
| Luanti | [VoxelNative](ports/voxelnative.md) | [@bettse](https://github.com/bettse) | 6DoF immersive | Working | OK | Custom license | 2026-12-11 | Scanned 2026-12-12 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/voxelnative/blob/f8843fa7bbb78e84c6539cb528f15aae1f4c168a/AVP-INSTALL.md) | [Join the beta](https://testflight.apple.com/join/n6sD7wYX) |
| The Legend of Zelda: Ocarina of Time | [Ship of Harkinian](ports/ship-of-harkinian.md) | [@rebelancap](https://github.com/rebelancap) | 2D, 3D immersive, 6DoF immersive | Working | OK | MIT | 2026-12-08 | Scanned 2026-12-09 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/Shipwright-ios/blob/5225cf16f744c40a4eb7368fd1715696491f1f1b/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| The Legend of Zelda: The Wind Waker | [Wind Waker VR](ports/wind-waker-vr.md) | Trevorbilt ([@edgytoast](https://github.com/edgytoast)) | 2D, 3D shared space | Working · Curator's own port | OK | MIT | 2026-12-07 | Scanned 2026-12-08 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/windwaker-visionos/blob/aeb5cc0ba4c30e347ebf47f68bc86d7a761c7702/AVP-INSTALL.md) |  |
| Luigi's Mansion | [Luigi's Mansion VR](ports/luigis-mansion-vr.md) | Trevorbilt ([@edgytoast](https://github.com/edgytoast)) | 3D shared space, 3D tabletop | Working · Curator's own port | OK | No license stated | 2026-12-07 | Scanned 2026-12-08 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/luigismansion-visionos/blob/443ddd8616a9736057519a5e6fc881d0a2080e87/AVP-INSTALL.md) |  |
| Animal Crossing | [Animal Crossing VR](ports/animal-crossing-vr.md) | Trevorbilt ([@edgytoast](https://github.com/edgytoast)) | 3D shared space, 6DoF immersive, 6DoF progressive | Working · Curator's own port | OK | Custom license | 2026-12-07 | Scanned 2026-12-08 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/animalcrossing-visionos/blob/d174a41d2de16048c1741646416cdd86bb910751/AVP-INSTALL.md) |  |
| The Legend of Zelda: Twilight Princess | [Twilight Princess VR](ports/twilight-princess-vr.md) | Trevorbilt ([@edgytoast](https://github.com/edgytoast)) | 3D shared space, 6DoF immersive, 6DoF progressive | Working · Curator's own port | OK | CC0-1.0 | 2026-12-07 | Scanned 2026-12-08 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/tpvr-visionos/blob/c7540e7b0ac627e3dd22671e7ae477305b0b6026/AVP-INSTALL.md) |  |
| The Simpsons: Hit &amp; Run | [SHAR VR](ports/shar-visionos.md) | Trevorbilt ([@edgytoast](https://github.com/edgytoast)) | 3D shared space, 6DoF immersive, 6DoF progressive | Working · Curator's own port | OK | MIT | 2026-12-07 | Scanned 2026-12-08 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/shar-visionos/blob/0f9a34ee4fc4a4f5785b3068783811c28102f8e7/AVP-INSTALL.md) |  |
| Portal 2 | [Portal 2 VR](ports/portal-2-vr.md) | [@portal-in-the-visor](https://github.com/portal-in-the-visor) | 6DoF immersive | Working | OK | MIT | 2026-11-24 | Reviewed by the curator 2026-11-25 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/portal2-visionos/blob/28972ef727622acdaaa86b5a1ec0ffcd48c5101f/AVP-INSTALL.md) |  |
| Mario Kart 64 | [SpaghettiKart](ports/spaghettikart.md) | [@rebelancap](https://github.com/rebelancap) | 2D, 3D immersive | Working | OK | MIT | 2026-11-24 | Scanned 2026-11-25 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/SpaghettiKart-ios/blob/45f3c453635c9efccd8ad496b725dfd9b12222aa/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| Super Mario 64 | [Super Mario 64 Co-op Deluxe](ports/sm64coopdx.md) | [@rebelancap](https://github.com/rebelancap) | 2D, 3D immersive, 6DoF immersive | Working | OK | No license stated | 2026-11-24 | Scanned 2026-11-25 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/sm64coopdx-ios/blob/d86b448e49b65b628bda02587f48d918aff13b4b/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| Return to Castle Wolfenstein | [RTCW for Apple Vision Pro](ports/rtcw-avp.md) | [@florind-ens](https://github.com/florind-ens) | 2D, 6DoF immersive | Working | OK | GPL-3.0 | 2026-11-24 | Scanned 2026-11-25 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/RTCW-AVP/blob/6fceda49bad526872e181149b88427cb03ea7a82/AVP-INSTALL.md) |  |
| GoldenEye 007 | [GoldenEye 007](ports/goldeneye-xbla.md) | [@rebelancap](https://github.com/rebelancap) | 2D | Working | OK | Unlicense | 2026-11-24 | Scanned 2026-11-25 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/GoldenEye-Recomp-ios/blob/c9de4192319ea5569817c2c29c507d8c02d626dc/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| Half-Life: Alyx | [Glovebox](ports/half-life-alyx.md) | [@glovebox-vr](https://github.com/glovebox-vr) | 6DoF immersive | Working | OK | Custom license | 2026-11-24 | Scanned 2026-11-25 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/glovebox/blob/1ed85ff1ca6a15f6c844bd717d784bccff2383fb/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| Apotris | [Apotris](ports/apotris.md) | [@rebelancap](https://github.com/rebelancap) | 2D | Working | OK | AGPL-3.0 | 2026-11-24 | Scanned 2026-11-25 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/apotris-ios/blob/9ce76aa7dccd63cb3598551b1bfea97373bf6003/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| The Legend of Zelda: Majora's Mask | [2 Ship 2 Harkinian](ports/2ship2harkinian.md) | [@rebelancap](https://github.com/rebelancap) | 2D, 3D immersive | Working | OK | MIT | 2026-11-24 | Scanned 2026-11-25 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/2ship2harkinian-ios/blob/b824ce4d523b2cdb369b8e3736bdcca1b442f0e2/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| Banjo-Kazooie | [Lighthouse](ports/lighthouse.md) | [@rebelancap](https://github.com/rebelancap) | 2D, 3D immersive | Working | OK | MIT | 2026-11-24 | Scanned 2026-11-24 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/Lighthouse-ios/blob/8a2df6111c39e8f01f3b53f814dde59c17f8aac7/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| Star Fox 64 | [Starship](ports/starship.md) | [@rebelancap](https://github.com/rebelancap) | 2D, 3D immersive | Working | OK | MIT | 2026-11-24 | Scanned 2026-11-24 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/Starship-ios/blob/be3362808072233716d4fac09676507bb86e43cb/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| Celeste 64: Fragments of the Mountain | [Mountain 64](ports/mountain-64.md) | [@LowRiderXR](https://github.com/LowRiderXR) | 6DoF immersive | Working | OK | Custom license | 2026-11-16 | Scanned 2026-11-16 · 0 commits since | [AVP-INSTALL.md](https://github.com/LowRiderXR/mountain64-visionos-app/blob/2955eba09694581c2c45fce1febac103d18be8c8/AVP-INSTALL.md) | [Join the beta](https://testflight.apple.com/join/bGjuRjfg) |
| Jedi Outcast and Jedi Academy | [JKXR for Apple Vision Pro](ports/jkxr.md) | [@myMartek](https://github.com/myMartek) | 6DoF immersive | Working | OK | GPL-2.0 | 2026-11-16 | Reviewed by the curator 2026-11-16 · 0 commits since | [AVP-INSTALL.md](https://github.com/myMartek/JKXR/blob/a94c94603d06295956d3b5c100e4d8a836a5b0c8/AVP-INSTALL.md) |  |
| The Elder Scrolls V: Skyrim VR | [Skyrim VR on Apple Vision Pro](ports/skyrim-vr.md) | [@gseddon](https://github.com/gseddon) | 6DoF immersive | Working | OK | MIT | 2026-11-15 | Scanned 2026-11-15 · 41 commits since | [AVP-INSTALL.md](https://github.com/gseddon/Skyrim-VR-Vision-Pro/blob/c036b4e4b3580c5ee5442540f0d14b912153c584/AVP-INSTALL.md) |  |
| Half-Life | [Lambda VisionPro](ports/half-life-vr.md) | Ixion ([@illixion](https://github.com/illixion)) | 6DoF immersive | Working | OK | GPL-3.0 | 2026-11-02 | Reviewed by the curator 2026-11-13 · 0 commits since | [AVP-INSTALL.md](https://github.com/illixion/halflife-visionos/blob/d7555089b164ac6004cc02111ef2b122321dc11f/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| Super Mario Galaxy | [GalaxyVision](ports/galaxyvision.md) | [@palex0481](https://github.com/palex0481) | 2D, 3D shared space (stereo) | Working | OK | GPL-3.0 | 2026-10-26 | Scanned 2026-10-30 · 0 commits since | [AVP-INSTALL.md](https://github.com/palex0481/GalaxyVision-AVP/blob/7ade570d09f703603de170a33fce1ab16b81cab9/AVP-INSTALL.md) |  |
| The Legend of Zelda: Tears of the Kingdom | [MacNativeGames](ports/macnativegames-totk.md) | [@ly05010419](https://github.com/ly05010419) | 2D | Partially working | OK | MIT | 2027-01-01 | Reviewed by the curator 2026-11-16 · 1430 commits since | [docs/install.md](https://github.com/ly05010419/MacNativeGames/blob/31aa41b4101a413f69113985120ba095e1c9586f/docs/install.md) |  |
| Minecraft: Java Edition | [AVPcraft](ports/avp-craft.md) | Zach Schwendiman ([@zschwendi](https://github.com/zschwendi)) | 2D, 6DoF immersive | Partially working | OK | Custom license | 2026-12-20 | Reviewed by the curator 2026-12-21 · 0 commits since | [AVP-INSTALL.md](https://github.com/zschwendi/avp-craft/blob/5614e170a575df330a3975a42b97417e918a4598/AVP-INSTALL.md) |  |
| Halo: Combat Evolved | [117](ports/117-vision.md) | Zach Schwendiman ([@zschwendi](https://github.com/zschwendi)) | 2D, 6DoF immersive | Partially working | OK | Custom license | 2026-12-20 | Scanned 2026-12-21 · 0 commits since | [AVP-INSTALL.md](https://github.com/zschwendi/117-vision/blob/bda9e46216c884e6f439eddd19d0ba9ccd0ccac8/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| Cyberpunk 2077 | [VXpro](ports/vxpro.md) | [@Ag3497120](https://github.com/Ag3497120) | 6DoF immersive | Partially working | OK | MIT | 2026-12-06 | Scanned 2026-12-07 · 0 commits since | [AVP-INSTALL.md](https://github.com/Ag3497120/VXpro/blob/02febbe1ccf5c553182ef5a9f72b16740c596fa2/AVP-INSTALL.md) |  |
| Pokémon Red, Blue and Yellow | [Gen1 Vision](ports/pokemon-gen1recomp.md) | [@myMartek](https://github.com/myMartek) | 2D | Partially working | OK | MIT | 2026-11-24 | Scanned 2026-11-25 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/gen1recomp/blob/8b80c37f62eaeeb37b2d762e8d271732b5b9bde1/AVP-INSTALL.md) |  |
| Crash Team Racing | [CTRPad for Vision Pro](ports/ctrpad.md) | [@eurobob](https://github.com/eurobob) | 2D, 3D immersive, 6DoF immersive | Partially working | OK | Custom license | 2026-11-24 | Scanned 2026-11-25 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/ctrpad/blob/038cf146f2e1421ea36f6692bc4367ad8f66e4ff/AVP-INSTALL.md) |  |
| Jak and Daxter | [Dark Eco](ports/dark-eco.md) | Zach Schwendiman ([@zschwendi](https://github.com/zschwendi)) | 2D | Partially working | OK | No license stated | 2026-11-15 | Scanned 2026-11-16 · 0 commits since | [AVP-INSTALL.md](https://github.com/zschwendi/dark-eco/blob/f4be973817c26257ff638a1ebd43ede23f96f8a7/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

## Emulators

Emulators that run on the headset and play a console's own games. They're held to the same checks as the ports above. You supply your own console files and games, and the install guide says which ones.

| Plays | Emulator | Developer | Plays as | Trust | Health | License | Last commit | Scan | Install guide | TestFlight |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Nintendo Switch and Switch 2 games | [nxnative](ports/nxnative.md) | [@KateWilkins](https://github.com/KateWilkins) | 2D, 3D shared space (stereo) | Working | OK | MIT | 2027-01-01 | Reviewed by the curator 2027-01-01 · 161 commits since | [AVP-INSTALL.md](https://github.com/KateWilkins/nxnative/blob/48d1aa6ae8373872197400ed91dc87ba71987bb9/AVP-INSTALL.md) |  |
| NES, SNES, N64, PlayStation and more | [RetroArch for Apple Vision Pro](ports/retroarch-visionos.md) | [@rebelancap](https://github.com/rebelancap) | 2D, 3D tabletop | Working | OK | GPL-3.0 | 2026-12-24 | Scanned 2026-12-24 · 0 commits since | [AVP-INSTALL.md](https://github.com/edgytoast/RetroArch-visionos/blob/052478b5e84712d617d400c8bbdcd2d6281cadb2/AVP-INSTALL.md) · prebuilt app (not safety-checked) |  |
| Original Xbox games | [Xbawks](ports/xbawks.md) | A.Cervantez ([@Ywach404](https://github.com/Ywach404)) | 2D | Working | OK | GPL-2.0 | 2026-12-13 | Scanned 2026-12-13 · 0 commits since | [AVP-INSTALL.md](https://github.com/Ywach404/xbawks-avp/blob/dc91d24c24f51874de32e4d3de986309769256b6/AVP-INSTALL.md) |  |
| Xbox 360 games | [720](ports/720.md) | A.Cervantez ([@Ywach404](https://github.com/Ywach404)) | 2D | Partially working | OK | GPL-2.0 | 2026-12-01 | Scanned 2026-12-05 · 0 commits since | [AVP-INSTALL.md](https://github.com/Ywach404/720-avp/blob/b06b1c39c8ed113856a74228178d2eb2be92a4c4/AVP-INSTALL.md) |  |
| Nintendo 3DS games | [Holofold](ports/holofold.md) | [@zlinoliver](https://github.com/zlinoliver) | 3D shared space (stereo) | Partially working | OK | GPL-2.0 | 2026-11-25 | Scanned 2026-11-25 · 0 commits since | [AVP-INSTALL.md](https://github.com/zlinoliver/Holofold/blob/c646470c3eeb06365846edb94b7a4fdb7870da2c/AVP-INSTALL.md) |  |

## Unavailable ports

These ports were listed here and are no longer available. They're kept as a record that the work existed, so nobody has to wonder whether a game was ported before. There are no links and no copies. If a port comes back, it moves back up.

| Game | Port | Developer | Credits | Listed | Unavailable since | Reason | Last scanned commit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Euro Truck Simulator 2 | Euro Truck Simulator 2 VR on Apple Vision Pro | @icykona | icykona (The visionOS port), gseddon (Skyrim VR on Apple Vision Pro, the VXRuntime port it builds on), Ag3497120 (VeRantyx, the x86-64 to ARM64 recompiler and Windows layer), Supreeeme (xrizer, OpenVR on OpenXR), shinyquagsire23 (Klepton, the source of its visionOS OpenXR provider), SCS Software (Original game) | 2026-12-07 | 2026-12-24 | Repo deleted or made private | 16538843c1ab4cd32fc02659f5067fa9a3ddf7cf |
| PAYDAY 2 | PAYDAY 2 VR on Apple Vision Pro | @icykona | icykona (The visionOS port), gseddon (Skyrim VR on Apple Vision Pro, the VXRuntime port it builds on), Ag3497120 (VeRantyx, the x86-64 to ARM64 recompiler and Windows layer), Supreeeme (xrizer, OpenVR on OpenXR), shinyquagsire23 (Klepton, the source of its visionOS OpenXR provider), OVERKILL Software / Starbreeze (Original game) | 2026-12-21 | 2026-12-24 | Repo deleted or made private | 6cd05c780d238b56c88090a7e0f8858e3836c5cf |
| Phasmophobia | Phasmophobia VR on Apple Vision Pro | @icykona | icykona (The visionOS port), gseddon (Skyrim VR on Apple Vision Pro, the VXRuntime port it builds on), Ag3497120 (VeRantyx, the x86-64 to ARM64 recompiler and Windows layer), Supreeeme (xrizer, OpenVR on OpenXR), shinyquagsire23 (Klepton, the source of its visionOS OpenXR provider), Kinetic Games (Original game) | 2026-12-07 | 2026-12-24 | Repo deleted or made private | f1651224f9d66be1bd4d7e23bbf8a0b9fd5b5a50 |
| Grand Theft Auto V | V | Zach Schwendiman (@zschwendi) | Muguet (Native WASM runtime foundation) | 2026-10-29 | 2026-11-19 | Repo blocked for legal reasons (HTTP 451). Takedown inferred; no notice seen | 941b9b27bc99a42f32d8a08db7ffb7b7ec728fe5 |

## Developers: get your port listed

Read [CONTRIBUTING.md](CONTRIBUTING.md), or give your coding agent the [avp-index-submit skill](skills/avp-index-submit/SKILL.md). Clean submissions merge on their own after a queued safety check.

## Data

- [JSON feed](feed/v1/index.json) ([schema](schema/feed-v1.schema.json), [versioning policy](docs/feed.md))
- [llms.txt](https://raw.githubusercontent.com/edgytoast/avp-ports-index/main/llms.txt)

Entries and feed data are [CC0-1.0](LICENSE-DATA); the tooling is [MIT](LICENSE).

## Reports and takedowns

Found something broken or malicious? [Open a report issue](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Rights holders: see [SECURITY.md](SECURITY.md#takedown) or email admin@trevorbilt.com.

## More from Trevorbilt

Apps for Apple Vision Pro from the curator of this index.

| | |
| --- | --- |
| <a href="https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-index&mt=8"><img src="https://trevorbilt.com/assets/loose-papers-icon-DJ006cPT.png" alt="Loose Papers icon" width="64"></a> | **[Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-index&mt=8)**<br>A reader for your own books and comics \(PDF, EPUB, CBR and CBZ\), with page turns that follow your hand. It's free to download, and your first three hours of reading are free. |
| <a href="https://apps.apple.com/app/apple-store/id6757321188?pt=127797875&ct=gh-index&mt=8"><img src="https://trevorbilt.com/assets/papas-icon-DUIo8ARw.png" alt="Papa's Ball &amp; Tee icon" width="64"></a> | **[Papa's Ball &amp; Tee](https://apps.apple.com/app/apple-store/id6757321188?pt=127797875&ct=gh-index&mt=8)**<br>A small balancing game that rests in your space, for a quick challenge you never quite master. |

---

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
