import argparse
import itertools

Coord = tuple[int, int]
Range = tuple[int, int]


def get_largest_area(red_tiles: list[Coord]) -> int:
    max_area = 0
    for tile1, tile2 in itertools.combinations(red_tiles, 2):
        area = (1 + abs(tile1[0] - tile2[0])) * (1 + abs(tile1[1] - tile2[1]))
        if area > max_area:
            max_area = area
    return max_area


def get_largest_red_green_area(red_tiles: list[Coord]) -> int:
    num_red_tiles = len(red_tiles)

    # Store all edges
    h_edges: dict[int, list[Range]] = {}
    v_edges: dict[int, list[Range]] = {}
    for idx, red_tile in enumerate(red_tiles):
        next_tile = red_tiles[idx + 1] if idx + 1 < num_red_tiles else red_tiles[0]
        imin = min(red_tile[0], next_tile[0])
        imax = max(red_tile[0], next_tile[0])
        jmin = min(red_tile[1], next_tile[1])
        jmax = max(red_tile[1], next_tile[1])
        if imin == imax:
            if imin in h_edges:
                h_edges[imin].append((jmin, jmax))
            else:
                h_edges[imin] = [(jmin, jmax)]
        elif jmin == jmax:
            if jmin in v_edges:
                v_edges[jmin].append((imin, imax))
            else:
                v_edges[jmin] = [(imin, imax)]

    # Check that each rectangle never crosses over an edge
    max_area = 0
    for tile1, tile2 in itertools.combinations(red_tiles, 2):
        imin = min(tile1[0], tile2[0])
        imax = max(tile1[0], tile2[0])
        jmin = min(tile1[1], tile2[1])
        jmax = max(tile1[1], tile2[1])
        # First, check to make sure top/bottom edge doesn't cross any *vertical* edges
        contained = True
        for j, v_edge in v_edges.items():
            # Case 1: Crosses within edge.
            # Case 2: Crosses at corners
            if j in range(jmin + 1, jmax) and any(
                imin in range(e[0], e[1]) or imax in range(e[0] + 1, e[1] + 1) for e in v_edge
            ):
                contained = False
                break
        if not contained:
            continue
        # Last, check to make sure left/right edge doesn't cross any *horizontal* edges
        for i, h_edge in h_edges.items():
            # Case 1: Crosses within edge.
            # Case 2: Crosses at corners
            if i in range(imin + 1, imax) and any(
                jmin in range(e[0], e[1]) or jmax in range(e[0] + 1, e[1] + 1) for e in h_edge
            ):
                contained = False
                break
        if not contained:
            continue

        area = (imax - imin + 1) * (jmax - jmin + 1)
        if area > max_area:
            max_area = area

    return max_area


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-x", "--example", action="store_true", help="use example input")
    args = parser.parse_args()

    inputs = []
    with open("example.txt" if args.example else "inputs.txt") as infile:
        for line in infile:
            i, j = [int(n) for n in line.strip().split(",")]
            inputs.append((i, j))

    result_part1 = get_largest_area(inputs)
    print("Part 1:", result_part1)

    result_part2 = get_largest_red_green_area(inputs)
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
