def is_tree(tree_pos, line_i, tile_i):
    if line_i in tree_pos:
        return tile_i in tree_pos[line_i]
    return False


def main(input_lines):

    tree_positions = {}

    # populate dict of all tree positions
    for line_index in range(len(input_lines)):
        current_trees = {}
        for tile_index in range(len(input_lines[line_index])):
            if input_lines[line_index][tile_index] == '#':
                dists = []

                for tree_tile_i in current_trees:
                    dists.append(tile_index-tree_tile_i)

                current_trees[tile_index] = dists.copy()

        if len(current_trees) > 1:
            tree_positions[line_index] = current_trees

    #print(tree_positions)

    squares = 0

    for line_index in tree_positions:
        current_line = tree_positions[line_index]
        for tile_index in current_line:
            for current_dist in current_line[tile_index]:
                if is_tree(tree_positions, line_index+current_dist, tile_index):
                    if is_tree(tree_positions, line_index+current_dist, tile_index-current_dist):
                        squares += 1
        
    print(squares)