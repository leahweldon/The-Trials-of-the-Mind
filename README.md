<div align="center">

# The Trials of the Mind

**An illustrated branching mystery with 89 scenes, 8 endings and a story that changes with every choice.**

[![Tests](https://github.com/leahweldon/The-Trials-of-the-Mind/actions/workflows/verify.yml/badge.svg)](https://github.com/leahweldon/The-Trials-of-the-Mind/actions/workflows/verify.yml)
![Twine](https://img.shields.io/badge/Twine-SugarCube%202.36-1f4e46)
![HTML · CSS · JavaScript](https://img.shields.io/badge/HTML%20·%20CSS%20·%20JavaScript-c9a227)

### [▶ Play it in your browser](https://leahweldon.github.io/The-Trials-of-the-Mind/)

</div>

![Playing from the opening scene to the Global Visionary ending](docs/screenshots/playthrough.gif)

You wake in a dim chamber in front of a glowing podium. *"Welcome, Participant. Your elective begins now."* From there it's up to you: search the room and find a key, take on the Labyrinth's riddles, win a debate in the Arena, follow a map into the forest, or uncover a hidden archive. Your choices decide which of eight endings you reach.

The game was made by a team of six for TEU00062 *Engaging in the Digital World* at Trinity College Dublin (2024), to explore how choice, challenge, images and sound keep players engaged. I wrote the story and designed its branching.

| | |
|---|---|
| **Scenes** | 89 story passages joined by 154 choice links |
| **Endings** | 8, from *Ethical Leader* to *Isolated Scholar* |
| **Art and sound** | 65 scene illustrations and 10 sound effects and music tracks |
| **Built with** | Twine and the SugarCube 2 story format, custom HTML, CSS and JavaScript |

## Gameplay

- **Choices that branch and merge.** Routes run through the Labyrinth, the Arena, the forest, the ruins and a hidden archive, and cross back over each other, so the same scene can lead to different places depending on how you got there.
- **An inventory that opens new paths.** Items go into your backpack as you find them: a Mysterious Key, a Glowing Orb, a Holographic Map and a Cryptic Note. The key unlocks routes that aren't there without it:

  ```twee
  <<if $backpack.has("Mysterious Key")>>
  [[Use the 'Mysterious Key' on a locked compartment->SecretCompartment]]
  <<else>>
      There also seems to be a locked compartment.
  <</if>>
  ```
- **A debate you type yourself.** In the Arena every keystroke types the next letter of your argument, an illustrated opponent answers back, and the verdict is down to chance.
- **A map puzzle.** Swap the torn map pieces into the right order to reveal the path to the temple.
- **Chance.** Some outcomes are rolled with SugarCube's `either()`, so replaying can play out differently.
- **A custom interface.** A styled sidebar with save, restart, back and forward controls, scene-by-scene sound, and pop-up notifications when you find something. The settings menu has a light and dark theme, a text-size option and a choice of fonts.

## The story map

Every scene and choice in the game, drawn from the Twine source with Graphviz. The opening scene is green and the eight endings are gold.

![A map of all the game's scenes and the links between them](docs/story-map.png)

## Scenes

| | | |
|:---:|:---:|:---:|
| <img src="images/image38.jpg" width="250" alt="The Arena, a packed amphitheatre"><br>**The Arena** | <img src="images/image50.jpg" width="250" alt="The Labyrinth, a maze of light"><br>**The Labyrinth** | <img src="images/image48.jpg" width="250" alt="A hooded figure studying manuscripts in a hidden library"><br>**The hidden library** |
| <img src="images/image17.jpg" width="250" alt="A waterfall in the forest"><br>**The waterfall** | <img src="images/image33.jpg" width="250" alt="A hooded figure in front of a glowing holographic map"><br>**The holographic map** | <img src="images/image47.jpg" width="250" alt="A council meeting around a glowing table"><br>**The council** |

## Tests

Two test suites run on every push in [GitHub Actions](.github/workflows/verify.yml).

**[`tests/play_through.py`](tests/play_through.py)** plays the game in a headless Chromium browser with Playwright. It opens all 89 scenes and checks that each one renders without an error, with no leftover markup and with every image loaded. Then it plays from the opening scene to **every one of the eight endings**, clicking links the way a player would. It works out each route from the Twine source, including the detour for the key.

```text
PASS: 89 passages render, with every image loading
PASS: reached AcademicPioneerEnding in 8 choices
PASS: reached GlobalVisionaryEnding in 9 choices
...
PASS: all 8 endings reached by clicking through from the opening scene
```

**[`tests/verify_project.py`](tests/verify_project.py)** checks the source itself, using only the standard library: every link points to a scene that exists, every image and sound file it mentions is present, and the compiled game contains exactly the scenes in the source.

## Run it locally

```bash
python3 -m http.server 8000             # then open http://localhost:8000
python3 tests/verify_project.py         # source checks
pip install playwright && python -m playwright install chromium
python3 tests/play_through.py           # browser play-through
```

[`Home.twee`](Home.twee) is the full Twine source, with every scene, the story's JavaScript and its stylesheet. It can be imported into [Twine](https://twinery.org/) or built with [Tweego](https://www.motoslave.net/tweego/). [`index.html`](index.html) is the compiled game, which is what GitHub Pages serves.

## Project structure

```text
.
├── Home.twee            # Twine source: scenes, JavaScript and CSS
├── index.html           # the compiled, playable game
├── images/              # 65 scene illustrations and the logo
├── music/               # 10 sound effects and music tracks
├── tests/
│   ├── play_through.py  # browser play-through with Playwright
│   └── verify_project.py
├── docs/
│   ├── story-map.png
│   ├── screenshots/
│   ├── CONTRIBUTORS.md
│   ├── TECHNICAL-NOTES.md
│   ├── ASSET-AND-LICENSING.md
│   └── PROVENANCE.md
└── .github/workflows/verify.yml
```

## Team

**Leah Weldon · Anthony Rowe · Aoife Hayes · Holly Kennelly · Yuuv Jauhari · Rishi R. Kataria**

I wrote the main story and designed its branching, planned the inventory interactions, worked on the CSS and JavaScript styling and the sidebar, helped bring in the illustrations, and tested the game. Rishi led the build in Twine, Yuuv produced the illustrations, Anthony worked on the story and audio, and Aoife and Holly wrote endings. See [CONTRIBUTORS.md](docs/CONTRIBUTORS.md) for everyone's part.

## Credits

Built on [SugarCube](https://www.motoslave.net/sugarcube/2/) by Thomas Michael Edwards, with [Chapel's](https://github.com/ChapelR) SugarCube macros for the inventory, speech boxes, `<<swap>>` and `<<typesim>>`. Their credits and licence notices are kept in the game files. See [ASSET-AND-LICENSING.md](docs/ASSET-AND-LICENSING.md) for the art, sound and fonts.
