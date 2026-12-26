"""Image loading helpers."""

from pathlib import Path

import pygame


class AssetError(Exception):
    """Raised when an image file is missing or cannot be read."""

class Load_image:
    """Load an image and remember its declared dimensions."""

    def __init__(self, path: Path) -> None:
        """Store the path and the image's declared dimensions."""
        self.path: Path = path
        self.image: pygame.Surface = self.load()

    def load(self) -> pygame.Surface:
        """Load the image from disk and return it."""
        try:
            return pygame.image.load(self.path)
        except (FileNotFoundError, pygame.error) as error:
            raise AssetError(f"cannot load {self.path.name}: {error}") from error


    def get_dimensions(self) -> tuple[int, int]:
        """Return the declared (width, height)."""
        return self.image.get_width(), self.image.get_height()
