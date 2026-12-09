FREQ = 3


def main() -> None:

    inputs = []
    with open("input.txt") as infile:
        inputs.extend(int(line.strip()) for line in infile)

    frequencies = {}
    for x in inputs:
        if x in frequencies:
            frequencies[x] += 1
        else:
            frequencies[x] = 1

    sorted_frequencies = sorted(frequencies.items(), key=lambda item: item[1])
    result = 1
    for x in [item[0] for item in sorted_frequencies[-FREQ:]]:
        result *= x
    print("Part 1:", result)

    result = 1
    for x in [item[0] for item in sorted_frequencies[:FREQ]]:
        result *= x
    print("Part 2:", result)


if __name__ == "__main__":
    main()
