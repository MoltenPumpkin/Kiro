// The day store, with a fake fetch.
import { createPinia, setActivePinia } from "pinia";
import { afterEach, beforeEach, expect, test, vi } from "vitest";

import { useDayStore } from "../stores/day.js";

const realFetch = globalThis.fetch;

/** A fetch that answers every request with `status` and `body`, and remembers what it was sent. */
function answerWith(status, body) {
    const fake = vi.fn(async () => new Response(JSON.stringify(body), { status }));
    globalThis.fetch = fake;
    return fake;
}

let store;
beforeEach(() => {
    setActivePinia(createPinia());
    store = useDayStore();
    store.date = "2026-12-07";
    store.metrics = [{ name: "Water", kind: "count", color: "#338ced", position: 0, value: 2 }];
});
afterEach(() => {
    globalThis.fetch = realFetch;
    store.hideToast();
});

test("a log shows the server's value and offers undo", async () => {
    const fake = answerWith(200, { metric: "Water", date: "2026-12-07", value: 3, before: 2 });
    await store.log("Water", "add", 1);
    expect(store.metrics[0].value).toBe(3);
    expect(store.toast).toEqual({ text: "Water is now 3", name: "Water", before: 2 });
    expect(JSON.parse(fake.mock.calls[0][1].body)).toEqual(
        { metric: "Water", date: "2026-12-07", mode: "add", value: 1 });
});

test("the guess shows before the answer", async () => {
    answerWith(200, { metric: "Water", date: "2026-12-07", value: 3, before: 2 });
    const pending = store.log("Water", "add", 1);
    expect(store.metrics[0].value).toBe(3);
    expect(store.saving.Water).toBe(true);
    await pending;
    expect(store.saving.Water).toBeUndefined();
});

test("a failure rolls back", async () => {
    answerWith(500, { error: "database is locked" });
    await store.log("Water", "add", 1);
    expect(store.metrics[0].value).toBe(2);
    expect(store.error).toBe("Couldn't save Water: database is locked");
    expect(store.toast).toBeNull();
});

test("undo sets the value from before", async () => {
    answerWith(200, { metric: "Water", date: "2026-12-07", value: 3, before: 2 });
    await store.log("Water", "add", 1);
    const fake = answerWith(200, { metric: "Water", date: "2026-12-07", value: 2, before: 3 });
    await store.undo();
    expect(JSON.parse(fake.mock.calls[0][1].body)).toMatchObject({ mode: "set", value: 2 });
    expect(store.metrics[0].value).toBe(2);
    expect(store.toast).toBeNull();
});
