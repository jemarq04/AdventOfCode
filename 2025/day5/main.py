def main() -> None:
    fresh_ranges = []
    ingredients = []
    with open("inputs.txt") as infile:
        parse_ingredients = False
        for line in infile:
            if line.isspace():
                parse_ingredients = True
                continue

            if parse_ingredients:
                ingredients.append(line.strip())
            else:
                fresh_ranges.append([int(x) for x in line.strip().split("-")])

    result_part1 = 0
    for ingredient in ingredients:
        for begin, end in fresh_ranges:
            if begin <= int(ingredient) <= end:
                result_part1 += 1
                break
    print("Part 1:", result_part1)

    def check_overlap(range1: list[int], range2: list[int]) -> bool:
        b1, e1 = range1
        b2, e2 = range2
        return b2 <= b1 <= e2 or b2 <= e1 <= e2

    def merge_ranges(range1: list[int], range2: list[int]) -> list[int]:
        b1, e1 = range1
        b2, e2 = range2
        return [min(b1, b2), max(e1, e2)]

    fresh_ranges.sort()
    exclusive_ranges = []
    for fresh_range in fresh_ranges:
        if exclusive_ranges and check_overlap(fresh_range, exclusive_ranges[-1]):
            exclusive_ranges[-1] = merge_ranges(fresh_range, exclusive_ranges[-1])
        else:
            exclusive_ranges.append(fresh_range)

    result_part2 = sum(end - begin + 1 for begin, end in exclusive_ranges)
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
