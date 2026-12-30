"""Remembers the best scores in a JSON file."""
import json
from pathlib import Path
from ui.screens.screen import Screen

import pygame


from config import BACK_BUTTON, WHITE, WIDTH, YELLOW, SCORES_TEMPLATE
from ui.button import Button
from ui.images import Load_image
from ui.screens.screen import Screen
from config import (
    MAX_ROWS,  
    FIRST_ROW_Y,
    ROW_HEIGHT,
    LEFT,
    RIGHT,
    GOLD,
    SILVER,
    BRONZE,
    )

class HighscoreStore():
    """A list of (name, score) pairs, saved to a JSON file."""

    def __init__(self, path: Path) -> None:
        """Load the scores from `path` (an empty list if there are none)."""
        self.path = Path(path)
        self.scores = {}
        self.load()

    def load(self) -> None:
        """Read the file. A missing or broken file means no scores yet."""
        try:
            data = json.loads(self.path.read_text())
            
            self.scores = data[0]
        except (OSError, ValueError, TypeError, KeyError) as e:
            self.scores = {}
    def add(self, name: str, score: int) -> bool:
        """Add a score and save. Return False if the file cannot be written.

        The score stays in memory either way.
        """
        if name in self.scores:
            if score > self.scores[name]:
                self.scores[name] = score
        else:
            self.scores[name] = score

        self.scores = dict(sorted(
            self.scores.items(),
            key=lambda item: item[1],
            reverse=True
        )[:10])

        try:
            self.path.write_text(json.dumps([self.scores], indent=2))
        except Exception as error:
            print(f"Error: cannot save scores: {error}")
            return False # ????
        return True # ????

    def top(self) -> list[tuple[str, int]]: # use for what ??
        """Return the best scores, highest first."""
        try:
            data = json.loads(self.path.read_text())
            self.scores = data[0] if data else {}
        except Exception:
            self.scores = {}

        return dict(sorted(
            self.scores.items(),
            key=lambda item: item[1],
            reverse=True
        )[:10])


class Scores_Board(Screen):

    def __init__(self, store: HighscoreStore) -> None:
        """Create the fonts and the back button."""
        super().__init__()
        self.store = store
        self.font = pygame.font.Font(None, 48)
        self.back_button = Button(BACK_BUTTON, (WIDTH // 2, 900))
        
        self.logo = Load_image(SCORES_TEMPLATE)

        self.logo_width, self.logo_height = self.logo.get_dimensions()

        self.logo_x = WIDTH // 2 - self.logo_width // 2
        self.logo_y = 50
        

    def handle_event(self, event: pygame.event.Event) -> str | None:
        """Go back to the menu on a Back click or ESC."""
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "menu"
        if self.back_button.is_clicked(event):
            return "menu"
        return None
    
    def draw(self, surface: pygame.Surface) -> None:
        """Draw the background, the title, the scores and the back button."""
        super().draw(surface)

        self.scores = self.store.top()

        surface.blit(self.logo.image, (self.logo_x, self.logo_y))

        if not self.scores:
            text = self.font.render("No scores yet", True, YELLOW)
            text_x = WIDTH // 2 - text.get_width() // 2
            text_y = 350

            surface.blit(text, (text_x, text_y))
        medals = [GOLD, SILVER, BRONZE]
        for rank, name in enumerate(self.scores):
            color = medals[rank] if rank < 3 else WHITE
            y = FIRST_ROW_Y + (rank - 1) * ROW_HEIGHT
            
            rank_text = self.font.render(f"__{rank + 1}__", True, color)
            surface.blit(rank_text, (510, y))    
            
            name_text = self.font.render(name, True, color)
            surface.blit(name_text, (LEFT + 270, y))
            
            score_text = self.font.render(
                str(self.scores[name]), True, color)
            

            score_x = RIGHT + 100 - score_text.get_width()
            surface.blit(score_text, (score_x, y))
        
        self.back_button.draw(surface)