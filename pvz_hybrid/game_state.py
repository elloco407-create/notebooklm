import pygame
import random
from .config import *
from .assets import AssetManager
from .grid import Grid
from .zombies import BasicZombie

class GameState:
    """Manages the state of the game (entities, resources, level progress)."""

    def __init__(self, asset_manager):
        self.asset_manager = asset_manager
        self.sun = 50
        self.plants = []
        self.zombies = []
        self.projectiles = []
        self.game_over = False
        self.grid = Grid()
        self.selected_plant = None

        # Wave Management
        self.wave_timer = 0
        self.wave_interval = 5000 # Start with 5 seconds

    def add_plant(self, row, col, plant):
        if self.grid.place_plant(row, col, plant):
            self.plants.append(plant)
            return True
        return False

    def spawn_zombie(self):
        row = random.randint(0, GRID_ROWS - 1)
        # Spawn off-screen to the right
        x = GRID_START_X + GRID_COLS * CELL_WIDTH
        y = GRID_START_Y + row * CELL_HEIGHT
        zombie = BasicZombie(x, y)
        self.zombies.append(zombie)

    def update(self, dt):
        """Updates the game state."""
        if self.game_over:
            return

        # Wave Spawner
        self.wave_timer += dt
        if self.wave_timer >= self.wave_interval:
            self.spawn_zombie()
            self.wave_timer = 0
            if self.wave_interval > 1000:
                self.wave_interval -= 50

        # Update plants
        for plant in self.plants[:]:
            if not plant.alive:
                if hasattr(plant, 'on_death'):
                    plant.on_death(self)
                self.plants.remove(plant)
                # Also remove from grid
                for r in range(self.grid.rows):
                    for c in range(self.grid.cols):
                        if self.grid.cells[r][c] == plant:
                            self.grid.cells[r][c] = None
                continue
            plant.update(dt, self)

        # Update zombies
        for zombie in self.zombies[:]:
            if not zombie.alive:
                self.zombies.remove(zombie)
                continue
            zombie.update(dt, self)

            # Check Game Over
            if zombie.x < GRID_START_X - CELL_WIDTH // 2:
                self.game_over = True

        # Update projectiles
        for projectile in self.projectiles[:]:
            if not projectile.alive:
                self.projectiles.remove(projectile)
                continue
            projectile.update(dt, self)

        self.check_collisions()

    def check_collisions(self):
        # Projectiles hitting Zombies
        for projectile in self.projectiles:
            if not projectile.alive:
                continue

            proj_rect = pygame.Rect(projectile.x - projectile.radius, projectile.y - projectile.radius, projectile.radius * 2, projectile.radius * 2)
            for zombie in self.zombies:
                zombie_rect = pygame.Rect(zombie.x, zombie.y, CELL_WIDTH, CELL_HEIGHT)
                if proj_rect.colliderect(zombie_rect):
                    zombie.take_damage(projectile.damage)
                    projectile.alive = False
                    break

        # Zombies hitting Plants
        for zombie in self.zombies:
            zombie_rect = pygame.Rect(zombie.x, zombie.y, CELL_WIDTH, CELL_HEIGHT)
            collision = False

            # Check for plants in the same cell
            center_x = zombie.x + CELL_WIDTH / 2
            center_y = zombie.y + CELL_HEIGHT / 2

            grid_pos = self.grid.get_grid_pos(center_x, center_y)
            if grid_pos:
                row, col = grid_pos
                plant = self.grid.get_plant_at(row, col)
                if plant:
                    plant_rect = pygame.Rect(plant.x, plant.y, CELL_WIDTH, CELL_HEIGHT)
                    if zombie_rect.colliderect(plant_rect):
                        collision = True
                        zombie.attacking = True
                        plant.take_damage(zombie.damage * 0.05)

            if not collision:
                zombie.attacking = False

    def draw(self, surface):
        """Draws the game state to the screen."""
        self.asset_manager.draw_grid(surface)

        # Draw plants
        for plant in self.plants:
            plant.draw(surface)

        # Draw zombies
        for zombie in self.zombies:
            zombie.draw(surface)

        # Draw projectiles
        for projectile in self.projectiles:
            projectile.draw(surface)

        self.asset_manager.draw_sun(surface, self.sun)

        if self.game_over:
            font = self.asset_manager.get_font(72)
            text = font.render("GAME OVER", True, RED)
            surface.blit(text, (SCREEN_WIDTH // 2 - 200, SCREEN_HEIGHT // 2 - 50))
