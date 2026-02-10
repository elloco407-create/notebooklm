import pygame
from .config import *

class UI:
    def __init__(self, asset_manager):
        self.asset_manager = asset_manager
        # Adjust card positions to not overlap with Sun counter at (10, 10)
        self.cards = [
            {"type": "PeaSunflower", "cost": PEA_SUNFLOWER_COST, "rect": pygame.Rect(200, 10, 70, 90)},
            {"type": "WallNutBomb", "cost": WALL_NUT_BOMB_COST, "rect": pygame.Rect(280, 10, 70, 90)}
        ]
        self.selected_card = None

    def draw(self, surface, sun):
        # Draw Sun
        # We rely on asset_manager to draw sun, or we draw it ourselves if we want better control
        # asset_manager.draw_sun draws at (10, 10)
        self.asset_manager.draw_sun(surface, sun)

        # Draw Cards
        for card in self.cards:
            selected = (self.selected_card == card["type"])
            self.asset_manager.draw_card(surface, card["rect"].x, card["rect"].y, card["type"], card["cost"], selected)

    def handle_click(self, pos, sun):
        x, y = pos
        # Check card clicks
        for card in self.cards:
            if card["rect"].collidepoint(x, y):
                # Allow selecting even if not enough sun?
                # Usually yes, but planting fails. Or prevent selection.
                # Let's prevent selection if not enough sun for better feedback (or lack thereof)
                if sun >= card["cost"]:
                    if self.selected_card == card["type"]:
                        self.selected_card = None # Deselect
                    else:
                        self.selected_card = card["type"]
                    return True

        # If clicked outside cards, we don't necessarily clear selection unless it's a grid click handled elsewhere
        return False

    def get_selected_plant(self):
        return self.selected_card

    def clear_selection(self):
        self.selected_card = None
