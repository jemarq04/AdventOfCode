import argparse
from math import ceil, sqrt


def get_password(seed: str, start: int, size: int) -> str:
    def get_char(seed: str, m: int) -> str:
        l0 = len(seed)
        if m <= l0:
            return seed[m - 1]

        def get_min_iterations(l: int) -> int:
            return ceil(0.5 * (-1 + sqrt(1 + 8 * (l - l0))))

        def get_length(n: int) -> int:
            return l0 + (n * (n + 1)) // 2

        # get number of iterations that will contain mth character
        n = get_min_iterations(m)
        # after n iterations, length of string will be l
        l = get_length(n)
        # this means the lth character is also the nth by construction

        # the m1th character is the mth character
        #  (can be found by iterating down from l and up from m1=n)
        m1 = n + l - m
        # determine m1th character!
        return get_char(seed, m1)

    password = ""
    for i in range(start, start + size):
        password += get_char(seed, i)
    return password


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-x", "--example", action="store_true", help="use example input")
    parser.add_argument("-t", "--test", action="store_true", help="use test input")
    args = parser.parse_args()

    with open("example.txt" if args.example else "inputs.txt") as infile:
        seed = next(infile).strip().split()[-1]
        start = int(next(infile).strip().split()[-1])
        size = int(next(infile).strip().split()[-1])

    if args.test:
        seed = "".join(str(i) for i in range(len(seed)))

    idx = 0
    pass_string = seed
    while True:
        pass_string += pass_string[idx : 2 * idx + 1][::-1]
        idx += 1
        if len(pass_string) >= start + size:
            break
    result_part1 = pass_string[start - 1 : start + size - 1]
    print("Part 1:", result_part1)
    # print("Part 1:", get_password(seed, start, size))

    # Part 2
    start += 100_000_000_000_000
    result_part2 = get_password(seed, start, size)
    print("Part 2:", result_part2)


if __name__ == "__main__":
    main()
