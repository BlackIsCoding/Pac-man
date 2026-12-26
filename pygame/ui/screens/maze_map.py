import pygame

from config import LIVES3,LIVES2, LIVES1, WIDTH, HEIGHT, X_BUTTON, WALL_PICTURE, CLOSED_CELL, EAST, SOUTH
from ui.button import Button
from ui.images import Load_image
from ui.screens.screen import Screen
from mazegenerator import MazeGenerator




class MazePrinter:
    """Generate a maze and provide its wall positions."""

    def __init__(self, width: int, height: int, seed: int) -> None:
        generator = MazeGenerator(
            size=(width, height),
            perfect=False,
            seed=seed
        )
        self.grid: list[list[int]] = generator.maze

    def get_walls(self) -> list[tuple[int, int]]:
        """Return the grid coordinates of every wall."""
        rows = len(self.grid)
        cols = len(self.grid[0])

        walls = []

        tiles = [
            [True] * (2 * cols + 1)
            for _ in range(2 * rows + 1)
        ]

        for y in range(rows):
            for x in range(cols):
                bits = self.grid[y][x]

                if bits == CLOSED_CELL:
                    continue

                tiles[2 * y + 1][2 * x + 1] = False

                if not bits & EAST and x + 1 < cols:
                    tiles[2 * y + 1][2 * x + 2] = False

                if not bits & SOUTH and y + 1 < rows:
                    tiles[2 * y + 2][2 * x + 1] = False

        for y, row in enumerate(tiles):
            for x, is_wall in enumerate(row):
                if is_wall:
                    walls.append((x, y))

        return walls
        
        
class Game(Screen):
    """The game screen."""
    level = [LIVES3,LIVES2, LIVES1]
    def __init__(self) -> None:
        """Load the lives picture and create the X button."""
        self.score = 0
        self.lives = Game.level[0]
        self.level = 1
        self.time_left = 0
        self.background = Load_image(self.lives)
        self.back_button = Button(X_BUTTON, (90, 50))

        self.maze = MazePrinter(21, 17, seed=45)
        self.walls = self.maze.get_walls()
        self.wall_image = Load_image(WALL_PICTURE)
        self.wall_width, self.wall_height = (
            self.wall_image.get_dimensions()
        )
        rows = len(self.maze.grid)
        cols = len(self.maze.grid[0])

        self.maze_width = (2 * cols + 1) * self.wall_width
        self.maze_height = (2 * rows + 1) * self.wall_height

        self.maze_x = (WIDTH - self.maze_width - 355) // 2
        self.maze_y = (HEIGHT - self.maze_height - 20) // 2

    def handle_event(self, event: pygame.event.Event) -> str | None:
        """ESC or the X button goes back to the menu."""
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "paused"
        if self.back_button.is_clicked(event):
            return "paused"
        return None


    def draw(self, surface: pygame.Surface) -> None:
        """Draw the background, the lives picture and the X button."""
        surface.blit(self.background.image, (0, 0))
        for x, y in self.walls:
            wall_x = self.maze_x + x * self.wall_width
            wall_y = self.maze_y + y * self.wall_height

            surface.blit(
                self.wall_image.image,
                (wall_x, wall_y)
            )
        self.back_button.draw(surface)