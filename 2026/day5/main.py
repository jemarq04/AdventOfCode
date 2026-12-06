import itertools

DISPLAY_START = 0
MAX_DIGITS = 4


def press_button(button: str, start: int = 0) -> int:
    display = start
    if button[1:-1] == "bksp":
        display_str = str(display)
        if len(display_str) > 1:
            display = int(str(display)[:-1])
        else:
            display = DISPLAY_START
    elif button[1:-1] == "oct":
        display = int(oct(display)[2:])
    elif button[1:-1].isdigit():
        if display == DISPLAY_START:
            display = int(button[1:-1])
        else:
            display = int(str(display) + button[1:-1])
    elif button[1] == "*":
        display *= int(button[2:-1])
    elif button[1] == "/":
        display //= int(button[2:-1])
    else:
        old, new = button[1:-1].split("->")
        display = int(str(display).replace(old, new))

    if len(str(display)) > MAX_DIGITS:
        display = start
    return display


def main() -> None:
    inputs: list[str] = []
    with open("inputs.txt") as infile:
        inputs += next(infile).strip().split()

    print(inputs)

    max_presses = 3
    possible_numbers = {0}
    for num_presses in range(1, max_presses + 1):
        for sequence in itertools.product(inputs, repeat=num_presses):
            display = DISPLAY_START
            for button in sequence:
                display = press_button(button, start=display)
            possible_numbers.add(display)

    result_part1 = sum(possible_numbers)
    print("Part 1:", result_part1)

    possible_numbers = {0}
    temp = {0}
    while temp:
        temp = {press_button(button, start) for button in inputs for start in temp} - possible_numbers - temp
        possible_numbers.update(temp)

    result_part2 = sum(possible_numbers)
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
