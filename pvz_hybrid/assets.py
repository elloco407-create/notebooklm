import pygame
from .config import *

class AssetManager:
    """Manages game assets (images, fonts, sounds)."""

    def __init__(self):
        self._fonts = {}

    def get_font(self, size=24):
        if size not in self._fonts:
            self._fonts[size] = pygame.font.SysFont(None, size)
        return self._fonts[size]

    def draw_plant(self, surface, x, y, plant_type):
        """Draws a plant at the given coordinates."""
        # Placeholder for drawing plants
        # Plants are drawn as rectangles
        rect = pygame.Rect(x + 10, y + 10, CELL_WIDTH - 20, CELL_HEIGHT - 20)

        color = GREEN
        if plant_type == "PeaSunflower":
            color = YELLOW
        elif plant_type == "WallNutBomb":
            color = BROWN

        pygame.draw.rect(surface, color, rect)

    def draw_zombie(self, surface, x, y, zombie_type):
        """Draws a zombie at the given coordinates."""
        # Placeholder for drawing zombies
        rect = pygame.Rect(x + 10, y + 10, CELL_WIDTH - 20, CELL_HEIGHT - 20)
        color = RED
        pygame.draw.rect(surface, color, rect)

    def draw_projectile(self, surface, x, y):
        """Draws a projectile at the given coordinates."""
        # Projectiles are circles
        pygame.draw.circle(surface, GREEN, (int(x), int(y)), 5)

    def draw_grid(self, surface):
        """Draws the game grid."""
        for row in range(GRID_ROWS):
            for col in range(GRID_COLS):
                rect = pygame.Rect(
                    GRID_START_X + col * CELL_WIDTH,
                    GRID_START_Y + row * CELL_HEIGHT,
                    CELL_WIDTH,
                    CELL_HEIGHT
                )
                pygame.draw.rect(surface, BLACK, rect, 1)

    def draw_sun(self, surface, amount):
        """Draws the sun counter."""
        font = self.get_font(36)
        text = font.render(f"Sun: {amount}", True, BLACK)
        surface.blit(text, (10, 10))

    def draw_card(self, surface, x, y, plant_type, cost, selected):
        """Draws a plant selection card."""
        rect = pygame.Rect(x, y, 70, 90)
        color = WHITE if not selected else (200, 200, 200)
        pygame.draw.rect(surface, color, rect)
        pygame.draw.rect(surface, BLACK, rect, 2)

        font = self.get_font(20)
        name_text = font.render(plant_type[:3], True, BLACK)
        cost_text = font.render(str(cost), True, BLACK)

        surface.blit(name_text, (x + 5, y + 5))
        surface.blit(cost_text, (x + 5, y + 70))
