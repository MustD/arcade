"""Main game loop for the Wednesday Evening Platformer."""

import arcade

from platformer import config, entities, levels


class PlatformerGame(arcade.Window):
    def __init__(self):
        super().__init__(config.SCREEN_WIDTH, config.SCREEN_HEIGHT, config.SCREEN_TITLE)
        self.background_color = config.BG_COLOR

        self.camera = arcade.Camera2D()
        self.gui_camera = arcade.Camera2D()

        self.level_index = 0
        self.level: entities.LevelData | None = None
        self.player_list = arcade.SpriteList()
        self.physics: arcade.PhysicsEnginePlatformer | None = None

        self.keys_pressed: set[int] = set()
        self.score = 0
        self.deaths = 0
        self.won = False

        # Reusable HUD text objects (fast in Arcade 3.x)
        self.hud_text = arcade.Text(
            "", 16, config.SCREEN_HEIGHT - 32, config.HUD_TEXT_COLOR, 18, bold=True,
        )
        self.help_text = arcade.Text(
            "Move: A/D or Arrows | Jump: Space/W/Up | Restart: R",
            16,
            14,
            arcade.color.LIGHT_GRAY,
            12,
        )
        self.win_text = arcade.Text(
            "YOU WIN! Press ENTER to play again",
            config.SCREEN_WIDTH / 2,
            config.SCREEN_HEIGHT / 2,
            arcade.color.GOLD,
            28,
            bold=True,
            anchor_x="center",
            anchor_y="center",
        )

    def load_level(self, index: int):
        self.level_index = index
        name, grid = levels.LEVELS[index]
        self.level = entities.build_level(name, grid)

        self.player_list.clear()
        self.player_list.append(self.level.player)

        self.physics = arcade.PhysicsEnginePlatformer(
            self.level.player,
            walls=self.level.walls,
            gravity_constant=config.GRAVITY,
        )
        if config.MAX_JUMPS > 1:
            self.physics.enable_multi_jump(config.MAX_JUMPS)

        # Snap camera to player on level start
        self.camera.position = (
            self.level.player.center_x,
            max(self.level.player.center_y, config.SCREEN_HEIGHT / 2),
        )

    def on_draw(self):
        self.clear()

        # 1. World camera (scrolls with player)
        self.camera.use()
        if self.level:
            self.level.walls.draw()
            self.level.bounces.draw()
            self.level.spikes.draw()
            self.level.coins.draw()
            self.level.goals.draw()
            self.player_list.draw()
            self.level.enemies.draw()

        # 2. GUI camera (fixed on screen)
        self.gui_camera.use()
        level_name = self.level.name if self.level else ""
        self.hud_text.text = (
            f"{level_name}   |   Coins: {self.score}   |   Deaths: {self.deaths}"
        )
        self.hud_text.draw()
        self.help_text.draw()

        if self.won:
            self.win_text.draw()

    def on_update(self, delta_time: float):
        if self.won or not self.level or not self.physics:
            return

        player = self.level.player

        # Horizontal movement from held keys
        vx = 0.0
        if arcade.key.LEFT in self.keys_pressed or arcade.key.A in self.keys_pressed:
            vx -= config.PLAYER_SPEED
        if arcade.key.RIGHT in self.keys_pressed or arcade.key.D in self.keys_pressed:
            vx += config.PLAYER_SPEED
        player.change_x = vx

        self.physics.update()

        # Move enemies
        for enemy in self.level.enemies:
            if enemy.change_x == 0:
                enemy.change_x = 1  # initial speed

        self.level.enemies.update()

        for enemy in self.level.enemies:
            if arcade.check_for_collision_with_list(enemy, self.level.walls):
                enemy.change_x *= -1

        # Collect coins
        for coin in arcade.check_for_collision_with_list(player, self.level.coins):
            coin.remove_from_sprite_lists()
            self.score += 1

        # Bounce pads
        if arcade.check_for_collision_with_list(player, self.level.bounces):
            player.change_y = config.BOUNCE_SPEED

        # Spikes or falling off the world -> respawn level
        if (
                arcade.check_for_collision_with_list(player, self.level.spikes)
                or arcade.check_for_collision_with_list(player, self.level.enemies)
                or player.center_y < -config.TILE_SIZE * 2
        ):
            self.deaths += 1
            self.load_level(self.level_index)
            return

        # Reached goal -> next level or win!
        if arcade.check_for_collision_with_list(player, self.level.goals):
            if self.level_index + 1 < len(levels.LEVELS):
                self.load_level(self.level_index + 1)
            else:
                self.won = True
            return

        # Smooth camera follow
        target = (
            player.center_x,
            max(player.center_y, config.SCREEN_HEIGHT / 2),
        )
        self.camera.position = arcade.math.lerp_2d(
            self.camera.position, target, config.CAMERA_LERP,
        )

    def on_key_press(self, key: int, modifiers: int):
        self.keys_pressed.add(key)

        if self.won and key in (arcade.key.ENTER, arcade.key.RETURN, arcade.key.R):
            self.won = False
            self.score = 0
            self.deaths = 0
            self.load_level(0)
            return

        if key in (arcade.key.SPACE, arcade.key.UP, arcade.key.W):
            if self.physics and self.physics.can_jump():
                self.physics.jump(config.JUMP_SPEED)
        elif key == arcade.key.R:
            self.load_level(self.level_index)

    def on_key_release(self, key: int, modifiers: int):
        self.keys_pressed.discard(key)

        # Short hop when releasing jump early
        if (
                key in (arcade.key.SPACE, arcade.key.UP, arcade.key.W)
                and self.level
                and self.level.player.change_y > 0
        ):
            self.level.player.change_y *= 0.5


def main():
    game = PlatformerGame()
    game.load_level(0)
    arcade.run()


if __name__ == "__main__":
    main()
