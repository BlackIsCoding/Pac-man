"""A clickable image button."""
from pathlib import Path
 
import pygame


from ui.images import Load_image

# class Button:
#     """An image on the screen that can be clicked with the left mouse."""

#     def __init__(self, image_path: Path, midtop: tuple[int, int]) -> None:
#         """Load the image and place it: midtop = (centre x, top y)."""
#         self.image = load_image(image_path, alpha=True)
#         self.rect = self.image.get_rect(midtop=midtop)
    
#     def draw(self, surface: pygame.Surface) -> None: #???
#         """Draw the button on `surface`."""
#         surface.blit(self.image, self.rect)

#     def is_clicked(self, event: pygame.event.Event) -> bool:
#         """Return True if `event` is a left click inside the button."""
#         return (event.type == pygame.MOUSEBUTTONDOWN
#                 and event.button == 1
#                 and self.rect.collidepoint(event.pos))


# i need to save width, height of imag + midtop of it 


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
