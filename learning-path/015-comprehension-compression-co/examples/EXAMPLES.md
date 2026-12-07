# Examples: 015 Comprehension Compression Co.

Each case calls one function from `packing.py`. `ITEMS` (the sample list) is tent 2.4 kg, stove 0.9, map 0.1, sleeping bag 1.6 and torch 0.2; the tent and stove aren't packed yet.

These are the exact cases the checks in `tests/` use (they live in `cases.json` next to this file). Every expected output was produced by running the solution.

## Normal cases

| Case | Call | Result |
|------|------|--------|
| Unpacked items | `unpacked_names([{'name': 'tent', 'weight': 2.4, 'packed': False}, {'name': 'stove', 'weight': 0.9, 'packed': False}, {'name': 'map', 'weight': 0.1, 'packed': True}, {'name': 'sleeping bag', 'weight': 1.6, 'packed': True}, {'name': 'torch', 'weight': 0.2, 'packed': True}])` | `['tent', 'stove']` |
| Heavy items (over 1 kg) | `heavy_items([{'name': 'tent', 'weight': 2.4, 'packed': False}, {'name': 'stove', 'weight': 0.9, 'packed': False}, {'name': 'map', 'weight': 0.1, 'packed': True}, {'name': 'sleeping bag', 'weight': 1.6, 'packed': True}, {'name': 'torch', 'weight': 0.2, 'packed': True}])` | `['tent', 'sleeping bag']` |
| Heavy items with a lower limit | `heavy_items([{'name': 'tent', 'weight': 2.4, 'packed': False}, {'name': 'stove', 'weight': 0.9, 'packed': False}, {'name': 'map', 'weight': 0.1, 'packed': True}], 0.5)` | `['tent', 'stove']` |
| Weights by name | `weights([{'name': 'tent', 'weight': 2.4, 'packed': False}, {'name': 'stove', 'weight': 0.9, 'packed': False}, {'name': 'map', 'weight': 0.1, 'packed': True}, {'name': 'sleeping bag', 'weight': 1.6, 'packed': True}, {'name': 'torch', 'weight': 0.2, 'packed': True}])` | `{'tent': 2.4, 'stove': 0.9, 'map': 0.1, 'sleeping bag': 1.6, 'torch': 0.2}` |
| Total weight | `total_weight([{'name': 'tent', 'weight': 2.4, 'packed': False}, {'name': 'stove', 'weight': 0.9, 'packed': False}, {'name': 'map', 'weight': 0.1, 'packed': True}, {'name': 'sleeping bag', 'weight': 1.6, 'packed': True}, {'name': 'torch', 'weight': 0.2, 'packed': True}])` | `5.2` |
| Shouty labels | `shout_labels([{'name': 'tent', 'weight': 2.4, 'packed': False}, {'name': 'sleeping bag', 'weight': 1.6, 'packed': True}])` | `['TENT!', 'SLEEPING BAG!']` |
| Packed count | `packed_count([{'name': 'tent', 'weight': 2.4, 'packed': False}, {'name': 'stove', 'weight': 0.9, 'packed': False}, {'name': 'map', 'weight': 0.1, 'packed': True}, {'name': 'sleeping bag', 'weight': 1.6, 'packed': True}, {'name': 'torch', 'weight': 0.2, 'packed': True}])` | `3` |

## Edge cases

| Case | Call | Result |
|------|------|--------|
| An empty list totals 0 | `total_weight([])` | `0` |
| Exactly at the limit isn't heavy | `heavy_items([{'name': 'pot', 'weight': 1.0, 'packed': False}, {'name': 'pan', 'weight': 1.01, 'packed': False}])` | `['pan']` |
| Everything packed | `unpacked_names([{'name': 'map', 'weight': 0.1, 'packed': True}])` | `[]` |

## Invalid input

| Case | Call | Result |
|------|------|--------|
| An item without a weight (a missing key crashes, before and after the refactor) | `total_weight([{'name': 'mystery', 'packed': False}])` | raises `KeyError` |
