from pathlib import Path
from lib import sequence, sequence_length, get_move

# Read instructions and build a dictionary of instruction counts
p = Path("input.txt")
with open(p) as fh:
    instructions = fh.read()
instruction_counts = {}
for instruction in instructions:
    instruction_counts[instruction] = instruction_counts.get(instruction, 0) + 1

total_moves = 0
current_position = 'r'
while instruction_counts:
    # Moving to the current position will always be the largest move
    if (current_position in instruction_counts) and (instruction_counts[current_position] > 0):
        total_moves += instruction_counts[current_position] * sequence_length
        del instruction_counts[current_position]

    # If we can't move to the current position, find the next largest move
    largest_move = {'instruction': '', 'distance': 0}
    for instruction in instruction_counts.keys():
        move_distance = get_move(current_position, instruction)
        if move_distance > largest_move['distance']:
            largest_move['instruction'] = instruction
            largest_move['distance'] = move_distance

    # Execute the largest available move and update the count.
    if largest_move['distance'] > 0:
        total_moves += largest_move['distance']
        current_position = largest_move['instruction']
        instruction_counts[largest_move['instruction']] = instruction_counts.get(largest_move['instruction'], 0) - 1

print(f"The answer is: {total_moves}")