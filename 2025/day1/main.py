def main():
    START = 50
    TRIGGER = 0
    MAX = 100

    with open("inputs.txt") as infile:
        count = 0
        new_count = 0
        dial = START
        for line in infile:
            val = line.strip()

            start_at_zero = dial == 0
            dial += int(val[1:]) * (-1 if val[0] == "L" else 1)

            pass_count = 0
            while dial >= MAX:
                dial -= MAX
                pass_count += 1
            while dial < 0:
                dial += MAX
                pass_count += 1
            new_count += pass_count + (-1 if start_at_zero else 0)

            if dial == TRIGGER:
                count += 1

        print("Part 1:", count)
        print("Part 2:", count + new_count)


if __name__ == "__main__":
    main()
