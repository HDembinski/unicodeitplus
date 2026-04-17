"""Console script for unicodeitplus."""
import argparse
import sys
from unicodeitplus import replace, parse


def main() -> int:
    """Convert simple LaTeX into an unicode approximation to paste anywhere."""
    parser = argparse.ArgumentParser(description=main.__doc__)
    parser.add_argument("ARG", nargs="*", help="some LaTeX code")
    args = parser.parse_args()

    def convert(s: str) -> str:
        if "$" not in s:
            return replace(s)
        return parse(s)

    if args.ARG:
        sargs = " ".join(args.ARG)
        sys.stdout.write(convert(sargs) + "\n")
    elif not sys.stdin.isatty():
        for line in sys.stdin:
            line = line.rstrip("\n")
            sys.stdout.write(convert(line) + "\n")
    else:
        parser.print_help()
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())  # pragma: no cover
