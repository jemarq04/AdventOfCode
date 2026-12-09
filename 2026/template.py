import argparse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-x", "--example", action="store_true", help="use example input")
    args = parser.parse_args()

    inputs = []
    with open("example.txt" if args.example else "inputs.txt") as infile:
        inputs.extend(line.strip() for line in infile)


if __name__ == "__main__":
    main()
