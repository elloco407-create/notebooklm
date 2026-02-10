import pygame
import sys
import os

# Ensure the parent directory is in the system path to allow relative imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from pvz_hybrid.config import *
from pvz_hybrid.game_state import GameState
from pvz_hybrid.assets import AssetManager
from pvz_hybrid.ui import UI
from pvz_hybrid.plants import PeaSunflower, WallNutBomb

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Plants vs. Zombies: Hybrid Version")
    clock = pygame.time.Clock()

    asset_manager = AssetManager()
    game_state = GameState(asset_manager)
    ui = UI(asset_manager)

    running = True
    while running:
        dt = clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Left click
                    mouse_pos = pygame.mouse.get_pos()

                    # Handle UI Interaction
                    clicked_ui = ui.handle_click(mouse_pos, game_state.sun)

                    # If not UI click, try Grid interaction
                    if not clicked_ui and ui.selected_card:
                        # Check if grid click
                        pos = game_state.grid.get_grid_pos(mouse_pos[0], mouse_pos[1])
                        if pos:
                            row, col = pos
                            cost = 0
                            plant = None

                            if ui.selected_card == "PeaSunflower":
                                cost = PEA_SUNFLOWER_COST
                                plant = PeaSunflower(0, 0) # Coords set by grid
                            elif ui.selected_card == "WallNutBomb":
                                cost = WALL_NUT_BOMB_COST
                                plant = WallNutBomb(0, 0)

                            if game_state.sun >= cost:
                                if game_state.add_plant(row, col, plant):
                                    game_state.sun -= cost
                                    ui.clear_selection()

        screen.fill(WHITE)

        game_state.update(dt)
        game_state.draw(screen)
        ui.draw(screen, game_state.sun)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
