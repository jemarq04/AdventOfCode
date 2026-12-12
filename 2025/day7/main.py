def main() -> None:
    grid: list[list[str | int]] = []
    with open("inputs.txt") as infile:
        grid.extend(list(line.strip()) for line in infile)

    result_part1 = 0
    for i in range(1, len(grid)):
        for j in range(len(grid[i])):
            if grid[i - 1][j] == "S" or type(grid[i - 1][j]) is int:
                incident = grid[i - 1][j]
                incident = 1 if incident == "S" else incident
                if grid[i][j] == "^":
                    # Assign right split
                    grid[i][j + 1] = incident
                    if type(grid[i - 1][j + 1]) is int:
                        grid[i][j + 1] = grid[i][j + 1] + grid[i - 1][j + 1]

                    # Assign left split
                    if type(grid[i][j - 1]) is int:
                        grid[i][j - 1] = grid[i][j - 1] + incident
                    else:
                        grid[i][j - 1] = incident
                        if type(grid[i - 1][j - 1]) is int:
                            grid[i][j - 1] = grid[i][j - 1] + grid[i - 1][j - 1]

                    result_part1 += 1
                elif grid[i][j] == ".":
                    grid[i][j] = incident

    print("Part 1:", result_part1)

    result_part2 = sum(val for val in grid[-1] if type(val) is int)
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
