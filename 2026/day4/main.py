import itertools
import re

COLORS = "roygbv"


def solve(inputs: list[str]) -> int:
    result = 0
    for barcode in inputs:
        num_errors = barcode.count("?")
        if num_errors:
            pattern = ""
            available_colors = barcode.replace("?", "") if num_errors != len(barcode) else "r"
            for repl in itertools.product(available_colors, repeat=num_errors):
                temp = barcode
                for col in repl:
                    temp = temp.replace("?", col, 1)
                # print("Check", temp)
                for i in range(1, len(temp)):
                    if (not pattern or i < len(pattern)) and (temp[:i] * 20).startswith(temp):
                        pattern = temp[:i]

            if not pattern:
                # print(f"ERROR1: {barcode}: no pattern found")
                pattern = temp.replace("?", available_colors[0])
            # print(f"{barcode}: {pattern}")
            result += len(pattern)
        else:
            match = re.match(r"(.+?)\1+", barcode)
            pattern = ""
            if match is not None and re.match(barcode, match.group(1) * 20):
                pattern = match.group(1)
            else:
                # print(f"ERROR2: {barcode}: no pattern found")
                for i in range(1, len(barcode) + 1):
                    if (not pattern or i < len(pattern)) and (barcode[:i] * 20).startswith(barcode):
                        pattern = barcode[:i]
                if not pattern:
                    pattern = barcode
            # print(f"{barcode}: {pattern}")
            result += len(pattern)
    return result


def solve2(inputs: list[str]) -> int:
    result = 0

    def is_match(col1: str, col2: str) -> bool:
        return col1 == "?" or col2 == "?" or col1 == col2

    for barcode in inputs:
        for size in range(1, len(barcode) + 1):
            batches = list(itertools.batched(barcode, size))
            columns = list(itertools.zip_longest(*batches, fillvalue="?"))
            for column in columns:
                to_match = next((color for color in column if color != "?"), "?")
                if any(not is_match(color, to_match) for color in column[1:]):
                    break
            else:
                result += size
                break

    return result


def main() -> None:
    inputs = []
    with open("inputs.txt") as infile:
        inputs.extend(line.strip() for line in infile)

    result_part1 = solve2(inputs)
    print("Part 1:", result_part1)

    result_part2 = solve2(["".join(inputs)])
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
