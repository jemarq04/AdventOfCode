def main():
    inputs = []
    with open("inputs.txt") as infile:
        inputs.extend(list(line.strip()) for line in infile)

    for row in inputs:
        print("".join(row))
    print()

    result_part1 = 0
    for i in range(len(inputs)):
        for j in range(len(inputs[i])):
            if inputs[i][j] != "#":
                continue

            for shift in range(1, len(inputs) - i):
                if (
                    inputs[i + shift][j] == "#"
                    and j + shift < len(inputs[i])
                    and inputs[i][j + shift] == "#"
                    and inputs[i + shift][j + shift] == "#"
                ):
                    # print(f"Found square at {i},{j} with side length {shift}")
                    result_part1 += 1

    print("Part 1:", result_part1)

    def sign(num: int) -> int:
        return -1 if num < 0 else 1

    result_part2 = 0
    for i in range(len(inputs)):
        for j in range(len(inputs[i])):
            if inputs[i][j] != "#":
                continue

            for ii in range(i, len(inputs)):
                for jj in range(len(inputs[i])):
                    if ii == i and jj <= j:
                        continue  # only check after current position

                    if inputs[ii][jj] == "#":
                        shift_i = ii - i
                        shift_j = jj - j

                        # To avoid double counting rotated squares or diamonds
                        if shift_i > abs(shift_j) or shift_i == shift_j:
                            continue

                        check = []
                        if shift_i == -shift_j:
                            # diamond
                            check = [(shift_i, -shift_j), (2 * shift_i, 0)]
                        elif shift_i == 0:
                            # no rotation
                            check = [(shift_j, 0), (shift_j, shift_j)]
                        else:
                            # rotated square
                            check = [
                                (abs(shift_j), -sign(shift_j) * shift_i),
                                (shift_i + abs(shift_j), -sign(shift_j) * shift_i + shift_j),
                            ]

                        if all(
                            0 <= i + shift[0] < len(inputs)
                            and 0 <= j + shift[1] < len(inputs[i + shift[0]])
                            and inputs[i + shift[0]][j + shift[1]] == "#"
                            for shift in check
                        ):
                            # print(f"Found square at {i},{j} with shifts {shift_i}, {shift_j}")
                            result_part2 += 1

    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
