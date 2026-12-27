from Utils.read_file import TextFile

from Day_3 import p1, p2

day = 3

input_file_path = f"Day_{day}/input.txt"
input_file = TextFile(input_file_path)
input_lines = input_file.get_lines()

test_input_1 = [
    "#...#",
    ".#..#",
    "....#",
    ".....",
    "##..#"
    ]

test_input_2 = [
    "#.#.#",
    ".....",
    "#.#.#",
    ".....",
    "#.#.#"
    ]

test_input_3 = [
    "#####",
    "#####",
    "#####",
    "#####",
    "#####"
    ]

test_input_4 = [
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######"
    ]

test_input_5 = [
    "#.###",
    ".##.#",
    "##.##",
    ".#.#.",
    ".##.#"
    ]

print("-------| Part 1 |-------")
p1.main(input_lines)

print("-------| Part 2 |-------")
p2.main(input_lines)