import argparse

Range = tuple[int, int]
Instruction = list[str]


def accumulate(inputs: list[Instruction], target: int) -> int:
    acc = target
    for info in inputs:
        if len(info) == 5 or (info[-2] == ">" and acc > int(info[-1])) or (info[-2] == "<" and acc < int(info[-1])):
            if info[2] == "acc":
                acc += int(info[4])
            else:
                acc = int(info[2]) - acc
    return acc


def find(info: Instruction, check: list[int]) -> set[int]:
    check = list(check)
    next_check = set()
    if len(info) == 5:
        while check:
            acc = check.pop(0)

            if info[2] == "acc":
                acc -= int(info[4])
            else:
                acc = int(info[2]) - acc

            next_check.add(acc)
    else:
        while check:
            acc = check.pop(0)

            possible = acc
            if info[2] == "acc":
                possible -= int(info[4])
            else:
                possible = int(info[2]) - possible

            if info[-2] == ">":
                if possible > int(info[-1]):
                    next_check.add(possible)

                if acc <= int(info[-1]):
                    next_check.add(acc)
            else:
                if possible < int(info[-1]):
                    next_check.add(possible)

                if acc >= int(info[-1]):
                    next_check.add(acc)
    return next_check


def find_all(inputs: list[Instruction], target: int) -> set[int]:
    check = [target]
    for info in inputs[::-1]:
        check = list(find(info, check))

    return set(check)


def find_ranges(info: Instruction, check: list[Range]) -> list[Range]:
    next_check: list[Range] = []

    if len(info) == 5:
        while check:
            acc_min, acc_max = check.pop(0)

            if info[2] == "acc":
                acc_min -= int(info[4])
                acc_max -= int(info[4])
            else:
                acc_min, acc_max = acc_max, acc_min
                acc_min = int(info[2]) - acc_min
                acc_max = int(info[2]) - acc_max

            next_check.append((acc_min, acc_max))
    else:
        while check:
            acc_min, acc_max = check.pop(0)

            bdry = int(info[-1])
            possible_min = acc_min
            possible_max = acc_max
            if info[2] == "acc":
                possible_min -= int(info[4])
                possible_max -= int(info[4])
            else:
                possible_min, possible_max = possible_max, possible_min
                possible_min = int(info[2]) - possible_min
                possible_max = int(info[2]) - possible_max

            if info[-2] == ">":
                if possible_max > bdry:
                    if possible_min > bdry:
                        next_check.append((possible_min, possible_max))
                    else:
                        next_check.append((bdry + 1, possible_max))

                if acc_min <= bdry:
                    next_check.append((acc_min, min(acc_max, bdry)))
            else:
                if possible_min < bdry:
                    if possible_max < bdry:
                        next_check.append((possible_min, possible_max))
                    else:
                        next_check.append((possible_min, bdry - 1))

                if acc_max >= bdry:
                    next_check.append((max(acc_min, bdry), acc_max))

    result = []
    for acc in sorted(next_check):
        if result and (
            (acc[0] - 1) <= result[-1][0] <= (acc[1] + 1) or (result[-1][0] - 1) <= acc[0] <= (result[-1][1] + 1)
        ):
            result[-1] = (min(acc[0], result[-1][0]), max(acc[1], result[-1][1]))
        else:
            result.append(acc)
    return result


def find_all_ranges(inputs: list[Instruction], target: int) -> list[Range]:
    check = [(target, target)]
    for info in inputs[::-1]:
        check = find_ranges(info, list(check))

    return check


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-x", "--example", action="store_true", help="use example input")
    args = parser.parse_args()

    inputs = []
    with open("example.txt" if args.example else "inputs.txt") as infile:
        inputs.extend(line.strip().split() for line in infile)

    result_part1 = accumulate(inputs, 2026)
    print("Part 1:", result_part1)

    result_part2 = sum(end - begin + 1 for begin, end in find_all_ranges(inputs, 2026))
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
