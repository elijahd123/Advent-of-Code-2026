from math import copysign


def is_tree(input_lines, line_i, tile_i):
    if len(input_lines) <= line_i:
        return False

    if len(input_lines[line_i]) <= tile_i or tile_i < 0:
        return False
    try:
        if input_lines[line_i][tile_i] != '#':
            return False
    except:
        print(line_i, tile_i)
    
    return True

def main(input_lines):
    squares = 0
    for line_i in range(len(input_lines)):
        current_line = input_lines[line_i]
        for tile_i in range(len(current_line)):

            if not is_tree(input_lines, line_i, tile_i):
                continue

            for second_line_i in range(line_i, len(input_lines)):
                second_line = input_lines[second_line_i]
                for second_tile_i in range(len(second_line)):

                    if second_line_i == line_i and second_tile_i <= tile_i:
                        continue

                    if not is_tree(input_lines, second_line_i, second_tile_i):
                        continue

                    gradient = (second_line_i-line_i, second_tile_i-tile_i)

                    if gradient[1] > 0:
                        continue

                    perp_gradient = (abs(gradient[1]), -int(copysign(1, gradient[1]))*gradient[0])

                    third = (line_i+perp_gradient[0], tile_i+perp_gradient[1])
                    fourth = (second_line_i+perp_gradient[0], second_tile_i+perp_gradient[1])

                    if is_tree(input_lines, third[0], third[1]) and is_tree(input_lines, fourth[0], fourth[1]):
                        squares += 1
    print(squares)
