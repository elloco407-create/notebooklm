import sys
import os
import unittest
import pygame

# Add root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

# Set dummy video driver for headless testing
os.environ["SDL_VIDEODRIVER"] = "dummy"

pygame.init()

from pvz_hybrid.game_state import GameState
from pvz_hybrid.plants import PeaSunflower, WallNutBomb
from pvz_hybrid.zombies import BasicZombie
from pvz_hybrid.entities import Projectile
from pvz_hybrid.config import *

# Mock AssetManager
class MockAssetManager:
    def draw_grid(self, surface): pass
    def draw_sun(self, surface, amount): pass
    def draw_plant(self, surface, x, y, type): pass
    def draw_zombie(self, surface, x, y, type): pass
    def draw_projectile(self, surface, x, y): pass
    def get_font(self, size): return pygame.font.Font(None, size)
    def draw_card(self, surface, x, y, type, cost, selected): pass

class TestGameLogic(unittest.TestCase):
    def setUp(self):
        self.am = MockAssetManager()
        self.gs = GameState(self.am)
        self.gs.sun = 1000

    def test_plant_placement(self):
        plant = PeaSunflower(0, 0)
        # Place at 0, 0
        success = self.gs.add_plant(0, 0, plant)
        self.assertTrue(success)
        self.assertEqual(len(self.gs.plants), 1)
        # Check grid
        plant_in_grid = self.gs.grid.get_plant_at(0, 0)
        self.assertEqual(plant_in_grid, plant)

        # Try placing again at same spot
        plant2 = WallNutBomb(0, 0)
        success = self.gs.add_plant(0, 0, plant2)
        self.assertFalse(success)
        self.assertEqual(len(self.gs.plants), 1)
        self.assertEqual(self.gs.grid.get_plant_at(0, 0), plant)

    def test_sun_production(self):
        plant = PeaSunflower(0, 0)
        self.gs.add_plant(0, 0, plant)
        initial_sun = self.gs.sun

        # Simulate time passing
        # PeaSunflower produces sun every SUN_GENERATION_INTERVAL
        # First update needs enough time
        dt = SUN_GENERATION_INTERVAL + 100
        plant.update(dt, self.gs)

        self.assertGreater(self.gs.sun, initial_sun)
        self.assertEqual(self.gs.sun, initial_sun + 25)

    def test_collision_projectile_zombie(self):
        # Zombie at 100, 100
        zombie = BasicZombie(100, 100)
        self.gs.zombies.append(zombie)

        # Projectile at 100, 100
        proj = Projectile(100, 100, 5, 20)
        self.gs.projectiles.append(proj)

        # Update
        self.gs.check_collisions()

        self.assertFalse(proj.alive)
        self.assertLess(zombie.health, 100)

    def test_wallnut_bomb_explosion(self):
        # Place WallNutBomb
        # We need correct coordinates for distance calculation
        row, col = 2, 2
        x, y = self.gs.grid.get_cell_coords(row, col)
        bomb = WallNutBomb(x, y)
        self.gs.add_plant(row, col, bomb)

        # Place zombies nearby
        zombie1 = BasicZombie(x + CELL_WIDTH, y) # Adjacent (within 2*CELL_WIDTH radius)
        zombie2 = BasicZombie(x + CELL_WIDTH * 5, y) # Far away
        self.gs.zombies.append(zombie1)
        self.gs.zombies.append(zombie2)

        # Trigger explosion by taking lethal damage
        bomb.take_damage(bomb.health)

        # Update game state to process death (on_death trigger)
        self.gs.update(100)

        # Zombie1 should take massive damage
        self.assertLess(zombie1.health, 0)

        # Zombie2 should be fine (health=100)
        self.assertEqual(zombie2.health, 100)

if __name__ == "__main__":
    unittest.main()
