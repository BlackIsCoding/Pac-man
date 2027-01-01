import pygame
import time
import assets


NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


class Pacman():
    def __init__(self, maze):
        self.maze = maze
        self.row, self.col = maze.get_center()
        self.direction = None
        self.move_delay = 200
        self.last_move_time = 0
        self.animation_delay = 150
        self.is_open = True
        self.image_direction = "right"
        self.last_animation_time = time.perf_counter()
        self.respawn_invincibility = 1.5
        self.respawn_start = 0
        self.just_respawned = False
        self.load_images()
        self.update_position()

    def load_images(self):
        self.assets = {
            "closed": pygame.image.load(assets.PAC_MAN_CLOSE),
            "right": pygame.image.load(assets.PAC_MAN_OPEN_RIGHT),
            "left": pygame.image.load(assets.PAC_MAN_OPEN_LEFT),
            "up": pygame.image.load(assets.PAC_MAN_OPEN_UP),
            "down": pygame.image.load(assets.PAC_MAN_OPEN_DOWN)
        }

        for direction in self.assets:
            self.assets[direction] = assets.scale_nearest(
                self.assets[direction],
                (24, 24),
            )
        self.image = self.assets['closed']

    def update_position(self):
        center_x, center_y = self.maze.pixel_position(self.row, self.col)
        self.x = center_x - self.image.get_width() // 2
        self.y = center_y - self.image.get_height() // 2

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def move(self):
        current_time = int(time.perf_counter() * 1000)
        if self.direction is None:
            return
        if current_time - self.last_move_time < self.move_delay:
            return
        if self.maze.can_move(self.row, self.col, self.direction):
            if self.direction == EAST:
                self.col += 1
            elif self.direction == WEST:
                self.col -= 1
            elif self.direction == NORTH:
                self.row -= 1
            elif self.direction == SOUTH:
                self.row += 1
        self.last_move_time = current_time
        self.update_position()

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                self.direction = EAST
                self.image_direction = "right"
                self.image = self.assets["right"]

            elif event.key == pygame.K_LEFT:
                self.direction = WEST
                self.image_direction = "left"
                self.image = self.assets["left"]

            elif event.key == pygame.K_UP:
                self.direction = NORTH
                self.image_direction = "up"
                self.image = self.assets["up"]

            elif event.key == pygame.K_DOWN:
                self.direction = SOUTH
                self.image_direction = "down"
                self.image = self.assets["down"]

    def respawn(self):
        self.row, self.col = self.maze.get_center()
        self.direction = None
        self.update_position()
        self.respawn_start = time.perf_counter()
        self.just_respawned = True

    def is_invincible(self):
        if self.just_respawned:
            elapsed = time.perf_counter() - self.respawn_start
            if elapsed >= self.respawn_invincibility:
                self.just_respawned = False
        return self.just_respawned

    def animate(self):
        current_time = time.perf_counter()

        if current_time - self.last_animation_time >= self.animation_delay / 1000:
            self.is_open = not self.is_open
            self.last_animation_time = current_time

        if self.is_open:
            self.image = self.assets[self.image_direction]
        else:
            self.image = self.assets["closed"]