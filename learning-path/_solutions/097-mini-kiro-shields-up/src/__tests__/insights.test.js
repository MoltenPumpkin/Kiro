// Regression tests for the heatmap's bugs (094).   npm run test:mine
import { afterEach, expect, test } from "vitest";

import { heatLevel } from "../heat.js";
import { weekColumns } from "../quilt.js";

const zone = process.env.TZ;
afterEach(() => {
    process.env.TZ = zone;
});

test("a small value still shows as level 1", () => {
    expect(heatLevel(1, 9)).toBe(1);
    expect(heatLevel(9, 9)).toBe(4);
});

test("the days are right east of London too", () => {
    process.env.TZ = "Pacific/Auckland";
    const days = weekColumns(2026).flat().filter(Boolean);
    expect(days[0]).toBe("2026-01-01");
    expect(days.at(-1)).toBe("2026-12-31");
});
