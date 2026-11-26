<sub>[← Back to the README](../README.md)</sub>

# Provenance

## Source

This repository holds the team's finished 2024 game: the Twine source (`Home.twee`), the compiled game (`index.html`), and its 65 images and 10 audio files.

## Changes since the 2024 version

Three one-line corrections, made in both `Home.twee` and `index.html`:

- `ReportingSuccess` plays the `success` sound (the name was misspelt).
- `WaterfallDiscovery` closes its `<<audio>>` macro.
- The `thinking` track points to `thinking.mp3`.

Nothing else in the game, its art or its audio has changed.

## Added for GitHub

- The README, these notes, the story map and the screenshots.
- The two test suites in `tests/` and the GitHub Actions workflow that runs them.
- [`SHA256SUMS.txt`](SHA256SUMS.txt), checksums for the game files.
- `.gitignore`, and `.nojekyll` so GitHub Pages serves the game as it is.

## Not included

The custom font files (see [ASSET-AND-LICENSING.md](ASSET-AND-LICENSING.md)), the team's original Git metadata, and macOS system files.

## Authors

Leah Weldon, Anthony Rowe, Aoife Hayes, Holly Kennelly, Yuuv Jauhari and Rishi R. Kataria. See [CONTRIBUTORS.md](CONTRIBUTORS.md).
