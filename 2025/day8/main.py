import argparse
import itertools
from math import prod, sqrt

Coordinate = tuple[int, int, int]


def get_circuit(graph: dict[Coordinate, set[Coordinate]], start: Coordinate) -> list[Coordinate]:
    check = [start]
    seen = [start]
    while check:
        node = check.pop(0)
        for other_node in graph[node]:
            if other_node not in seen:
                seen.append(other_node)
                check.append(other_node)

    return seen


def find(graph: dict[Coordinate, set[Coordinate]], start: Coordinate, target: Coordinate) -> bool:
    check = [start]
    seen = [start]
    while check:
        node = check.pop(0)
        for other_node in graph[node]:
            if other_node == target:
                return True
            if other_node not in seen:
                seen.append(other_node)
                check.append(other_node)
    return False


def get_distance(point1: Coordinate, point2: Coordinate) -> float:
    return sqrt(sum((point1[i] - point2[i]) ** 2 for i in range(3)))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-x", "--example", action="store_true", help="use example input")
    args = parser.parse_args()

    max_connections = 10 if args.example else 1_000

    inputs = []
    with open("example.txt" if args.example else "inputs.txt") as infile:
        for line in infile:
            x, y, z = [int(n) for n in line.strip().split(",")]
            inputs.append((x, y, z))

    distances = {(coord1, coord2): get_distance(coord1, coord2) for coord1, coord2 in itertools.combinations(inputs, 2)}
    pairs = [item[0] for item in sorted(distances.items(), key=lambda item: item[1])]
    connections = {coord: set() for coord in inputs}
    for num_connections, pair in enumerate(pairs, start=1):
        connections[pair[0]].add(pair[1])
        connections[pair[1]].add(pair[0])
        if num_connections >= max_connections:
            break

    circuits = []
    for coord in connections:
        if not any(coord in circuit for circuit in circuits):
            circuits.append(get_circuit(connections, coord))
    result_part1 = prod(len(circuit) for circuit in sorted(circuits, key=len)[-3:])
    print("Part 1:", result_part1)

    connections = {coord: set() for coord in inputs}
    for pair in pairs:
        if find(connections, pair[0], pair[1]):
            continue
        connections[pair[0]].add(pair[1])
        connections[pair[1]].add(pair[0])
        if len(get_circuit(connections, pair[0])) == len(inputs):
            break

    result_part2 = prod(coord[0] for coord in pair)
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
