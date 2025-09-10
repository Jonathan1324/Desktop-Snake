import grid as Grid

class Snake:
    def __init__(self, grid: Grid, start_body: list[tuple[int, int]]):
        self.grid: Grid = grid
        self.body: list[tuple[int, int]] = start_body
        self.direction: tuple[int, int] = (1, 0)

    def move(self) -> bool:
        target_column, target_row = self.body[0]
        direction_column, direction_row = self.direction
        target_column += direction_column
        target_row += direction_row

        last_column, last_row = self.body[-1]
        result: bool = self.grid.move_icon(last_column, last_row, target_column, target_row)
        if not result:
            return False

        for i in range(0, len(self.body)):
            old_column, old_row = self.body[i]

            self.body[i] = (target_column, target_row)

            target_column = old_column
            target_row = old_row

        return True
