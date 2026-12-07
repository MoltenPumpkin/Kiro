// The day store: the metrics, and each one's value on the day showing.
// Only this file talks to the API.
import { defineStore } from "pinia";

import { api } from "../api.js";

export const useDayStore = defineStore("day", {
    state: () => ({
        metrics: [],      // [{ name, kind, aggregate }]
        values: {},       // metric name -> { value, entries } (from /api/day)
        loaded: false,
        error: "",
    }),

    actions: {
        /** Load every metric's value on `date`. */
        async load(date) {
            this.error = "";
            try {
                const metrics = await api("GET", "/api/metrics");
                const values = {};
                for (const metric of metrics) {
                    values[metric.name] = await api(
                        "GET", `/api/day?metric=${encodeURIComponent(metric.name)}&date=${date}`,
                    );
                }
                this.metrics = metrics;
                this.values = values;
            } catch (error) {
                this.error = error.message;
            }
            this.loaded = true;
        },

        /** Log one value ("add" or "set") and keep the server's answer. */
        async log(metric, date, mode, value) {
            this.error = "";
            try {
                this.values[metric] = await api("POST", "/api/log", { metric, date, mode, value });
            } catch (error) {
                this.error = error.message;
            }
        },
    },
});
