"""Game tuning constants — tweak these freely to change how the game feels!"""

import arcade

# Window
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 540
SCREEN_TITLE = "Wednesday Platformer"

# Grid / Tile size (pixels)
TILE_SIZE = 48
TILE_PIXEL_SIZE = 128  # Source PNG resolution in assets/tiles/
TILE_SCALE = TILE_SIZE / TILE_PIXEL_SIZE

# Tile theme for '#' walls: "grass", "dirt", "stone", "snow", "sand", or "planet"
TILE_THEME = "grass"

# Player physics (tweak for floaty vs. snappy feel!)
GRAVITY = 1.0
PLAYER_SPEED = 5.5
JUMP_SPEED = 17.5
MAX_JUMPS = 1  # Set to 2 for instant double-jump!

# Camera smoothing (0.05 = dreamy lag, 0.25 = snappy)
CAMERA_LERP = 0.14

# Colors
BG_COLOR = arcade.color.MIDNIGHT_BLUE
HUD_TEXT_COLOR = arcade.color.WHITE

COLOR_PLAYER = arcade.color.CORAL_RED
COLOR_WALL = arcade.color.SLATE_GRAY
COLOR_COIN = arcade.color.GOLD
COLOR_SPIKE = arcade.color.CRIMSON
COLOR_GOAL = arcade.color.SPRING_GREEN
COLOR_BOUNCE = arcade.color.ELECTRIC_CYAN
BOUNCE_SPEED = 24.0
