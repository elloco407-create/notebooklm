import pygame
from .config import *

class GameObject:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.alive = True

    def update(self, dt, game_state):
        pass

    def draw(self, surface):
        pass

class Plant(GameObject):
    def __init__(self, x, y, cost, health):
        super().__init__(x, y)
        self.cost = cost
        self.health = health
        self.timer = 0

    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            self.alive = False

    def update(self, dt, game_state):
        # Base plant update logic if any
        pass

    def draw(self, surface):
        # Default draw if not overridden, but assets manager handles drawing usually
        # But we can call asset manager here
        pass

class Zombie(GameObject):
    def __init__(self, x, y, health, speed, damage):
        super().__init__(x, y)
        self.health = health
        self.speed = speed
        self.damage = damage
        self.attacking = False
        self.attack_timer = 0
        self.attack_speed = 1000 # ms

    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            self.alive = False

    def update(self, dt, game_state):
        if not self.attacking:
            self.x -= self.speed * (dt / 1000.0) * 60 # Normalizing speed

        # Attack logic handles in check_collisions or here if target is known

class Projectile(GameObject):
    def __init__(self, x, y, speed, damage):
        super().__init__(x, y)
        self.speed = speed
        self.damage = damage
        self.radius = 5

    def update(self, dt, game_state):
        self.x += self.speed * (dt / 1000.0) * 60
        if self.x > SCREEN_WIDTH:
            self.alive = False

    def draw(self, surface):
        pygame.draw.circle(surface, GREEN, (int(self.x), int(self.y)), self.radius)
