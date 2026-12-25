def main(input_lines):
    repeated_path_section = "roygbv"
    instructions = list(input_lines[0])

    path_section_length = len(repeated_path_section)

    path_values = {}
    for path_character_index in range(len(repeated_path_section)):
        path_values[repeated_path_section[path_character_index]] = path_character_index

    distance = 0
    position = 0

    #print(instructions)
    temp = path_values['r']
    path_values['r'] = path_section_length
    instructions.sort(key=lambda x: path_values[x], reverse=True)
    path_values['r'] = temp
    #print(instructions)

    for instruction in instructions:
        instruction_value = path_values[instruction]

        if position >= instruction_value:
            distance += path_section_length
        distance += instruction_value - position

        position = instruction_value

    print(distance)
