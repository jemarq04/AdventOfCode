import argparse

import numpy as np

Coordinate = str


def get_midpoint(x1: int, x2: int) -> int:
    return (x1 + x2) // 2


def get_coord(inputs: dict[str, list[str]], target: str, known: dict[str, Coordinate] | None = None) -> Coordinate:
    if known is None:
        known = {}
    if target in known:
        return known[target]

    if inputs[target][0] == "at":
        return inputs[target][1]

    needs = inputs[target][1::2] if inputs[target][0] == "between" else [inputs[target][-1]]
    for need in needs:
        if need not in known:
            known[need] = get_coord(inputs, need, known=known)

    if inputs[target][0] == "between":
        point1, point2 = [[int(n) for n in known[need].split(",")] for need in needs]
        result = (get_midpoint(point1[0], point2[0]), get_midpoint(point1[1], point2[1]))
    else:
        point = [int(n) for n in known[needs[0]].split(",")]
        shifts = [int(n) for n in inputs[target][0].split(",")]
        result = (point[0] + shifts[0], point[1] + shifts[1])

    return f"{result[0]},{result[1]}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-x", "--example", action="store_true", help="use example input")
    args = parser.parse_args()

    # Part 1
    inputs = {}
    with open("example.txt" if args.example else "inputs.txt") as infile:
        for line in infile:
            key, _, *info = line.strip().split()
            inputs[key] = info

    result_part1 = get_coord(inputs, "SHOVEL")
    print("Part 1:", result_part1)

    if args.example:
        print("No example provided for part 2.")
        return

    # Part 2
    inputs = {}
    with open("example.txt" if args.example else "inputs.txt") as infile:
        for line in infile:
            key, _, *info = line.strip().split()
            if key in inputs:
                inputs[key].append(info)
            else:
                inputs[key] = [info]

    labels = set()
    for label, infos in inputs.items():
        labels.add(label)
        for info in infos:
            if info[0] == "at":
                continue
            if info[0] == "between":
                labels.update(info[1::2])
            else:
                labels.add(info[-1])

    labels = [f"{label}{axis}" for label in labels for axis in "xy"]
    base_eqn = dict.fromkeys(labels, 0.0)
    # for (equations)*x=b
    equations = []
    b = []
    count = 0
    for label, infos in inputs.items():
        for info in infos:
            eqn_x = dict(base_eqn) | {f"{label}x": 1.0}
            eqn_y = dict(base_eqn) | {f"{label}y": 1.0}
            if info[0] == "at":
                point = [int(n) for n in info[1].split(",")]
                b.append(point[0])
                b.append(point[1])
            elif info[0] == "between":  # (A + B)/2
                eqn_x |= {f"{l}x": -0.5 for l in info[1::2]}
                eqn_y |= {f"{l}y": -0.5 for l in info[1::2]}
                b += [0, 0]
            else:
                shifts = [int(n) for n in info[0].split(",")]
                eqn_x |= {f"{info[-1]}x": -1.0}
                eqn_y |= {f"{info[-1]}y": -1.0}
                b.append(shifts[0])
                b.append(shifts[1])
            count += 1
            equations += [eqn_x, eqn_y]

    matrix = np.array([list(row.values()) for row in equations])
    result = np.linalg.lstsq(matrix, np.array(b))
    # print(result[0][labels.index("SHOVELx")], result[0][labels.index("SHOVELy")])
    result_part2 = ",".join(str(int(result[0][labels.index(f"X{axis}")] + 0.5)) for axis in "xy")
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
