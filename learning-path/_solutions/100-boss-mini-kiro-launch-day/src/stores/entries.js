// The entries store: entries one by one, filtered, and deleting them.
import { defineStore } from "pinia";

import { api } from "../api.js";

/** "/api/entries?metric=Water&from=2026-12-01": only the filters that are set. */
export function entriesAddress({ metric = "", from = "", to = "" } = {}) {
    const query = new URLSearchParams();
    if (metric) query.set("metric", metric);
    if (from) query.set("from", from);
    if (to) query.set("to", to);
    const text = query.toString();
    return text ? `/api/entries?${text}` : "/api/entries";
}

export const useEntriesStore = defineStore("entries", {
    state: () => ({
        entries: [],          // [{ id, metric, date, value }], newest first
        loaded: false,
        error: "",
    }),
    actions: {
        async load(filters) {
            this.error = "";
            try {
                this.entries = await api("GET", entriesAddress(filters));
            } catch (error) {
                this.entries = [];
                this.error = error.message;
            }
            this.loaded = true;
        },
        async remove(id) {
            this.error = "";
            try {
                await api("DELETE", `/api/entries/${id}`);
                this.entries = this.entries.filter((entry) => entry.id !== id);
            } catch (error) {
                this.error = error.message;
            }
        },
    },
});
