import time
import pygame
from config import FPS, HEIGHT, WIDTH, HIGHSCORES_FILE


from ui.screens.instructions import InstructionsScreen
from ui.screens.screen import Screen
from ui.screens.start_menu import StartMenuScreen
from ui.screens.final_score import Final_Score
from ui.screens.scores_board import Scores_Board, HighscoreStore
from ui.screens.maze_map import Game
from ui.screens.paused import Paused
from levels import Levels


class App:
    """Opens the window, keeps the current screen, switches screens."""
    
    def __init__(self, level_max_time: int = 90) -> None:
        """Open the window and create every screen."""
        pygame.init()
        self.window = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("PAC-MAN")
        self.level_max_time = level_max_time

        self.store = HighscoreStore(HIGHSCORES_FILE)
        self.levels = Levels()
        first_level = self.levels.get_level()
        self.newGame = Game(
            first_level.number,
            first_level.seed,
            first_level.gum_count,
            level_max_time=self.level_max_time,
        )
        self.screens: dict[str, Screen] = {
            "menu": StartMenuScreen(),
            "instructions": InstructionsScreen(),
            "highscores": Scores_Board(self.store)
        }
        self.current: Screen = self.screens["menu"]
        self.running = True

        self.last_update = time.monotonic()


    def run(self) -> None:
        """Main loop: events -> update -> draw, until the user quits."""
        frame_seconds = 1.0 / FPS

        while self.running:
            frame_start = time.monotonic()
            elapsed_ms = max(0, int((frame_start - self.last_update) * 1000))
            self.last_update = frame_start

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                else:
                    next_screen = self.current.handle_event(event)
                    if next_screen:
                        self.go_to(next_screen)
            
            
            self.current.update(elapsed_ms)

            if getattr(self.current, "game_finished", False):
                game = self.current

                if game.won and not self.levels.is_final_level():
                    level = self.levels.next_level()
                    self.newGame = Game(
                        level.number,
                        level.seed,
                        level.gum_count,
                        score=game.state.score,
                        lives=game.state.lives,
                        level_max_time=self.level_max_time,
                    )
                    self.screens["paused"] = Paused(self.newGame)
                    self.current = self.newGame
                else:
                    self.show_final_score(game.state.score, game.won)

            self.current.draw(self.window)

            pygame.display.flip()

            remaining = frame_seconds - (time.monotonic() - frame_start)
            if remaining > 0:
                time.sleep(remaining)
    
    def show_final_score(self, score: int, won: bool) -> None:
        """Build the final score screen for this game, then show it."""
        self.screens["final_score"] = Final_Score(score, won, self.store)
        self.current = self.screens["final_score"]

    def go_to(self, name: str) -> None:
        """Switch to the screen called `name` ("quit" ends the program)."""
        if name == "quit":
            self.running = False
        elif 'game' == name:
            self.levels = Levels()
            level = self.levels.get_level()
            self.newGame = Game(
                level.number,
                level.seed,
                level.gum_count,
                level_max_time=self.level_max_time,
            )
            self.screens["paused"] = Paused(self.newGame)
            self.current = self.newGame
        elif 'resume_game' == name:
            self.newGame.resume_game()
            self.current = self.newGame
        elif 'paused' == name:
            self.newGame.pause_game()
            self.screens["paused"] = Paused(self.newGame)
            self.current = self.screens["paused"]
        elif name in self.screens:
            self.current = self.screens[name]
        else:
            print(f"Screen '{name}' is not built yet")

