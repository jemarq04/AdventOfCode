MAX_DIGITS_PART1 = 2
MAX_DIGITS_PART2 = 12


def main() -> None:

    def find_max_digit(bank: str, begin: int, end: int) -> tuple[int, int]:
        val = bank[begin:end]
        max_digit = -1
        max_index = -1
        for idx, digit in enumerate(val):
            num = int(digit)
            if num > max_digit:
                max_digit = num
                max_index = idx
                if num == 9:
                    break
        return begin + max_index, max_digit

    def get_max_joltage(bank: str, num_digits: int) -> int:
        idx = -1
        result = 0
        for power in range(num_digits - 1, -1, -1):
            end = -power if power > 0 else len(bank)
            idx, digit = find_max_digit(bank, idx + 1, end)
            result += digit * (10**power)
        return result

    result_part1 = 0
    result_part2 = 0
    with open("inputs.txt") as infile:
        for line in infile:
            bank = line.strip()
            result_part1 += get_max_joltage(bank, MAX_DIGITS_PART1)
            result_part2 += get_max_joltage(bank, MAX_DIGITS_PART2)

    print("Part 1:", result_part1)
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
