# 019 · The Command-Line Kitchen

**Unit 2: Programs that remember** · Assignment 19 of 100 · Type: **Build** · Time: about 40 minutes

## Mission

Real terminal programs don't ask questions one at a time: you tell them
everything at once, like `git commit -m "hi"`. Build the Command-Line
Kitchen, which understands `kitchen.py bake cake --layers 3` and friends,
and gives you `--help` for free.

## What you'll learn

- **Command-line arguments**: the words after the program name.
- `argparse`: positional arguments, options (`--layers 3`), flags
  (`--salt`), required options, and lists of values.
- **Subcommands** like `bake`, `boil` and `order`.
- **Exit codes**, and leaving with an error message via `sys.exit`.

## Why it matters

This is exactly how you drive Kiro from the terminal:
`python3 app.py log water 2 --date 2026-12-01` or `python3 kiro.py kill
8000 --force`. Both `app.py` and `kiro.py` use `argparse` with subcommands,
and that's why `python3 app.py --help` lists every command.

## The concept

When you run `python3 kitchen.py bake cake --layers 3`, the words after the
program name are its **arguments**. `argparse` turns them into named values,
checks them, and writes help and error messages for you:

```python
import argparse

parser = argparse.ArgumentParser(prog="pets.py", description="Pet commands.")
parser.add_argument("animal")                            # positional: required
parser.add_argument("--count", type=int, default=1)      # an option with a value
parser.add_argument("--loud", action="store_true")       # a flag: True if given
args = parser.parse_args(["cat", "--count", "2"])
print(args.animal, args.count, args.loud)                # cat 2 False
```

`parse_args()` with no list reads the real command line. With `type=int`,
argparse converts the text and rejects bad values. `nargs="+"` collects one
or more values into a list; `required=True` makes an option compulsory.

**Subcommands** each get their own small parser:

```python
commands = parser.add_subparsers(dest="command", required=True)
feed = commands.add_parser("feed", help="feed a pet")
feed.add_argument("food")
```

When arguments are wrong, argparse prints a usage line and an error to the
**error stream** (stderr) and stops with **exit code 2**. An exit code is a
number a program leaves behind: 0 means success, anything else a failure.
For your own errors, `sys.exit("message")` prints the message to stderr and
exits with code 1.

## Your tasks

Fill in `build_parser()` and `main()` in `starter/kitchen.py`:

1. `bake ITEM [--layers N]`: `N` a whole number, default 1. Prints
   `Baking a N-layer ITEM.` If N is below 1, exit with
   `A cake needs at least 1 layer.`
2. `boil MINUTES [--salt]`: prints `Boiling water for M minutes.`, or
   `Boiling salted water for M minutes.` with `--salt`. Fewer than 1 minute:
   exit with `Boil for at least 1 minute.`
3. `order DISH [DISH ...] --table N`: `--table` is required. Prints
   `Table N ordered: soup, salad.`
4. Leave `prog="kitchen.py"` as it is, so error messages match the checks.

## Done when

All 11 cases in `examples/EXAMPLES.md` pass. Three of them:

| Command | Result |
|---------|--------|
| `python3 kitchen.py bake cake --layers 3` | `Baking a 3-layer cake.` |
| `python3 kitchen.py order soup salad --table 4` | `Table 4 ordered: soup, salad.` |
| `python3 kitchen.py bake cake --layers abc` | exit code 2; last error line `kitchen.py bake: error: argument --layers: invalid int value: 'abc'` |

Also try `python3 starter/kitchen.py --help` and `python3 starter/kitchen.py
bake --help`.

```bash
python3 -m unittest discover -s tests -v
```

## Stretch goal

Add a `--quiet` option to the main parser (before the subcommand) that turns
every message into lowercase whispers.

## Reflect

- Why does argparse use exit code 2 and not 1?
- What did you get for free by using argparse instead of reading `sys.argv`
  yourself?

## Hints

<details><summary>Hint 1</summary>

`commands = parser.add_subparsers(dest="command", required=True)`, then one
`commands.add_parser("bake")` (and so on) per command, with its
`add_argument` calls.

</details>

<details><summary>Hint 2</summary>

`order` needs `add_argument("dishes", nargs="+")` and
`add_argument("--table", type=int, required=True)`. Join the dishes with
`", ".join(args.dishes)`.

</details>

<details><summary>Hint 3</summary>

In `main`, branch on `args.command`. `--layers` is available as
`args.layers` and `--salt` as `args.salt` (True or False).

</details>
