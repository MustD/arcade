# Getting Started — Wednesday Platformer Boilerplate

Everything is pre-wired with **Python + Arcade** so you can run the game right away and spend the whole evening building levels, mechanics, and fun twists.

---

## 1. Run It Right Now

```bash
uv run platformer
```
*(Or `uv run python -m platformer`, or run `src/platformer/main.py` from IntelliJ.)*

### Controls
- **Move:** `A` / `D` or `Left` / `Right`
- **Jump:** `Space`, `W`, or `Up` *(tap for short hop, hold for full jump)*
- **Restart current level:** `R`

---

## 2. Project Map (Only 4 Files!)

| File / Dir | What's inside | Good for... |
| :--- | :--- | :--- |
| `src/platformer/config.py` | Speed, gravity, jump height, `MAX_JUMPS`, `TILE_THEME` | Quick game-feel & theme tuning |
| `src/platformer/levels.py` | ASCII-art level grids (`#`, `P`, `C`, `^`, `B`, `G`) | Designing new levels in 30 seconds |
| `src/platformer/entities.py` | Turns ASCII characters into tiled sprites | Adding new block types or swapping PNGs |
| `src/platformer/main.py` | Game loop, physics, collisions, camera, HUD | Adding mechanics, enemies, sound effects, screens |
| `assets/` | 150 free CC0 Kenney PNGs (`tiles/`, `items/`, `enemies/`, `player/`) | Ready-to-use sprites for new blocks, enemies & Tiled maps |

> **2-Person Git Tip:** One person edits `levels.py` (designing levels), while the other edits `main.py` / `entities.py` (adding new mechanics or enemies) — zero merge conflicts!

---

## 3. How to Design a New Level (30 Seconds)

Open `src/platformer/levels.py` and draw with characters:

| Char | Meaning |
| :---: | :--- |
| `#` | Solid platform / wall |
| `P` | Player start position |
| `C` | Coin |
| `^` | Spike (resets level on touch) |
| `B` | Bounce pad (super jump!) |
| `G` | Goal flag (next level / win) |
| `.` | Empty air |

Copy `LEVEL_2`, rename it `LEVEL_3`, edit the grid, and add `("Level 3: Your Name", LEVEL_3)` to `LEVELS`.

---

## 4. Easy First Hacks (Pick Any to Start!)

1. **Instant Double Jump (5 sec):** In `config.py`, change `MAX_JUMPS = 1` to `MAX_JUMPS = 2`.
2. **Add Sound Effects (5 min):**
   - Generate `.wav` files at [sfxr.me](https://sfxr.me/) and drop them in `assets/`.
   - Load once in `PlatformerGame.__init__`: `self.jump_sfx = arcade.load_sound("assets/jump.wav")`
   - Play on jump/coin/death: `arcade.play_sound(self.jump_sfx)`
3. **Re-Skin the World in 5 Seconds:**
   - In `config.py`, change `TILE_THEME = "grass"` to `"stone"`, `"snow"`, `"sand"`, `"dirt"`, or `"planet"`.
   - Browse `assets/tiles/`, `assets/items/`, `assets/enemies/`, and `assets/player/` for 150 free CC0 tiles (crates, bricks, bridges, ladders, lava, water, doors, gems, keys, slimes, frogs, saws, and robot animation frames).
4. **Upgrade to Visual Tilemaps (Tiled):**
   - Install [Tiled](https://www.mapeditor.org/), paint layers (`Walls`, `Coins`, `Spikes`), save as `maps/level_1.tmj`, and load with `arcade.load_tilemap("maps/level_1.tmj")`.
5. **Add Patrolling Enemies (20 min):**
   - Add `E` in `levels.py`, give each enemy `enemy.change_x = 2`, update them in `on_update`, and reverse direction when they hit a wall or edge. Stomp from above (`player.change_y < 0`) to defeat them!
6. **Local 2-Player Co-Op! (25 min):**
   - Add `Q` for Player 2 spawn in `levels.py`, create a second `PhysicsEnginePlatformer`, bind P1 to `WASD` and P2 to `Arrow Keys`, and point the camera at the midpoint between both players.
