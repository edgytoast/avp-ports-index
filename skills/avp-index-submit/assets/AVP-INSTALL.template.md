# Installing <Port name> on Apple Vision Pro

<One sentence on what this port is and which project it builds on.>

## Requirements

- A Mac with Xcode <version> or later
- Apple Vision Pro on visionOS <version> or later
- An Apple ID (a free developer account works; sideloaded apps then need re-signing every 7 days)
- Your own copy of <game> on <original platform>, and its game files (see Game files)
- <Anything else: a game controller, disk space, tools installed with Homebrew>

## Game files

You need to supply your own game files, legally obtained from a copy you own. This repository contains none.

<!-- State what's required; never say how to obtain, dump, extract, decrypt or convert game files or keys. A tool the port's own build or setup needs is listed as a dependency like any other, even if it also handles game files. -->

- <What's required: the game, region and version, the file format, and any keys from the same device, each as a requirement>
- <Where to put them, with exact file or folder names>
- <How to check they're right, such as a checksum or a file count>

## Build

Start from a checkout of this repository. (The AVP Ports Index gives players a command that clones this repo at the exact commit it scanned, with submodules, so these steps should work from any existing checkout.)

1. <Fetch dependencies, if any, and say exactly where they come from and which version>
2. <Open the Xcode project or workspace>
3. <Pick the scheme and set your signing team>

## Install on Apple Vision Pro

1. <Pair the headset with Xcode, if you haven't already>
2. <Build and run to the device>
3. <First launch notes, such as trusting the developer profile in Settings>

## Controls and known issues

- <Controls>
- <Known issues>
