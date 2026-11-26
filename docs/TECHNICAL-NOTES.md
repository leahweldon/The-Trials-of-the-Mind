<sub>[← Back to the README](../README.md)</sub>

# Technical notes

## Story structure

The game starts at `Awakening`. From there, routes lead through the key and the locked door, the podium's trials (the Labyrinth and the Arena), the forest and temple, and a hidden archive. Routes cross back over each other, and finish at one of eight endings. [`story-map.png`](story-map.png) shows every scene and link.

`Home.twee` declares SugarCube **2.36.1** and has 98 passages: 89 story scenes plus the special passages for the title, start-up, interface, JavaScript and stylesheet. The scenes are joined by 154 `[[...]]` links, with more routes made by `<<link>>` macros and `either()`.

## How it's built

| Part | Where |
|---|---|
| Start-up: audio tracks, the speaking character and the backpack | `StoryInit` |
| Custom sidebar with save, restart, back and forward | `StoryInterface` and `StoryScript` |
| Settings for font, text size and light or dark theme | `StoryScript` |
| Inventory | Chapel's Simple Inventory: `<<newinv>>`, `<<pickup>>` and `$backpack.has()` checks |
| Debate | Chapel's `<<typesim>>` for typing your argument and `<<say>>`-style speech boxes for the opponent |
| Map puzzle | Chapel's `<<swap>>`, with `<<replace>>` revealing the path once the pieces are in order |
| Chance | SugarCube's `either()` |
| Scene images and sound | `<<image>>` and `<<audio ... play>>` in each scene |
| Look and feel | `StoryStylesheet` |

## Tests

```bash
python3 tests/verify_project.py   # source, links, media and compiled passages
python3 tests/play_through.py     # renders every scene and reaches all 8 endings in Chromium
```

`play_through.py` finds the shortest route to each ending from the links in `Home.twee`. Because the key changes which links appear, it tracks whether the player is carrying it. It then clicks along each route in a fresh browser session.
