import random


class Level:
    def __init__(self, number: int, seed: int, gum_count: int) -> None:
        self.number = number
        self.seed = seed
        self.gum_count = gum_count


class Levels:
    """Defines the 10 game levels and their increasing gum totals."""

    TOTAL_LEVELS = 10
    FIXED_SEED = 42

    def __init__(self, random_seed: int | None = None) -> None:
        self.current = 1
        self._random = random.Random(random_seed)
        self._level_seeds = self._create_seeds()

    def _create_seeds(self) -> dict[int, int]:
        seeds = {1: self.FIXED_SEED}

        for level_number in range(2, self.TOTAL_LEVELS + 1):
            seeds[level_number] = self._random.randint(1, 2_147_483_647)

        return seeds

    def get_level(self, level_number: int | None = None) -> Level:
        number = self.current if level_number is None else level_number
        if not 1 <= number <= self.TOTAL_LEVELS:
            raise ValueError("Level must be between 1 and 10")

        gum_count = 100 + (number - 1) * 25
        return Level(number, self._level_seeds[number], gum_count)

    def next_level(self) -> Level:
        if self.current >= self.TOTAL_LEVELS:
            raise RuntimeError("No levels remain")

        self.current += 1
        return self.get_level()

    def is_completed(self, remaining_gums: int) -> bool:
        """A level is complete once every regular pacgum has been eaten."""
        return remaining_gums == 0

    def is_final_level(self) -> bool:
        return self.current == self.TOTAL_LEVELS
