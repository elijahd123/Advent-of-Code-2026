from math import prod


def main(input_lines):
    
    appearances = {}

    for line in input_lines:
        if line in appearances:
            appearances[line] += 1
        else:
            appearances[line] = 1

    most_frequent = sorted(appearances.keys(), key=lambda x: appearances[x], reverse=True)
    print(prod(map(lambda x: int(x), most_frequent[0:3])))
