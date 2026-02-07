import pygame
from .entities import Plant, Projectile
from .config import *

class PeaSunflower(Plant):
    """Hybrid plant: Generates sun and shoots peas."""
    def __init__(self, x, y):
        super().__init__(x, y, cost=PEA_SUNFLOWER_COST, health=100)
        self.sun_timer = 0
        self.shoot_timer = 0
        self.sun_interval = SUN_GENERATION_INTERVAL
        self.shoot_interval = 2000 # 2 seconds

    def update(self, dt, game_state):
        self.sun_timer += dt
        self.shoot_timer += dt

        # Sun generation
        if self.sun_timer >= self.sun_interval:
            game_state.sun += 25
            self.sun_timer = 0

        # Shooting logic
        if self.shoot_timer >= self.shoot_interval:
            # Check if there are zombies in the same row
            # We use the center of the plant to determine the row
            row_info = game_state.grid.get_grid_pos(self.x + CELL_WIDTH//2, self.y + CELL_HEIGHT//2)

            if row_info:
                row, col = row_info
                should_shoot = False
                for zombie in game_state.zombies:
                    z_center_y = zombie.y + CELL_HEIGHT // 2
                    z_row = int((z_center_y - GRID_START_Y) // CELL_HEIGHT)

                    if z_row == row and zombie.x > self.x:
                        should_shoot = True
                        break

                if should_shoot:
                    # Spawn projectile
                    projectile = Projectile(self.x + CELL_WIDTH, self.y + CELL_HEIGHT // 2, PROJECTILE_SPEED, 20)
                    game_state.projectiles.append(projectile)
                    self.shoot_timer = 0

    def draw(self, surface):
        rect = pygame.Rect(self.x + 10, self.y + 10, CELL_WIDTH - 20, CELL_HEIGHT - 20)
        pygame.draw.rect(surface, YELLOW, rect)
        # Pea shooter indicator (green circle)
        pygame.draw.circle(surface, GREEN, (int(self.x + CELL_WIDTH - 15), int(self.y + 20)), 5)

class WallNutBomb(Plant):
    """Hybrid plant: High health wall-nut that explodes on death."""
    def __init__(self, x, y):
        super().__init__(x, y, cost=WALL_NUT_BOMB_COST, health=400)
        self.exploded = False

    def on_death(self, game_state):
        """Called when the plant dies."""
        if not self.exploded:
            self.explode(game_state)
            self.exploded = True

    def explode(self, game_state):
        # Explosion logic: damage all zombies in range
        center_x = self.x + CELL_WIDTH // 2
        center_y = self.y + CELL_HEIGHT // 2
        explosion_radius = CELL_WIDTH * 2.0

        # Determine zombies to damage (copy list to avoid issues if we modify it, though damage doesn't remove immediately usually)
        zombies_to_damage = []
        for zombie in game_state.zombies:
            dist = ((zombie.x + CELL_WIDTH//2 - center_x)**2 + (zombie.y + CELL_HEIGHT//2 - center_y)**2)**0.5
            if dist <= explosion_radius:
                zombies_to_damage.append(zombie)

        for zombie in zombies_to_damage:
            zombie.take_damage(500)

    def draw(self, surface):
         rect = pygame.Rect(self.x + 10, self.y + 10, CELL_WIDTH - 20, CELL_HEIGHT - 20)
         pygame.draw.rect(surface, BROWN, rect)
         # Bomb indicator (red circle)
         pygame.draw.circle(surface, RED, (int(self.x + CELL_WIDTH // 2), int(self.y + CELL_HEIGHT // 2)), 10)
