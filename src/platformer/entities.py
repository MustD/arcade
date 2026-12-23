"""Sprite builders and level loader.

Loads free CC0 PNG tiles from the local `assets/` folder (see `assets/LICENSE.txt`).
Swap `TILE_THEME` in `config.py` ("grass", "stone", "snow", "sand", "dirt", "planet")
to instantly re-skin every level!
"""

from dataclasses import dataclass
from pathlib import Path
import arcade
from platformer import config

ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"
TILES_DIR = ASSETS_DIR / "tiles"
ITEMS_DIR = ASSETS_DIR / "items"
PLAYER_DIR = ASSETS_DIR / "player"
ENEMIES_DIR = ASSETS_DIR / "enemies"


@dataclass
class LevelData:
    name: str
    player: arcade.Sprite
    walls: arcade.SpriteList
    coins: arcade.SpriteList
    spikes: arcade.SpriteList
    bounces: arcade.SpriteList
    goals: arcade.SpriteList
    enemies: arcade.SpriteList


def _wall_tile_path(grid: list[str], row_idx: int, col_idx: int) -> Path:
    """Pick the matching auto-tile PNG based on neighboring '#' cells."""
    theme = config.TILE_THEME

    def is_wall(r: int, c: int) -> bool:
        return 0 <= r < len(grid) and 0 <= c < len(grid[r]) and grid[r][c] == "#"

    if is_wall(row_idx - 1, col_idx):
        return TILES_DIR / f"{theme}Center.png"

    left = is_wall(row_idx, col_idx - 1)
    right = is_wall(row_idx, col_idx + 1)
    if left and right:
        name = f"{theme}Mid.png"
    elif left:
        name = f"{theme}Right.png"
    elif right:
        name = f"{theme}Left.png"
    else:
        name = f"{theme}.png"
    return TILES_DIR / name


def build_level(name: str, grid: list[str]) -> LevelData:
    """Parse an ASCII grid into Arcade SpriteLists."""
    walls = arcade.SpriteList(use_spatial_hash=True)
    coins = arcade.SpriteList(use_spatial_hash=True)
    spikes = arcade.SpriteList(use_spatial_hash=True)
    bounces = arcade.SpriteList(use_spatial_hash=True)
    goals = arcade.SpriteList(use_spatial_hash=True)
    enemies = arcade.SpriteList()

    player = arcade.Sprite(
        PLAYER_DIR / "robot_idle.png",
        scale=config.TILE_SCALE * 1.15,
    )
    spawn_x, spawn_y = config.TILE_SIZE * 2, config.TILE_SIZE * 4

    rows = len(grid)
    for row_idx, row in enumerate(grid):
        # Flip Y so row 0 is at the top of the screen
        y = (rows - 1 - row_idx) * config.TILE_SIZE + config.TILE_SIZE / 2
        for col_idx, cell in enumerate(row):
            x = col_idx * config.TILE_SIZE + config.TILE_SIZE / 2

            if cell == "#":
                wall = arcade.Sprite(
                    _wall_tile_path(grid, row_idx, col_idx),
                    scale=config.TILE_SCALE,
                )
                wall.center_x = x
                wall.center_y = y
                walls.append(wall)

            elif cell == "P":
                spawn_x, spawn_y = x, y

            elif cell == "C":
                coin = arcade.Sprite(
                    ITEMS_DIR / "coinGold.png",
                    scale=config.TILE_SCALE,
                )
                coin.center_x = x
                coin.center_y = y
                coins.append(coin)

            elif cell == "^":
                spike = arcade.Sprite(
                    TILES_DIR / "spikes.png",
                    scale=config.TILE_SCALE,
                )
                spike.center_x = x
                spike.center_y = y
                spikes.append(spike)

            elif cell == "B":
                pad = arcade.Sprite(
                    TILES_DIR / "switchGreen.png",
                    scale=config.TILE_SCALE,
                )
                pad.center_x = x
                pad.center_y = y
                bounces.append(pad)

            elif cell == "G":
                goal = arcade.Sprite(
                    ITEMS_DIR / "flagGreen1.png",
                    scale=config.TILE_SCALE,
                )
                goal.center_x = x
                goal.center_y = y
                goals.append(goal)
            elif cell == "E":
                enemy = arcade.Sprite(
                    ENEMIES_DIR / "fly.png",
                    scale=config.TILE_SCALE,
                )
                enemy.center_x = x
                enemy.center_y = y
                enemies.append(enemy)

    player.center_x = spawn_x
    player.center_y = spawn_y

    return LevelData(
        name=name,
        player=player,
        walls=walls,
        coins=coins,
        spikes=spikes,
        bounces=bounces,
        goals=goals,
        enemies=enemies,
    )
