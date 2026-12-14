from pathlib import Path
from lib import sequence, sequence_length, get_move

p = Path("input.txt")

with open(p) as fh:
    instructions = fh.read()

current_position = 'r'
movement = 0
for next_position in instructions:
    movement += get_move(current_position, next_position)
    current_position = next_position

print(movement)
