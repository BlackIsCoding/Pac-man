
import pygame
from config import MENU_BUTTON, BACKGROUND_IMAGE, RESUME_BUTTON, WIDTH, HEIGHT
from ui.button import Button
from ui.screens.maze_map import Game
from ui.images import Load_image
from ui.screens.screen import Screen


class Paused(Screen):
    """Resume continues the same game. Menu leaves it."""

    def __init__(self, game: Game) -> None:

        self.backend = Load_image(BACKGROUND_IMAGE)
        self.game = game
        self.menu_button = Button(MENU_BUTTON, (WIDTH // 2 - 10, 500))
        self.resume_button = Button(RESUME_BUTTON, (WIDTH // 2 - 10, 600))
        # self.dim = pygame.Surface((WIDTH, HEIGHT))
        # self.dim.set_alpha(150)

    def handle_event(self, event: pygame.event.Event) -> str | None:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "resume_game"
        if self.resume_button.is_clicked(event):
            return "resume_game"
        if self.menu_button.is_clicked(event):
            return "menu"
        return None

    def draw(self, surface: pygame.Surface) -> None:

        surface.blit(self.backend.image, (0, 0))
        self.menu_button.draw(surface)
        self.resume_button.draw(surface)