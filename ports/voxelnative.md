# VoxelNative

**Luanti** · originally on PC (2010)
Port by [@bettse](https://github.com/bettse)

Start with this command, which gets exactly the code that was scanned:

```
git clone https://github.com/edgytoast/voxelnative && cd voxelnative && git checkout f8843fa7bbb78e84c6539cb528f15aae1f4c168a && git submodule update --init --recursive
```

Then follow the [install guide](https://github.com/edgytoast/voxelnative/blob/f8843fa7bbb78e84c6539cb528f15aae1f4c168a/AVP-INSTALL.md) from its build steps. Skip only its step that clones or downloads this repo, which would fetch newer code that may not have been scanned; keep every other step, including dependency downloads.

| | |
| --- | --- |
| Trust | Working |
| Status | Working: Joining a server and playing works in the headset, with VoxeLibre as the daily driver. The README calls it a work in progress, rough in places. |
| Plays as | 6DoF immersive |
| Health | OK |
| Scan | Scanned 2026-12-12 · 0 commits since |
| Source (scanned) | [edgytoast/voxelnative at f8843fa7bbb7](https://github.com/edgytoast/voxelnative/tree/f8843fa7bbb78e84c6539cb528f15aae1f4c168a) |
| Install guide | [AVP-INSTALL.md at f8843fa7bbb7](https://github.com/edgytoast/voxelnative/blob/f8843fa7bbb78e84c6539cb528f15aae1f4c168a/AVP-INSTALL.md) |
| Repo | [edgytoast/voxelnative](https://github.com/edgytoast/voxelnative) |
| License | Custom license |
| Last commit | 2026-12-11 |
| visionOS | 26.0 or later |
| Input | game controller |
| Tags | luanti, minetest, voxelibre, voxel, sandbox, vr, 6dof |

A native Swift and Metal Luanti \(Minetest\) client for Apple Vision Pro. It speaks the Luanti protocol to any server and renders the world per eye in full immersion; walk, dig, place and craft with PS VR2 Sense controllers or a Bluetooth keyboard. Listed from a copy with an install guide.

## Credits

- [bettse](https://github.com/bettse/voxelnative): VoxelNative, the Apple Vision Pro client
- [Trevorbilt](https://trevorbilt.com): Install guide and AVP Ports Index listing
- [Luanti](https://github.com/luanti-org/luanti): The engine whose network protocol this client reimplements
- [VoxeLibre](https://github.com/VoxeLibre/VoxeLibre): The game it's built and tested against
- [BigInt](https://github.com/attaswift/BigInt): Third-party code \(MIT\)
- Luanti contributors: Original game

## Upstream projects

- <https://github.com/bettse/voxelnative>
- <https://github.com/luanti-org/luanti>

## Support the index

The index runs about $220 a month between safety checks, AI help and the time spent hunting down ports. If it got a game onto your headset, you can [buy me a coffee](https://buymeacoffee.com/adminpz) to help keep it running.

**From the curator:** [Loose Papers](https://apps.apple.com/app/apple-store/id6755368606?pt=127797875&ct=gh-port&mt=8), a reader for your own books and comics (PDF, EPUB, CBR and CBZ), with page turns that follow your hand. It's free to download, and your first three hours of reading are free.

---

This index only links to the developer's own repository. Automated checks and an AI safety check can miss things, and they can't confirm the port runs on Apple Vision Pro. Building runs the port's build scripts on your Mac with your permissions. You must own the game and supply your own legally obtained game files. [Report a problem](https://github.com/edgytoast/avp-ports-index/issues/new?template=report-entry.yml).

Curated by trevorbilt · [trevorbilt.com](https://trevorbilt.com)
