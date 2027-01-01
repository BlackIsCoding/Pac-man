import sys
from pathlib import Path

PYGAME_DIR = Path(__file__).resolve().parent
SRC_DIR = PYGAME_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from app import App
from parser import Parser


def main() -> None:
    """Run the app with one JSON configuration file."""
    if len(sys.argv) != 2:
        print("Error: expected exactly one JSON config file")
        raise SystemExit(1)

    config_path = Path(sys.argv[1])
    if config_path.suffix.lower() != ".json":
        print("Error: config file must be a JSON file")
        raise SystemExit(1)

    try:
        config = Parser(str(config_path)).parse_config()
    except (OSError, ValueError) as error:
        print(f"Error: {error}")
        raise SystemExit(1)

    App(level_max_time=config["level_max_time"]).run()


if __name__ == "__main__":
    main()