import { expect, test } from "vitest";

import { yearStats } from "../stats.js";

test("an empty year", () => {
    expect(yearStats({})).toEqual({ total: 0, daysLogged: 0, bestStreak: 0, average: 0 });
});

test("the best streak runs across the end of a month", () => {
    const days = { "2026-01-30": 1, "2026-01-31": 2, "2026-02-01": 3, "2026-02-05": 4 };
    expect(yearStats(days)).toEqual({ total: 10, daysLogged: 4, bestStreak: 3, average: 2.5 });
});

test("zero and null days don't count", () => {
    expect(yearStats({ "2026-03-01": 0, "2026-03-02": null, "2026-03-03": 2 }).daysLogged).toBe(1);
});

test("a date that isn't real is refused", () => {
    expect(() => yearStats({ "2026-02-30": 1 })).toThrow(RangeError);
});
