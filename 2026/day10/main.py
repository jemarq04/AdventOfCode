import argparse
from math import prod
from queue import PriorityQueue

Region = list[list[str]]
Coord = tuple[int, int]


def print_region(region: Region, robots: list[Coord] | None = None) -> None:
    if robots is None:
        for row in region:
            print(" ".join(row))
    else:
        new_region = [["." if tile == "@" else tile for tile in row] for row in region]
        for ii, jj in robots:
            new_region[ii][jj] = "@"
        for row in new_region:
            print(" ".join(row))
    print()


def print_regions(regions: list[Region]) -> None:
    for i, region in enumerate(regions):
        print("Region", i)
        print_region(region)


def shift_coord(i: int, j: int, dirn: str) -> Coord:
    match dirn:
        case "U":
            return i - 1, j
        case "R":
            return i, j + 1
        case "D":
            return i + 1, j
        case "L":
            return i, j - 1
        case _:
            return -1, -1


def get_neighbors(i: int, j: int) -> dict[str, Coord]:
    return {dirn: shift_coord(i, j, dirn) for dirn in "URDL"}


def find_shortest_path(region: Region, start: Coord, end: Coord) -> str:
    check = [(start, "")]
    seen = [start]
    while check:
        coord, path = check.pop(0)
        if coord == end:
            # print(path)
            return path
        for dirn, neighbor in get_neighbors(*coord).items():
            if neighbor not in seen and region[neighbor[0]][neighbor[1]] != "#":
                seen.append(neighbor)
                check.append((neighbor, path + dirn))
    return ""


def solve_region(region: Region) -> int:
    nrows = len(region)
    robots = [(1, j) for j, tile in enumerate(region[1]) if tile == "@"]
    shelters = [(nrows - 2, j) for j, tile in enumerate(region[nrows - 2]) if tile == "S"]

    return sum(len(find_shortest_path(region, robot, shelter)) for robot, shelter in zip(robots, shelters))


def compute_heuristic(region: Region) -> list[list[int]]:
    nrows = len(region)
    ncols = len(region[0])
    robots = [(1, j) for j, tile in enumerate(region[1]) if tile == "@"]
    shelters = [(nrows - 2, j) for j, tile in enumerate(region[nrows - 2]) if tile == "S"]

    result = [[0 for _ in range(ncols)] for _ in range(nrows)]
    for idx, shelter in enumerate(shelters):
        jmin = robots[idx][1]
        jmax = robots[idx + 1][1] if idx < len(robots) - 1 else ncols
        for i in range(nrows):
            for j in range(jmin, jmax):
                if region[i][j] in "#S":
                    continue
                temp = find_shortest_path(region, (i, j), shelter)
                if temp != "":
                    result[i][j] = len(temp)
    return result


def solve_broadcast(region: Region) -> int:
    nrows = len(region)
    robots = tuple([(1, j) for j, tile in enumerate(region[1]) if tile == "@"])
    shelters = tuple([(nrows - 2, j) for j, tile in enumerate(region[nrows - 2]) if tile == "S"])
    directions = "RDLU"

    heuristic = compute_heuristic(region)
    check = PriorityQueue()
    check.put((0, 0, robots))
    f_score = {robots: max(heuristic[i][j] for i, j in robots)}
    g_score = {robots: 0}
    while not check.empty():
        _, g, coords = check.get()
        if coords == shelters:
            # print(g)
            return g
        # print_region(region, coords)

        for dirn in directions:
            temp_coords = []
            for coord in coords:
                i, j = shift_coord(*coord, dirn)
                temp_coords.append(coord if region[i][j] == "#" else (i, j))
            temp_coords = tuple(temp_coords)

            new_g = g + 1
            if temp_coords not in g_score or new_g < g_score[temp_coords]:
                new_f = new_g + max(heuristic[i][j] for i, j in temp_coords)
                f_score[temp_coords] = new_f
                g_score[temp_coords] = new_g
                check.put((new_f, new_g, temp_coords))
    return 0


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-x", "--example", action="store_true", help="use example input")
    args = parser.parse_args()

    regions = []
    with open("example.txt" if args.example else "inputs.txt") as infile:
        temp_region = []
        for line in infile:
            if line.isspace():
                regions.append(list(temp_region))
                temp_region.clear()
            else:
                temp_region.append(list(line.strip()))
        regions.append(list(temp_region))

    if args.example:
        print_regions(regions)

    result_part1 = prod(solve_region(region) for region in regions)
    print("Part 1:", result_part1)

    result_part2 = prod(solve_broadcast(region) for region in regions)
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
