def main(input_lines):

    tree_positions = []

    # populate list of all tree positions
    for line_index in range(len(input_lines)):
        for tile_index in range(len(input_lines[line_index])):
            if input_lines[line_index][tile_index] == '#':
                tree_positions.append((line_index, tile_index))

    for pos in tree_positions:
        pass
