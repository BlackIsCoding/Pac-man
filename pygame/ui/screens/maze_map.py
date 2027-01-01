import sys
import time
import math
from pathlib import Path

import pygame
from collections import deque

from config import LIVES3,LIVES2, LIVES1, WIDTH, HEIGHT, X_BUTTON, WALL_PICTURE, CLOSED_CELL, EAST, SOUTH, YELLOW
from ui.button import Button
from ui.images import Load_image
from ui.screens.screen import Screen
from mazegenerator import MazeGenerator
from ui.bitmap_font import render as render_text

PYGAME_DIR = Path(__file__).resolve().parents[2]
SRC_DIR = PYGAME_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from general import General
from charachter import Pacman
from state import System




NORTH = 1
WEST = 8


class Gum:
    """A normal pacgum located in one logical maze cell."""

    def __init__(self, row: int, col: int, maze: "MazePrinter") -> None:
        self.row = row
        self.col = col
        self.x, self.y = maze.pixel_position(row, col)
        self.radius = 4
        self.color = (255, 210, 170)
        self.eaten = False

    def eat(self) -> None:
        self.eaten = True

    def draw(self, surface: pygame.Surface, offset_x: int = 0, offset_y: int = 0) -> None:
        if self.eaten:
            return

        center_x = offset_x + self.x
        center_y = offset_y + self.y
        radius_squared = self.radius * self.radius
        for y in range(center_y - self.radius, center_y + self.radius + 1):
            for x in range(center_x - self.radius, center_x + self.radius + 1):
                dx = x - center_x
                dy = y - center_y
                if dx * dx + dy * dy <= radius_squared:
                    surface.set_at((x, y), self.color)

class SuperGum(Gum):
    """A larger gum that activates frightened ghost mode."""

    def __init__(self, row: int, col: int, maze: "MazePrinter") -> None:
        super().__init__(row, col, maze)
        self.radius = 9
        self.color = (255, 255, 255)


class MazePrinter:
    """Generate the Pygame maze and provide gameplay-ready maze methods."""

    def __init__(self, width: int, height: int, seed: int, gum_count: int = 100) -> None:
        generator = MazeGenerator(
            size=(width, height),
            perfect=False,
            seed=seed,
        )
        self.grid: list[list[int]] = generator.maze
        self.rows = len(self.grid)
        self.cols = len(self.grid[0])

        self.wall_image = Load_image(WALL_PICTURE)
        self.wall_width, self.wall_height = self.wall_image.get_dimensions()

        self.gum_count = gum_count
        self.gums: list[Gum] = []
        self.super_gums: list[SuperGum] = []
        self.create_gums()

        self.maze_width = (2 * self.cols + 1) * self.wall_width
        self.maze_height = (2 * self.rows + 1) * self.wall_height

    def pixel_position(self, row: int, col: int) -> tuple[int, int]:
        """Convert a logical maze cell to the center of its expanded wall grid."""
        x = (2 * col + 1) * self.wall_width + self.wall_width // 2
        y = (2 * row + 1) * self.wall_height + self.wall_height // 2
        return x, y

    def get_center(self) -> tuple[int, int]:
        return self.rows // 2, self.cols // 2

    def is_open(self, row: int, col: int) -> bool:
        """Return True when a logical cell is not completely enclosed."""
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            return False
        return self.grid[row][col] != CLOSED_CELL

    def get_walkable_cells(self) -> list[tuple[int, int]]:
        """Return every open logical maze cell."""
        return [
            (row, col)
            for row in range(self.rows)
            for col in range(self.cols)
            if self.is_open(row, col)
        ]

    def create_gums(self) -> None:
        """Create four corner super gums and the level's normal gums."""
        spawn = self.get_center()
        super_positions = (
            (0, 0),
            (0, self.cols - 1),
            (self.rows - 1, 0),
            (self.rows - 1, self.cols - 1),
        )

        used_positions = set()
        for row, col in super_positions:
            position = (row, col)
            if self.is_open(row, col) and position != spawn:
                self.super_gums.append(SuperGum(row, col, self))
                used_positions.add(position)

        for row in range(self.rows):
            for col in range(self.cols):
                position = (row, col)

                if len(self.gums) >= self.gum_count:
                    return
                if position in used_positions:
                    continue
                if self.grid[row][col] == CLOSED_CELL:
                    continue
                if position == spawn:
                    continue

                self.gums.append(Gum(row, col, self))

    def get_walls(self) -> list[tuple[int, int]]:
        """Return the grid coordinates of every wall."""
        walls = []
        tiles = [[True] * (2 * self.cols + 1)
                 for _ in range(2 * self.rows + 1)]

        for y in range(self.rows):
            for x in range(self.cols):
                bits = self.grid[y][x]

                if bits == CLOSED_CELL:
                    continue

                tiles[2 * y + 1][2 * x + 1] = False

                if not bits & EAST and x + 1 < self.cols:
                    tiles[2 * y + 1][2 * x + 2] = False

                if not bits & SOUTH and y + 1 < self.rows:
                    tiles[2 * y + 2][2 * x + 1] = False

        for y, row in enumerate(tiles):
            for x, is_wall in enumerate(row):
                if is_wall:
                    walls.append((x, y))

        return walls

    def has_wall(self, row: int, col: int, direction: int) -> bool:
        """Check whether one side of a logical cell is blocked."""
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            return True
        return bool(self.grid[row][col] & direction)

    def can_move(self, row: int, col: int, direction: int) -> bool:
        """Check that movement is open in both adjacent logical cells."""
        if self.has_wall(row, col, direction):
            return False

        if direction == NORTH:
            next_row, next_col, opposite = row - 1, col, SOUTH
        elif direction == EAST:
            next_row, next_col, opposite = row, col + 1, WEST
        elif direction == SOUTH:
            next_row, next_col, opposite = row + 1, col, NORTH
        elif direction == WEST:
            next_row, next_col, opposite = row, col - 1, EAST
        else:
            return False

        if not (0 <= next_row < self.rows and 0 <= next_col < self.cols):
            return False

        return not self.has_wall(next_row, next_col, opposite)

    def bfs(self, start: tuple[int, int], target: tuple[int, int]) -> str | None:
        """Find the shortest valid path and return n/e/s/w directions."""
        queue = deque([start])
        visited = {start: None}
        directions = (
            (NORTH, "n"),
            (EAST, "e"),
            (SOUTH, "s"),
            (WEST, "w"),
        )

        while queue:
            current = queue.popleft()
            if current == target:
                break

            row, col = current
            for direction, letter in directions:
                if not self.can_move(row, col, direction):
                    continue

                if direction == NORTH:
                    neighbor = (row - 1, col)
                elif direction == EAST:
                    neighbor = (row, col + 1)
                elif direction == SOUTH:
                    neighbor = (row + 1, col)
                else:
                    neighbor = (row, col - 1)

                if neighbor not in visited:
                    visited[neighbor] = (current, letter)
                    queue.append(neighbor)

        if target not in visited:
            return None

        path = []
        current = target
        while current != start:
            previous, direction = visited[current]
            path.append(direction)
            current = previous

        return "".join(reversed(path))

    def get_farthest_walkable_cell(self, start: tuple[int, int]) -> tuple[int, int]:
        """Return the reachable open cell furthest by maze path distance."""
        if not self.is_open(*start):
            return self.get_center()

        queue = deque([start])
        distances = {start: 0}
        directions = (NORTH, EAST, SOUTH, WEST)

        while queue:
            row, col = queue.popleft()

            for direction in directions:
                if not self.can_move(row, col, direction):
                    continue

                if direction == NORTH:
                    neighbor = (row - 1, col)
                elif direction == EAST:
                    neighbor = (row, col + 1)
                elif direction == SOUTH:
                    neighbor = (row + 1, col)
                else:
                    neighbor = (row, col - 1)

                if neighbor not in distances:
                    distances[neighbor] = distances[(row, col)] + 1
                    queue.append(neighbor)

        return max(distances, key=lambda position: distances[position])

    def draw_walls(self, surface: pygame.Surface, offset_x: int, offset_y: int) -> None:
        for x, y in self.get_walls():
            surface.blit(
                self.wall_image.image,
                (
                    offset_x + x * self.wall_width,
                    offset_y + y * self.wall_height,
                ),
            )

    def draw_gums(self, surface: pygame.Surface, offset_x: int = 0, offset_y: int = 0) -> None:
        for gum in self.gums:
            gum.draw(surface, offset_x, offset_y)
        for gum in self.super_gums:
            gum.draw(surface, offset_x, offset_y)

    def draw(self, surface: pygame.Surface, offset_x: int = 0, offset_y: int = 0) -> None:
        self.draw_walls(surface, offset_x, offset_y)
        self.draw_gums(surface, offset_x, offset_y)


class Game(Screen):
    """The game screen."""
    level = [LIVES3,LIVES2, LIVES1]

    def __init__(
        self,
        level_number: int = 1,
        seed: int = 42,
        gum_count: int = 100,
        score: int = 0,
        lives: int = 3,
        level_max_time: int = 90,
    ) -> None:
        """Load the maze and create Pac-Man, ghosts and game state."""
        self.score = 0
        self.lives = Game.level[0]
        self.level = level_number
        self.time_left = 0
        self.background = Load_image(self.lives)
        self.back_button = Button(X_BUTTON, (90, 50))

        self.maze = MazePrinter(21, 17, seed=seed, gum_count=gum_count)
        self.maze_x = (WIDTH - self.maze.maze_width - 355) // 2
        self.maze_y = (HEIGHT - self.maze.maze_height - 20) // 2

        self.state = System(
            score=score,
            lives=lives,
            level_max_time=level_max_time,
        )
        self.general = General(self.maze, self.state)
        self.pacman = Pacman(self.maze)
        self.ghosts = self.general.initialize_ghosts()
        self.general.initialize_ghosts_targets(self.ghosts)
        self.collision = (False, None)
        self.game_finished = False
        self.won = False

    def pause_game(self) -> None:
        """Freeze active frightened-ghost timers."""
        if self.general.eatable_ghosts:
            self.ghosts["red"].pause_scared_timer()

    def resume_game(self) -> None:
        """Resume frightened-ghost timers, excluding pause duration."""
        if self.general.eatable_ghosts:
            self.ghosts["red"].resume_scared_timer()

    def handle_event(self, event: pygame.event.Event) -> str | None:
        """ESC or the X button pauses the game."""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                self.state.activate_cheat_mode()
                return None
            if event.key == pygame.K_k:
                self.state.deactivate_cheat_mode()
                return None
            if event.key == pygame.K_l:
                self.state.activate_cheat_mode()
                self.game_finished = True
                self.won = True
                return None

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "paused"
        if self.back_button.is_clicked(event):
            return "paused"

        self.pacman.handle_event(event)
        return None

    def update(self, elapsed_ms: int) -> None:
        self.state.update_time(elapsed_ms)

        if self.state.is_time_up():
            self.game_finished = True
            self.won = False
            return

        if self.collision[0] and not self.state.is_cheat_mode_active():
            if self.pacman.is_invincible():
                self.collision = (False, None)
            elif self.general.eatable_ghosts:
                ghost_name = self.collision[1]
                if ghost_name is not None:
                    self.ghosts[ghost_name].respawn_ghosts()
                    self.state.update_score("ghost")
            else:
                self.state.lose_life()
                self.pacman.respawn()

            self.collision = (False, None)

        if self.state.is_game_over():
            self.game_finished = True
            self.won = False
            self.background = Load_image(Game.level[2])
            return

        self.pacman.move()
        self.pacman.animate()

        self.general.gums_collision(
            (self.pacman.row, self.pacman.col), "normal"
        )
        super_gums, ate_super_gum = self.general.gums_collision(
            (self.pacman.row, self.pacman.col), "super"
        )

        if not self.has_remaining_gums():
            self.game_finished = True
            self.won = True
            return

        if ate_super_gum:
            self.general.eatable_ghosts = True
            self.ghosts["red"].scared_start = time.perf_counter()

        if self.general.eatable_ghosts:
            if self.ghosts["red"].scared_duration_finished():
                self.general.eatable_ghosts = False

        for ghost in self.ghosts.values():
            ghost.update_invincibility()

        if self.state.is_cheat_mode_active():
            self.collision = (False, None)
        else:
            self.collision = self.general.ghost_collision(
                (self.pacman.row, self.pacman.col), self.ghosts, self.state
            )

        current_time = int(time.perf_counter() * 1000)
        red_ghost = self.ghosts["red"]

        if current_time - red_ghost.ghost_last_intelligence >= red_ghost.ghost_intelligence_delay:
            if self.general.eatable_ghosts:
                self.general.scared_ghosts_path(
                    self.ghosts,
                    (self.pacman.row, self.pacman.col),
                )
            else:
                self.general.update_ghosts_targets(
                    self.ghosts,
                    (self.pacman.row, self.pacman.col),
                    self.pacman.direction,
                )
            red_ghost.ghost_last_intelligence = current_time

        if current_time - red_ghost.ghost_last_move >= red_ghost.ghost_move_delay:
            self.general.move_ghosts(self.ghosts)
            red_ghost.ghost_last_move = current_time

    def draw(self, surface: pygame.Surface) -> None:
        """Draw the background, maze, gums and pause button."""
        lives_index = max(0, min(3 - self.state.lives, 2))
        self.background = Load_image(Game.level[lives_index])

        surface.blit(self.background.image, (0, 0))
        self.maze.draw(surface, self.maze_x, self.maze_y)

        seconds_left = math.ceil(self.state.time)
        timer_text = render_text(f"{seconds_left:02d}", YELLOW, 8)
        timer_x = 1630 - timer_text.get_width() // 2
        timer_y = 455 - timer_text.get_height() // 2
        surface.blit(timer_text, (timer_x, timer_y))

        score_text = render_text(str(self.state.score), YELLOW, 8)
        score_x = 1630 - score_text.get_width() // 2
        score_y = 230 - score_text.get_height() // 2
        surface.blit(score_text, (score_x, score_y))

        level_text = render_text(str(self.level), YELLOW, 9)
        level_x = 924 - level_text.get_width() // 2
        level_y = 80 - level_text.get_height() // 2
        surface.blit(level_text, (level_x, level_y))

        if self.state.is_cheat_mode_active():
            cheat_text = render_text("CHEAT MODE", YELLOW, 6)
            cheat_x = WIDTH - 120 - cheat_text.get_width()
            cheat_y = HEIGHT - 220 - cheat_text.get_height()
            surface.blit(cheat_text, (cheat_x, cheat_y))

        for ghost in self.ghosts.values():
            row, col = ghost.grid_position
            x, y = self.maze.pixel_position(row, col)
            image = ghost.scared_png if self.general.eatable_ghosts else ghost.png
            if ghost.just_respawned:
                image = ghost.respawn_png
            image_x = self.maze_x + x - image.get_width() // 2
            image_y = self.maze_y + y - image.get_height() // 2
            surface.blit(image, (image_x, image_y))

        center_x, center_y = self.maze.pixel_position(
            self.pacman.row, self.pacman.col
        )
        pacman_x = self.maze_x + center_x - self.pacman.image.get_width() // 2
        pacman_y = self.maze_y + center_y - self.pacman.image.get_height() // 2
        surface.blit(self.pacman.image, (pacman_x, pacman_y))

        self.back_button.draw(surface)

    def has_remaining_gums(self) -> bool:
        """Return whether regular pacgums remain in this level."""
        return bool(self.maze.gums)