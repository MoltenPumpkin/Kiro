// The day store: every metric with its value on one date.
import { defineStore } from "pinia";

import { api } from "../api.js";

export const useDayStore = defineStore("day", {
    state: () => ({
        date: null,
        metrics: [],          // [{ name, kind, color, position, value }]
        loaded: false,
        error: "",
    }),
    actions: {
        async load(date) {
            this.date = date;
            this.error = "";
            try {
                this.metrics = await api("GET", `/api/day?date=${date}`);
            } catch (error) {
                this.error = error.message;
            }
            this.loaded = true;
        },
    },
});
