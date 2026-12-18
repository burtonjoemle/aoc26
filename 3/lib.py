from dataclasses import dataclass


@dataclass
class Coord:
    x: int
    y: int

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __hash__(self) -> int:
        t = self.x, self.y
        return hash(t)

@dataclass
class Square:
    tl: Coord
    tr: Coord
    bl: Coord
    br: Coord

    @classmethod
    def from_tl_tr(cls, tl: Coord, tr: Coord):
        """Construct a square from a pair of top-left and top-right coordinates.
        """
        x_diff = abs(tr.x - tl.x)
        y_diff = abs(tr.y - tl.y)
    
        br_x = tr.x - y_diff
        br_y = tr.y + x_diff
        br = Coord(br_x, br_y)

        bl_x = tl.x - y_diff
        bl_y = tl.y + x_diff
        bl = Coord(bl_x, bl_y)
    
        return Square(tl, tr, bl, br)


    def __iter__(self):
        yield from [self.tl, self.tr, self.bl, self.br]
        

@dataclass
class TreeGrid:
    grid: list[list[bool]]
    size: int

    def __init__(self, grid: list[list[bool]]):
        self.grid = grid
        self.size = len(grid)

    @classmethod
    def from_file(cls, file_path: str):
        """Parse a grid from a text file. Hashes (#) represent trees, any other
        character represents non-trees.
        """
        with open(file_path) as fh:
            grid = [[char == "#" for char in line.strip()] for line in fh]
        return cls(grid)


    @classmethod
    def from_scratch(cls, size: int):
        """Generate an empty (treeless) grid of a given size.
        """
        grid = [[False for x in range(size)] for y in range(size)]
        return cls(grid)


    def set(self, coord: Coord, val: bool) -> None:
        """Set the value at a given coordinate.
        """
        self.grid[coord.y][coord.x] = val

    def get(self, coord: Coord) -> bool:
        """Get the value at a given coordinate.
        """
        return self.grid[coord.y][coord.x]


    def print(self) -> None:
        """Print the grid to the console.
        """
        for row in self.grid:
            for val in row:
                symbol = "#" if val else "."
                print(symbol, end="")
            print()


    def straight_line_from(self, start: Coord, x_offset: int = 1, y_offset: int = 1):
        """Yield coordinates in a straight line from start. The gradient of the
        line is determined by x_offset and y_offset.
        """

        if x_offset == 0 and y_offset == 0:
            raise ValueError("x and y offsets cannot both be zero")

        x = start.x + x_offset
        y = start.y + y_offset

        while y < self.size and x < self.size:
            yield Coord(x, y)
            y += y_offset
            x += x_offset


    def iter_trees(self):
        """Iterate through coordinates of trees in the grid from top-left to
        bottom-right.
        """
        for y, row in enumerate(self.grid):
            for x, val in enumerate(row):
                if val:
                    yield Coord(x, y)


    def is_within_bounds(self, square: Square):
        """Returns True if all corners of a given square are within the bounds 
        of the grid.
        """
        for coord in square:
            if not ((0 <= coord.x < self.size) and (0 <= coord.y < self.size)):
                return False
        return True


    def check_square(self, square: Square):
        """Returns True if a tree exists at all corners of a given square.
        """
        try:
            return self.get(square.tl) \
                    and self.get(square.tr) \
                    and self.get(square.bl) \
                    and self.get(square.br)
        except IndexError:
            return False


    def count_grid_aligned_squares(self, tl: Coord) -> int:
        """Count grid-aligned tree squares in the grid with a given top-left
        coordinate.
        """
        square_count = 0
        for tr in self.straight_line_from(tl, y_offset=0, x_offset=1):
            if not self.get(tr):
                continue

            potential_square = Square.from_tl_tr(tl, tr)
            if self.check_square(potential_square):
                square_count += 1

        return square_count


    def count_non_grid_aligned_squares(self, tl: Coord) -> int:
        """Count tree squares in the grid with a given top-left coordinate.
        """
        checked = set()
        square_count = 0
        
        # If the y_offset is larger than tl_x there will be no possible squares.
        for y_offset in range(tl.x + 1):
            for x_offset in range(1, self.size - tl.y):
                if y_offset == 0 and x_offset > 1:
                    continue
                for tr in self.straight_line_from(tl, y_offset=y_offset, x_offset=x_offset):
                    if tr in checked:
                        continue
                    checked.add(tr)

                    potential_square = Square.from_tl_tr(tl, tr)

                    # If any of the bl/br coords are out of bounds this line has been 
                    # exhausted.
                    if not self.is_within_bounds(potential_square):
                        break

                    if self.check_square(potential_square):
                        square_count += 1

        return square_count


    def count_all_non_grid_aligned_squares(self) -> int:
        """Count all tree squares in the grid.
        """
        square_count = 0
        for tree_coord in self.iter_trees():
            square_count += self.count_non_grid_aligned_squares(tree_coord)
        return square_count


    def count_all_grid_aligned_squares(self) -> int:
        """Count all grid-aligned tree squares in the grid.
        """
        square_count = 0
        for tree_coord in self.iter_trees():
            square_count += self.count_grid_aligned_squares(tree_coord)
        return square_count
