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
    button_functions = [lambda n: n]
    buttons = input_lines[0].split(' ')
    buttons = list(map(lambda s: s[1:-1], buttons))

    for button in buttons:
        button_functions.append(generate_func(button))

    results = set()

    for func_a in button_functions:
        for func_b in button_functions:
            for func_c in button_functions:
                result = func_c(func_b(func_a(0)))
                #print(f"{result}\t{func_a(1)}\t{func_b(1)}\t{func_c(1)}")
                results.add(result)

    print(sum(results))
