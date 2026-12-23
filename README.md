# Wednesday Platformer

[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/)
[![Arcade 3.x](https://img.shields.io/badge/arcade-3.x-orange.svg)](https://api.arcade.academy/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Assets: CC0](https://img.shields.io/badge/Assets-CC0%201.0-lightgrey.svg)](assets/LICENSE.txt)
[![uv](https://img.shields.io/badge/managed%20with-uv-purple.svg)](https://docs.astral.sh/uv/)

A lightweight, hackable 2D platformer boilerplate built with **Python** and **Arcade 3.x**, pre-loaded with 150 free CC0 Kenney sprites so you can jump straight into designing levels and building game mechanics.

## Features

- **Instant setup** with `uv` and a clean 4-file source layout
- **ASCII-art level builder** — design new levels in seconds using characters (`#`, `P`, `C`, `^`, `B`, `G`)
- **Auto-tiling & 6 tile themes** — switch `TILE_THEME` in `config.py` between `grass`, `dirt`, `stone`, `snow`, `sand`, and `planet`
- **150 free CC0 sprites** included in `assets/` (tiles, items, enemies, and animated robot player frames)
- **Polished platformer basics** — variable-height jumping (short hop vs. full jump), bounce pads, smooth camera follow, coins, spikes, and optional multi-jump
- **Pair-programming friendly** — edit levels in `levels.py` while someone else adds mechanics in `main.py` / `entities.py`

## Quick Start

### Prerequisites

- [Python 3.13](https://www.python.org/downloads/)
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

### Run the Game

```bash
git clone https://github.com/MustD/arcade.git
cd arcade
uv run platformer
```

You can also run it as a module:

```bash
uv run python -m platformer
```

## Controls

| Action | Keys |
| :--- | :--- |
| **Move Left / Right** | `A` / `D` or `Left` / `Right` |
| **Jump** *(tap for short hop, hold for full jump)* | `Space`, `W`, or `Up` |
| **Restart Level** | `R` |
| **Play Again** *(on win screen)* | `Enter` or `R` |

## Project Structure

```text
.
├── assets/                   # 150 CC0 Kenney PNGs (tiles, items, enemies, player)
│   └── LICENSE.txt           # CC0 1.0 asset license
├── src/platformer/
│   ├── config.py             # Physics, window size, colors, MAX_JUMPS, TILE_THEME
│   ├── levels.py             # ASCII-art level definitions
│   ├── entities.py           # Auto-tiling sprite builder and level loader
│   └── main.py               # Game loop, collisions, camera, and HUD
├── GETTING_STARTED.md        # Hackathon guide, level-design tips, and quick hacks
└── pyproject.toml            # Project metadata and dependencies
```

## Hacking & Level Design

See [GETTING_STARTED.md](GETTING_STARTED.md) for a walkthrough on:
- Creating new ASCII levels in 30 seconds
- Enabling double jump and swapping tile themes
- Adding sound effects, patrolling enemies, Tiled maps, or local 2-player co-op

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Credits & License

- **Code:** Licensed under the [MIT License](LICENSE).
- **Art Assets:** [Kenney](https://kenney.nl) Platformer Art Pack, licensed under [CC0 1.0 Universal (Public Domain)](assets/LICENSE.txt).
