import pyautogui

def get_size():
    return pyautogui.size()

def get_grid_positions(columns: int, rows: int, grid_x: int, grid_y: int):
    positions = []
    for row in range(rows):
        row_positions = []
        for col in range(columns):
            x: int = col * grid_x + (grid_x // 2)
            y: int = row * grid_y + (grid_y // 2)
            row_positions.append((x, y))
        positions.append(row_positions)
    return positions
