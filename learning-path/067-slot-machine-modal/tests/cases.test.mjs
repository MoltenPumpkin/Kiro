// The checks for this assignment. Run them from starter/ with:  npm test
import { test } from "vitest";

import { checkCase, loadCases } from "./vue-harness.mjs";

for (const example of loadCases()) {
    test(example.name, () => checkCase(example));
}
