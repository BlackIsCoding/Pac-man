class System():
    def __init__(self, score: int = 0, lives: int = 3, level_max_time: int = 90):
        self.score = score
        self.lives = lives
        self.time = level_max_time
        self.cheat_mode = False
        self.points_per_gum = 10
        self.points_per_super_pacgum = 50
        self.points_per_ghost = 200
        self.highscore_filename = "highscore.json"

    def update_score(self, object):
        if object == "normal":
            self.score += self.points_per_gum
        elif object == "super":
            self.score += self.points_per_super_pacgum
        elif object == "ghost":
            self.score += self.points_per_ghost

    def activate_cheat_mode(self):
        self.cheat_mode = True

    def deactivate_cheat_mode(self):
        self.cheat_mode = False

    def is_cheat_mode_active(self):
        return self.cheat_mode

    def lose_life(self):
        self.lives -= 1

    def update_time(self, elapsed_ms: int) -> None:
        self.time = max(0, self.time - elapsed_ms / 1000)

    def is_game_over(self):
        return self.lives <= 0

    def is_time_up(self):
        return self.time <= 0
