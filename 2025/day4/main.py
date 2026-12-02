def main():
    grid = []
    with open("inputs.txt") as infile:
        for line in infile:
            line = line.strip()
            grid.append(list(line))

    def remove_rolls(grid: list[list[str]]) -> (int, list[list[str]]):
        removed = []
        new_grid = [["." if val == "x" else val for val in row] for row in grid]
        for cur_y, row in enumerate(grid):
            for cur_x, val in enumerate(row):
                if val != "@":
                    continue

                num_adjacent = 0
                for y in range(-1, 2):
                    check_y = y + cur_y
                    if check_y < 0:
                        continue
                    if check_y >= len(grid):
                        break

                    for x in range(-1, 2):
                        if x == 0 and y == 0:
                            continue
                        check_x = x + cur_x
                        if check_x < 0:
                            continue
                        if check_x >= len(row):
                            break

                        if grid[check_y][check_x] == "@":
                            num_adjacent += 1

                if num_adjacent < 4:
                    new_grid[cur_y][cur_x] = "x"
                    removed.append((cur_x, cur_y))
        return len(removed), new_grid

    result_part1, grid = remove_rolls(grid)

    num_removed = result_part1
    result_part2 = result_part1
    while num_removed > 0:
        num_removed, grid = remove_rolls(grid)
        result_part2 += num_removed

    print("Part 1:", result_part1)
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
