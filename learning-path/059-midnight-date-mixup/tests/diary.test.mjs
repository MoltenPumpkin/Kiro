// Checks for assignment 059. Run them from the assignment folder:
//
//     node --test tests/
//
// Each case sets the time zone first (its "tz").

import assert from "node:assert/strict";
import { test } from "node:test";

import { loadCases, runCase } from "./harness.mjs";

for (const example of loadCases()) {
    test(example.name, async () => {
        assert.deepEqual(await runCase(example.input), example.expected);
    });
}
