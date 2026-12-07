import { expect, test } from "vitest";

import { shownValue } from "../format.js";

test.each([
    ["count", null, "0"],
    ["count", 3, "3"],
    ["number", null, "–"],
    ["number", 7.5, "7.5"],
    ["boolean", 1, "Yes"],
    ["boolean", 0, "No"],
    ["boolean", null, "No"],
])("shownValue(%s, %s) is %s", (kind, value, shown) => {
    expect(shownValue(kind, value)).toBe(shown);
});
