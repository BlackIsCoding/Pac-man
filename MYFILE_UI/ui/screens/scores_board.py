"""Remembers the best scores in a JSON file."""
import json
import sys
from pathlib import Path
from ui.screens.screen import Screen

import pygame


from config import BACK_BUTTON, WHITE, WIDTH, YELLOW, HIGHSCORES_FILE
from ui.button import Button
from ui.images import load_image
from ui.screens.screen import Screen

MAX_ROWS = 10           # how many scores the screen shows
FIRST_ROW_Y = 150       # y of the first score
ROW_HEIGHT = 50         # space between two scores
LEFT = WIDTH // 2 - 350     # left edge of the list
RIGHT = WIDTH // 2 + 350    # right edge of the list


class HighscoreStore():
    """A list of (name, score) pairs, saved to a JSON file."""

    def __init__(self, path: Path) -> None:
        """Load the scores from `path` (an empty list if there are none)."""
        self.path = path
        self.scores = {}
        self.load()

    def load(self) -> None:
        """Read the file. A missing or broken file means no scores yet."""
        try:
            data = json.loads(self.path.read_text())
            for item in data[0]:
                self.scores[item] = data[0][item]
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

        print("top =>", self.scores )

        try:
            self.path.write_text(json.dumps([self.scores], indent=2))
        except OSError as error:
            print(f"Error: cannot save scores: {error}", file=sys.stderr)
            return False
        return True

    def top(self) -> list[tuple[str, int]]:
        """Return the `count` best scores, best first."""
        print("top =>", self.scores)
        return self.scores


class Scores_Board(Screen):

    def __init__(self, store: HighscoreStore) -> None:
        """Create the fonts and the back button."""
        super().__init__()
        self.store = HighscoreStore(HIGHSCORES_FILE)
        self.title_font = pygame.font.Font(None, 90)
        self.font = pygame.font.Font(None, 48)
        self.back_button = Button(BACK_BUTTON, (WIDTH // 2, 900))
        
            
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
        title = self.title_font.render("HIGHSCORES", True, YELLOW)
        surface.blit(title, title.get_rect(midtop=(WIDTH // 2, 40)))

        scores = self.store.top()    # read again: scores can change
        print(scores)
        # if not scores:
        #     text = self.font.render("No scores yet", True, WHITE)
        #     surface.blit(text, text.get_rect(center=(WIDTH // 2, 350)))
        
        # for rank, (name, score) in enumerate(scores[0]):
        #     color = YELLOW if rank == 1 else WHITE
        #     y = FIRST_ROW_Y + (rank - 1) * ROW_HEIGHT
        #     surface.blit(self.font.render(f"{rank}.", True, color), (LEFT, y))
        #     surface.blit(self.font.render(name, True, color), (LEFT + 70, y))
        #     score_text = self.font.render(str(score), True, color)
        #     surface.blit(score_text, score_text.get_rect(topright=(RIGHT, y)))

        self.back_button.draw(surface)