from pathlib import Path

# Window settings
WIDTH: int = 1900
HEIGHT: int = 1300
FPS: int = 60

ASSETS: Path = Path(__file__).parent / "assets"

# Shared
BACKGROUND_IMAGE: Path = ASSETS / "background-image.png"

# Start menu
MENU_LOGO: Path = ASSETS / "pac_man.png"
START_BUTTON: Path = ASSETS / "start_game_button.png"
HIGHSCORES_BUTTON: Path = ASSETS / "highscores_button.png"
INSTRUCTIONS_BUTTON: Path = ASSETS / "instructions_button.png"
EXIT_BUTTON: Path = ASSETS / "exit_button.png"

# Instructions screen
INSTRUCTIONS_LOGO: Path = ASSETS / "instructions.png"
BACK_BUTTON: Path = ASSETS / "back_button.png"

# Final score screen
DEFAULT_NAME: str = "DOCTOR-007"
SAVE_BUTTON: Path = ASSETS / "save_button_ui.png"
WON: Path = ASSETS / "won_background.png"
LOSE: Path = ASSETS / "lose_background.png"
MAX_NAME_LENGTH: int = 10

WHITE: tuple[int, int, int] = (255, 255, 255)
YELLOW: tuple[int, int, int] = (255, 255, 0)
RED: tuple[int, int, int] = (255, 0, 0)
TITLE_Y: int = 40

HIGHSCORES_FILE: Path = Path(__file__).parent / "scores.json"

# Score board
SCORES_TEMPLATE: Path = ASSETS / "Retro Arcade High Scores.png"
MAX_ROWS = 10           # how many scores the screen shows
FIRST_ROW_Y = 350       # y of the first score
ROW_HEIGHT = 60         # space between two scores
LEFT = WIDTH // 2 - 350     # left edge of the list
RIGHT = WIDTH // 2 + 350    # right edge of the list
GOLD = (255, 215, 0)
SILVER = (255, 192, 192)
BRONZE = (205, 127, 50)



# In-Game HUD
LIVES1: Path = ASSETS / "Retro Arcade Game HUD Template lives1.png"
LIVES2: Path = ASSETS / "Retro Arcade Game HUD Template lives2.png"
LIVES3: Path = ASSETS / "Retro Arcade Game HUD Template lives3.png"
X_BUTTON: Path = ASSETS / "paused.png"

RESUME_BUTTON: Path = ASSETS / "resume_button.png"
MENU_BUTTON: Path = ASSETS / "main_menu_button.png"


WALL_PICTURE = ASSETS / "wall.png"
PACGUM_PICTURE = ASSETS / "pacgum.png"

CLOSED_CELL = 15              # all four walls: one cell of the "42"
EAST = 2
SOUTH = 4