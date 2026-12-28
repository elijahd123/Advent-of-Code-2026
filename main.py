from Utils.read_file import TextFile

from Day_6 import p1, p2

day = 6

input_file_path = f"Day_{day}/input.txt"
input_file = TextFile(input_file_path)
input_lines = input_file.get_lines()

print("-------| Part 1 |-------")
p1.main(input_lines)

print("-------| Part 2 |-------")
p2.main(input_lines)