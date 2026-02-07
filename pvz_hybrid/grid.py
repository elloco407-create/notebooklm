from .config import *

class Grid:
    def __init__(self):
        self.rows = GRID_ROWS
        self.cols = GRID_COLS
        self.cells = [[None for _ in range(self.cols)] for _ in range(self.rows)]
        self.start_x = GRID_START_X
        self.start_y = GRID_START_Y
        self.cell_width = CELL_WIDTH
        self.cell_height = CELL_HEIGHT

    def get_cell_coords(self, row, col):
        """Returns the top-left coordinates of a cell."""
        x = self.start_x + col * self.cell_width
        y = self.start_y + row * self.cell_height
        return x, y

    def get_grid_pos(self, x, y):
        """Returns the (row, col) for a given screen coordinate."""
        if x < self.start_x or y < self.start_y:
            return None
        col = int((x - self.start_x) // self.cell_width)
        row = int((y - self.start_y) // self.cell_height)
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return row, col
        return None

    def is_empty(self, row, col):
        """Checks if a cell is empty."""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.cells[row][col] is None
        return False

    def place_plant(self, row, col, plant):
        """Places a plant in a cell."""
        if self.is_empty(row, col):
            self.cells[row][col] = plant
            plant.x, plant.y = self.get_cell_coords(row, col)
            return True
        return False

    def remove_plant(self, row, col):
        """Removes a plant from a cell."""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            self.cells[row][col] = None

    def get_plant_at(self, row, col):
        """Returns the plant at the given grid position."""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.cells[row][col]
        return None
