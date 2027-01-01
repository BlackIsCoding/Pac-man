"""Image loading helpers."""

from pathlib import Path

import pygame


_SCALE_CACHE: dict[tuple[int, int, int, int], pygame.Surface] = {}


def scale_nearest(surface: pygame.Surface, size: tuple[int, int]) -> pygame.Surface:
    """Scale a surface once with nearest-neighbour sampling."""
    width, height = size
    source_width = surface.get_width()
    source_height = surface.get_height()
    key = (id(surface), source_width, source_height, width * 100000 + height)
    cached = _SCALE_CACHE.get(key)
    if cached is not None:
        return cached

    scaled = pygame.Surface((width, height), pygame.SRCALPHA)
    for y in range(height):
        source_y = y * source_height // height
        for x in range(width):
            source_x = x * source_width // width
            scaled.set_at((x, y), surface.get_at((source_x, source_y)))
    _SCALE_CACHE[key] = scaled
    return scaled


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
