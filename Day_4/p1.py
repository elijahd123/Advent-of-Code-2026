from enum import Enum


class Instructions(Enum):
    R = 'r'
    O = 'o'
    Y = 'y'
    G = 'g'
    B = 'b'
    V = 'v'
    Unknown = '?'


def decode(barcode):

    unique_chars = set(barcode)
    unique_chars.discard(Instructions.Unknown.value)

    min_length = max(1, len(unique_chars))
    max_length = len(barcode)

    """try:
        spare_char = unique_chars.pop()
    except KeyError:
        spare_char = Instructions.R"""

    for code_length in range(min_length, max_length+1):
        failed = False

        code = [Instructions.Unknown.value]*code_length

        for character_index in range(len(barcode)):
            character = barcode[character_index]

            if character == Instructions.Unknown.value:
                continue

            code_index = character_index % code_length
            if code[code_index] not in [Instructions.Unknown.value, character]:
                failed = True
            else:
                code[code_index] = character

        if failed:
            continue
        
        return code_length


def main(input_lines):
    print(sum(map(decode, input_lines)))