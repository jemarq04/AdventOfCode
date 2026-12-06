import argparse

BASE_COORDS_EXAMPLE = {
    "1": (11, 20),
    "2": (10, 22),
    "3": (12, 20),
}
BASE_COORDS = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}
TARGET_EXAMPLE = "7"
TARGET = "2026"


def breadth_first_search(graph: dict[str, set[str]], start: str, goal: str) -> int:
    check = [start]
    distance = {start: 0}
    while check:
        vtx = check.pop(0)
        if vtx == goal:
            break
        for other_vtx in graph[vtx]:
            if other_vtx not in distance:
                distance[other_vtx] = distance[vtx] + 1
                check.append(other_vtx)

    return distance[goal]


def get_potential_coords(
    graph: dict[str, set[str]], base_coords: dict[str, tuple], target: str
) -> list[tuple[int, int]]:
    coords = {}
    for base_id in base_coords:
        distance = breadth_first_search(graph, base_id, target)
        for shift_i in range(distance + 1):
            shift_j = distance - shift_i
            for hstep in [1, -1]:
                if hstep < 0 and shift_i == 0:
                    break
                for vstep in [1, -1]:
                    if vstep < 0 and shift_j == 0:
                        break
                    coord = (hstep * shift_i + base_coords[base_id][0], vstep * shift_j + base_coords[base_id][1])
                    if coord not in coords:
                        coords[coord] = 1
                    else:
                        coords[coord] += 1
    return [item[0] for item in sorted(coords.items(), key=lambda item: item[1]) if item[1] == len(base_coords)]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-x", "--example", action="store_true", help="use example input")
    args = parser.parse_args()

    inputs: list[str] = []
    with open("example.txt" if args.example else "inputs.txt") as infile:
        inputs.extend(line.strip() for line in infile)

    # Adjacency list
    vertex_edges: dict[str, set[str]] = {}
    for line in inputs:
        info = line.split("-")
        base_vertex = info[0]
        other_vertices = info[1].split(",")
        if base_vertex in vertex_edges:
            vertex_edges[base_vertex].update(other_vertices)
        else:
            vertex_edges[base_vertex] = set(other_vertices)

        for other_vertex in other_vertices:
            if other_vertex in vertex_edges:
                vertex_edges[other_vertex].add(base_vertex)
            else:
                vertex_edges[other_vertex] = {base_vertex}
    vertex_edges = dict(sorted(vertex_edges.items(), key=lambda item: int(item[0])))
    # print(min(vertex_edges), max(vertex_edges), len(vertex_edges))

    corners = [vtx for vtx, edges in vertex_edges.items() if len(edges) == 2]
    result_part1 = None
    for vtx in vertex_edges:
        distance = -1
        for corner in corners:
            temp = breadth_first_search(vertex_edges, corner, vtx)
            if distance < 0:
                distance = temp
            elif distance != temp:
                break
        else:
            result_part1 = vtx
            break
    print("Part 1:", result_part1)

    target = TARGET_EXAMPLE if args.example else TARGET
    base_coords = BASE_COORDS_EXAMPLE if args.example else BASE_COORDS
    result_part2 = ""
    while True:
        coords = get_potential_coords(vertex_edges, base_coords, target)
        if len(coords) == 1:
            result_part2 = ",".join(str(v) for v in coords[0])
            break

        # Add additional context with known coordinates if we can't
        # identify our target yet
        added = 0
        add_max = 5
        for vtx in vertex_edges:
            print(vtx)
            if vtx not in base_coords:
                temp = get_potential_coords(vertex_edges, base_coords, vtx)
                if len(temp) == 1:
                    base_coords |= {vtx: temp[0]}
                    added += 1
                    if added == add_max:
                        break

    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
