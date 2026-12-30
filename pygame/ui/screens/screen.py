"""Base class for all game screens."""
import pygame

from config import BACKGROUND_IMAGE
from ui.images import Load_image


class Screen:
    """A screen knows how to react to events and how to draw itself.

    It never opens a window or runs a loop: the App does that.
    """

    def __init__(self) -> None:
        """Load the background shared by all screens."""
        self.background = Load_image(BACKGROUND_IMAGE)
        # pygame.image.save(self.background, 'assets/Retro Arcade Game HUD Template lives1.png')

    def handle_event(self, event: pygame.event.Event) -> str | None:
        """React to one event.

        Return the name of the next screen, or None to stay here.
        """
        return None

    def update(self, elapsed_ms: int) -> None:
        """Advance animations or game logic (most screens do nothing)."""

    def draw(self, surface: pygame.Surface) -> None:
        """Draw the background."""
        surface.blit(self.background.image, (0, 0))