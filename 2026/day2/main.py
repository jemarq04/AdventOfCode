def travel(instruction: str) -> int:
    cur_idx = 0
    distance = 0
    cycle = "roygbv"
    for waypoint in instruction:
        while True:
            cur_idx += 1
            distance += 1
            if cur_idx == len(cycle):
                cur_idx = 0
            if cycle[cur_idx] == waypoint:
                break
    return distance


def rearrange(instruction: str) -> str:
    cur_pos = "r"
    cycle = "roygbv"
    new_instruction = ""
    waypoints = list(instruction)

    for _ in range(len(instruction)):
        optimal_waypoints = [
            cycle[i % len(cycle)] for i in range(cycle.find(cur_pos), cycle.find(cur_pos) - len(cycle), -1)
        ]
        for wp in optimal_waypoints:
            if wp in waypoints:
                cur_pos = wp
                new_instruction += wp
                waypoints.remove(wp)
                break
    return new_instruction


def main():
    instruction = ""
    with open("inputs.txt") as infile:
        instruction = next(infile).strip()

    result_part1 = travel(instruction)
    result_part2 = travel(rearrange(instruction))

    print("Part 1:", result_part1)
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
