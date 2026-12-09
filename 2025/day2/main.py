def main() -> None:
    result_part1 = 0
    result_part2 = 0

    with open("inputs.txt") as infile:
        line = next(infile).strip()
        ranges = line.split(",")
        for range_str in ranges:
            begin, end = [int(x) for x in range_str.split("-")]
            for num in range(begin, end + 1):
                numstr = str(num)
                numlen = len(numstr)
                if numlen % 2 == 0 and numstr[: numlen // 2] == numstr[-numlen // 2 :]:
                    result_part1 += num

                for i in range(1, numlen // 2 + 1):
                    pattern = numstr[:i]
                    if numstr.count(pattern) * i == numlen:
                        result_part2 += num
                        break

    print("Part 1:", result_part1)
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
