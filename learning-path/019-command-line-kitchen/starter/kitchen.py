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
    # TODO: add the subcommands and their arguments
    return parser


def main(argv=None):
    """Run one kitchen command. `argv` is a list of arguments (None: the real ones)."""
    args = build_parser().parse_args(argv)
    # TODO: do what the command asks


if __name__ == "__main__":
    main()
