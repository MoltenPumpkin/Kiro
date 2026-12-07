# Checklist: 029 Comma Chaos Cleanup

- [ ] `parse_csv` and `to_csv_line` are gone.
- [ ] Reading uses `csv.DictReader`; writing uses `csv.writer`.
- [ ] Both files are opened with `newline=""` and `encoding="utf-8"`.
- [ ] The messages, sorting and cleaning rules are unchanged.
- [ ] The checks passed after each step.
