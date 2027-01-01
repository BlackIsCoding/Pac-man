from pathlib import Path

import pygame


_SCALE_CACHE: dict[tuple[int, int, int, int], pygame.Surface] = {}


def scale_nearest(surface: pygame.Surface, size: tuple[int, int]) -> pygame.Surface:
    width, height = size
    key = (id(surface), surface.get_width(), surface.get_height(), width * 100000 + height)
    cached = _SCALE_CACHE.get(key)
    if cached is not None:
        return cached

    scaled = pygame.Surface(size, pygame.SRCALPHA)
    for y in range(height):
        source_y = y * surface.get_height() // height
        for x in range(width):
            source_x = x * surface.get_width() // width
            scaled.set_at((x, y), surface.get_at((source_x, source_y)))
    _SCALE_CACHE[key] = scaled
    return scaled


# Centralized UI and gameplay images
ASSETS = Path(__file__).resolve().parent.parent / "assets"

GHOST_BLUE = ASSETS / "ghost_blue.png"
GHOST_PINK = ASSETS / "ghost_pink.png"
GHOST_RED = ASSETS / "ghost_red.png"
GHOST_YELLOW = ASSETS / "ghost_yellow.png"
GHOST_EATBLE = ASSETS / "ghost_eatble.png"
GHOST_RESPAWN = ASSETS / "ghost_respawn.png"

PAC_MAN_CLOSE = ASSETS / "pac_man_close.png"
PAC_MAN_OPEN_UP = ASSETS / "pac_man_open_up.png"
PAC_MAN_OPEN_DOWN = ASSETS / "pac_man_open_down.png"
PAC_MAN_OPEN_LEFT = ASSETS / "pac_man_open_left.png"
PAC_MAN_OPEN_RIGHT = ASSETS / "pac_man_open_right.png"