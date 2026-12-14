sequence = "roygbv"
sequence_length = len(sequence)

def get_move(current_position, next_position):
    sequence = "roygbv"
    sequence_length = len(sequence)
    sequence_map = { char: i for i, char in enumerate(sequence) }

    current_position_int = sequence_map[current_position]
    next_position_int = sequence_map[next_position]
    
    if next_position_int == current_position_int:
        return sequence_length
    elif next_position_int < current_position_int:
        return sequence_length + (next_position_int - current_position_int)
    else:
        return next_position_int - current_position_int