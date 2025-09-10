import screen as Screen
import grid as Grid
import snake as Snake
import windows as Windows
import keyboard

GRID_X = 174
GRID_Y = 148

def main():
    screen_width, screen_height = Screen.get_size()
    grid = Grid.Grid(screen_width, screen_height, GRID_X, GRID_Y)

    snake = Snake.Snake(grid, [(3,1), (2,1), (1,1), (0,1)])

    running: bool = True
    current_direction = snake.direction
    changed_direction: bool = False
    stop: bool = False

    def quit_game(e):
        nonlocal running
        running = False
        grid.lock()

    keyboard.on_press_key("esc", quit_game)
    keyboard.on_press_key("q", quit_game)

    def stop_game(e):
        nonlocal stop
        stop = not stop

    keyboard.on_press_key("e", stop_game)

    DIRECTIONS = {
        "w": (0, -1),
        "a": (-1, 0),
        "s": (0, 1),
        "d": (1, 0)
    }

    def change_direction(key):
        nonlocal current_direction
        nonlocal changed_direction

        if changed_direction: return
        dx, dy = DIRECTIONS[key.name]
        
        if (dx, dy) != (-current_direction[0], -current_direction[1]):
            current_direction = (dx, dy)
            changed_direction = True

    for key in DIRECTIONS.keys():
        keyboard.on_press_key(key, change_direction)

    Windows.close_current_window()

    while running:
        if (stop): continue
        snake.direction = current_direction
        changed_direction = False
        result: bool = snake.move()
        if not result:
            print("Can't move out of screen")
            running = False


if __name__ == "__main__":
    main()
