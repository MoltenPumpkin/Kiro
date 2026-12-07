# Checklist: 012 Modules Moving Day

The automatic checks prove the output didn't change. These prove the code
got better. Tick each one honestly.

- [ ] `starter/helpers.py` exists with `box_label`, `total_weight`,
      `heaviest` and `plan_trips`, each with a one-line docstring.
- [ ] `helpers.py` has no `print` calls and no code outside functions.
- [ ] Running `python3 -c "import helpers"` inside `starter/` prints nothing.
- [ ] `planner.py` imports from `helpers` and has a `main()` function plus
      the `if __name__ == "__main__":` guard.
- [ ] The label f-string appears only once (in `box_label`).
- [ ] Variables have clear names (no `b`, `t`, `h`, `cur`).
- [ ] The checks passed after every step, not only at the end.
