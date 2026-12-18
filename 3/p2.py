import argparse

import lib

parser = argparse.ArgumentParser()
parser.add_argument("input_file", help="path to the input file")
args = parser.parse_args()

grid = lib.TreeGrid.from_file(args.input_file)
square_count = grid.count_all_non_grid_aligned_squares()
print(square_count)