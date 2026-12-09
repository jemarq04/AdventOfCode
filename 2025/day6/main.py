from math import prod


def main() -> None:
    filename = "inputs.txt"
    inputs = []
    with open(filename) as infile:
        inputs.extend(line.strip().split() for line in infile)

    height = len(inputs)
    width = len(inputs[0])

    result_part1 = sum(
        (sum if inputs[-1][j] == "+" else prod)(int(inputs[i][j]) for i in range(height - 1)) for j in range(width)
    )
    print("Part 1:", result_part1)

    inputs = []
    with open(filename) as infile:
        inputs.extend(line[:-1] for line in infile)

    result_part2 = 0
    nums = []
    height = len(inputs)
    width = len(inputs[0])
    for j in range(width - 1, -1, -1):
        num = ""
        for i in range(height):
            if i == height - 1 and not num.isspace():
                nums.append(int(num))
                if inputs[i][j] in "+*":
                    result_part2 += (sum if inputs[i][j] == "+" else prod)(nums)
                    nums = []
            else:
                num += inputs[i][j]

    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
