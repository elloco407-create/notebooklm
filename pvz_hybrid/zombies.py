import pygame
from .entities import Zombie
from .config import *

class BasicZombie(Zombie):
    def __init__(self, x, y):
        # Speed is in pixels per second.
        # ZOMBIE_SPEED in config is 1, maybe that's too slow if it's per frame?
        # Config says ZOMBIE_SPEED = 1. If it's used as multiplier for dt (ms), that's very fast?
        # In entities.py: self.x -= self.speed * (dt / 1000.0) * 60
        # If speed is 20, it moves 20 * 1 * 1 = 20 pixels per second roughly if formula is correct.
        # entities.py: self.x -= self.speed * (dt / 1000.0) * 60
        # Wait, if dt is 16ms, dt/1000 is 0.016. * 60 is ~1. So speed is pixels per frame essentially?
        # If I want 20 pixels per second.
        # update formula: x -= speed * dt_sec * 60.
        # dt_sec * 60 is roughly 1. So speed is pixels per frame.
        # If I want 20 pixels per second, and frame rate is 60, speed should be 20/60 = 0.33.
        # Or I should adjust the update formula.
        # Let's stick to a reasonable speed value. ZOMBIE_SPEED=1 in config.
        # Let's use that.
        super().__init__(x, y, health=100, speed=ZOMBIE_SPEED, damage=1)

    def draw(self, surface):
        rect = pygame.Rect(self.x + 10, self.y + 10, CELL_WIDTH - 20, CELL_HEIGHT - 20)
        pygame.draw.rect(surface, RED, rect)

        # Health bar
        if self.health < 100:
            pygame.draw.rect(surface, RED, (self.x + 10, self.y - 5, CELL_WIDTH - 20, 5))
            pygame.draw.rect(surface, GREEN, (self.x + 10, self.y - 5, (CELL_WIDTH - 20) * max(0, self.health / 100), 5))
