// The day store: every metric with its value on one date.
// TODO: state date, metrics, loaded, error; action load(date) -> GET /api/day?date=...
import { defineStore } from "pinia";

export const useDayStore = defineStore("day", {
    state: () => ({}),
    actions: {},
});
