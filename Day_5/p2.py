def generate_func(button):
    current_button_function = lambda n: n
            
    if button.startswith('*'):
        arg = int(button[1:])
        current_button_function = lambda n: n * arg

    elif button.startswith('/'):
        arg = int(button[1:])
        current_button_function = lambda n: n // arg

    elif '->' in button:
        args = button.split('->')
        current_button_function = lambda n: int(str(n).replace(args[0], args[1]))

    elif button == 'oct':
        current_button_function = lambda n: int(oct(n)[2:])

    elif button == 'bksp':
        current_button_function = lambda n: n // 10

    else:
        arg = int(button)
        current_button_function = lambda n: 10 * n + arg

    return current_button_function


def main(input_lines):
    button_functions = []
    buttons = input_lines[0].split(' ')
    buttons = list(map(lambda s: s[1:-1], buttons))

    for button in buttons:
        button_functions.append(generate_func(button))

    found = set([0])
    to_use = set([0])

    while len(to_use) > 0:
        value = to_use.pop()

        for func in button_functions:
            new_value = func(value)

            if new_value > 9999:
                continue
            if new_value in found:
                continue

            found.add(new_value)
            to_use.add(new_value)

    print(sum(found))
