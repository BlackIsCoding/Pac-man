import pygame


from config import WON, LOSE, WIDTH, HEIGHT, SAVE_BUTTON, YELLOW, DEFAULT_NAME, MAX_NAME_LENGTH
from ui.button import Button
from ui.images import Load_image
from ui.screens.screen import Screen
from ui.screens.scores_board import HighscoreStore
from ui.bitmap_font import render as render_text

class Final_Score(Screen):
    """Shown when a game ends. The player types a name and saves."""

    def __init__(self, score: int, won: bool, store: HighscoreStore) -> None:
        """Build the screen for one finished game."""
        super().__init__()
        self.score = score
        self.store = store
        self.player_name = ""
        self.submitted = False
        middle = WIDTH // 2

        picture = WON if won else LOSE

        self.result_background = Load_image(picture)
        self.result_width, self.result_height = (
            self.result_background.get_dimensions()
        )
        self.result_x = middle - self.result_width // 2
        self.result_y = 50

        self.score_text = render_text(str(score), YELLOW, 8)
        self.score_x = middle - self.score_text.get_width() // 2
        self.score_y = 690

        self.typed_center = (middle, int(HEIGHT * 0.69))
        self.save_button = Button(SAVE_BUTTON, (middle, 1050))


    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return "menu"
            if self.submitted:
                return "menu"
            if event.key == pygame.K_RETURN:
                return self.save()
            if event.key == pygame.K_BACKSPACE:
                self.player_name = self.player_name[:-1]
            elif len(self.player_name) < MAX_NAME_LENGTH:
                character = event.unicode
                if character.isascii() and (character.isalnum() or character == " "):
                    self.player_name += character
        elif not self.submitted and self.save_button.is_clicked(event):
            return self.save()
        return None
        
    def save(self) -> str | None:
        if self.submitted:
            return None

        name = self.player_name.strip() or DEFAULT_NAME
        self.store.add(name, self.score)
        self.submitted = True
        return "menu"
    
    def draw(self, surface: pygame.Surface) -> None:
        """Draw the background, the result, the score and the name entry."""
        super().draw(surface)
        surface.blit(self.result_background.image, (self.result_x, self.result_y))
        surface.blit(self.score_text, (self.score_x, self.score_y))
        self.save_button.draw(surface)

        # The "_" after the name acts as a cursor.
        typed = render_text(self.player_name + "_", YELLOW, 11)
        typed_x = self.typed_center[0] - typed.get_width() // 2
        typed_y = self.typed_center[1] - typed.get_height() // 2

        surface.blit(typed, (typed_x, typed_y))
