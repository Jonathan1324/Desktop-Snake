import mouse as Raw
import screen as Screen

class Grid:
    def __init__(self, screen_width, screen_height, grid_x, grid_y):
        self.columns = screen_width // grid_x
        self.rows = screen_height // grid_y
        self.grid_positions = Screen.get_grid_positions(self.columns, self.rows, grid_x, grid_y)

        self.locked = False

    def move_icon(self, old_column, old_row, new_column, new_row) -> bool:
        if self.locked: return True
        if not (0 <= old_column < self.columns and
            0 <= old_row < self.rows and
            0 <= new_column < self.columns and
            0 <= new_row < self.rows):
            return False
        
        old_x, old_y = self.grid_positions[old_row][old_column]
        new_x, new_y = self.grid_positions[new_row][new_column]
        Raw.move_icon(old_x, old_y, new_x, new_y)
        return True
    
    def lock(self):
        if not self.locked: self.locked = True

    def unlock(self):
        if self.locked: self.locked = False
