import pygame
import time
import assets



class Ghost():
    def __init__(self, position, image, speed, color, maze):
        self.png = image
        self.speed = speed
        self.color = color
        
        self.grid_position = position
        self.maze = maze
        self.respawn = position

        self.scared_png = pygame.image.load(assets.GHOST_EATBLE)
        self.scared_png = assets.scale_nearest(self.scared_png, (24, 24))
        self.scared_start = time.perf_counter()
        self.scared_paused_at = None

        self.respawn_png = pygame.image.load(assets.GHOST_RESPAWN)
        self.respawn_png = assets.scale_nearest(self.respawn_png, (27, 27))
        
        self.ghost_last_move = 0
        self.ghost_move_delay = 600
        self.ghost_last_intelligence = 0
        self.ghost_intelligence_delay = 500
        self.ghost_scared_time = 10

        self.just_respawned = False
        self.respawn_invincibility = 5
        self.respawn_delay = 5
        self.invincible_start = 0
        self.respawn_start = 0


    

    def get_pixel_coordinates(self, x, y):
        return self.maze.pixel_position(y, x)

    def display_ghost(self, screen, scared):
        x, y = self.get_pixel_coordinates(self.grid_position[1], self.grid_position[0])
        if not scared:
            image = self.png
        else:
            image = self.scared_png
        if self.just_respawned:
            image = self.respawn_png

        image_x = x - image.get_width() // 2
        image_y = y - image.get_height() // 2
        screen.blit(image, (image_x, image_y))

    def intelligence(self, pacman_position):
        start = self.grid_position
        target = pacman_position
        bfs = self.maze.bfs(start, target)
        self.path = bfs

    def move(self):
        if not self.path:
            return
        y, x = self.grid_position
        if self.path[0] == "s":
            y += 1
        elif self.path[0] == 'n':
            y -= 1
        elif self.path[0] == 'w':
            x -= 1
        elif self.path[0] == 'e':
            x += 1
        self.path = self.path[1:]
        self.grid_position = (y, x)

    def scared_duration_finished(self):
        if (time.perf_counter() - self.scared_start) < self.ghost_scared_time:
            return False
        else:
            return True

    def respawn_ghosts(self):
        """Mark this ghost as eaten; return it to its corner after five seconds."""
        if not self.just_respawned:
            self.just_respawned = True
            self.respawn_start = time.perf_counter()

    def update_invincibility(self):
        """Finish the eaten respawn delay and restore the ghost to its corner."""
        if self.just_respawned:
            elapsed = time.perf_counter() - self.respawn_start

            if elapsed >= self.respawn_delay:
                self.grid_position = self.respawn
                self.path = []
                self.just_respawned = False

    def pause_scared_timer(self):
        """Freeze the frightened timer while gameplay is paused."""
        if self.scared_paused_at is None:
            self.scared_paused_at = time.perf_counter()

    def resume_scared_timer(self):
        """Exclude paused time from the frightened timer."""
        if self.scared_paused_at is not None:
            now = time.perf_counter()
            self.scared_start += now - self.scared_paused_at
            self.scared_paused_at = None