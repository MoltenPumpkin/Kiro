import { describe, expect, test } from "vitest";

import { yearStats } from "../stats.js";

describe("yearStats", () => {
  test("a streak that crosses into a new month", () => {
    const stats = yearStats({ "2026-04-30": 1, "2026-05-01": 2, "2026-05-02": 3 });
    expect(stats.bestStreak).toBe(3);
    expect(stats.average).toBe(2);
  });

  test("zero doesn't count as logged", () => {
    expect(yearStats({ "2026-01-01": 0 }).daysLogged).toBe(0);
  });
});
