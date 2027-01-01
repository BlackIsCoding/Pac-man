"""A clickable image button."""
from pathlib import Path

import pygame

from ui.images import Load_image


class Button:
    def __init__(self, image: Path, midtop: tuple[int, int]):
        self.image = Load_image(image)
        self.img = self.image.image
        self.width, self.height = self.image.get_dimensions()

        self.x = midtop[0] - self.width // 2
        self.y = midtop[1]

    def draw(self, screen):
        screen.blit(self.img, (self.x, self.y))

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_x, mouse_y = event.pos

            return (
                self.x <= mouse_x <= self.x + self.width
                and self.y <= mouse_y <= self.y + self.height
            )

        return False
