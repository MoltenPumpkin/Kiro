import { expect, test } from "vitest";

import { entriesAddress } from "../stores/entries.js";

test("only the filters that are set go in the address", () => {
    expect(entriesAddress()).toBe("/api/entries");
    expect(entriesAddress({ metric: "Deep sleep", from: "", to: "2026-12-07" }))
        .toBe("/api/entries?metric=Deep+sleep&to=2026-12-07");
});
