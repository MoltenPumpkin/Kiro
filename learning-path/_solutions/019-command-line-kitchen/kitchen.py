"""
kitchen.py: the Command-Line Kitchen.

    python3 kitchen.py bake cake --layers 3
    python3 kitchen.py boil 8 --salt
    python3 kitchen.py order soup salad --table 4
    python3 kitchen.py --help
"""

import argparse
import sys


def build_parser():
    """Return the argument parser with the bake, boil and order commands."""
    parser = argparse.ArgumentParser(prog="kitchen.py", description="Commands for the Command-Line Kitchen.")
    commands = parser.add_subparsers(dest="command", required=True)

    bake = commands.add_parser("bake", help="bake something with layers")
    bake.add_argument("item", help="what to bake")
    bake.add_argument("--layers", type=int, default=1, help="how many layers (default 1)")

    boil = commands.add_parser("boil", help="boil water")
    boil.add_argument("minutes", type=int, help="how long")
    boil.add_argument("--salt", action="store_true", help="add salt")

    order = commands.add_parser("order", help="take a table's order")
    order.add_argument("dishes", nargs="+", help="one or more dishes")
    order.add_argument("--table", type=int, required=True, help="the table number")
    return parser


def main(argv=None):
    """Run one kitchen command. `argv` is a list of arguments (None: the real ones)."""
    args = build_parser().parse_args(argv)
    if args.command == "bake":
        if args.layers < 1:
            sys.exit("A cake needs at least 1 layer.")
        print(f"Baking a {args.layers}-layer {args.item}.")
    elif args.command == "boil":
        if args.minutes < 1:
            sys.exit("Boil for at least 1 minute.")
        water = "salted water" if args.salt else "water"
        print(f"Boiling {water} for {args.minutes} minutes.")
    elif args.command == "order":
        print(f"Table {args.table} ordered: {', '.join(args.dishes)}.")


if __name__ == "__main__":
    main()
