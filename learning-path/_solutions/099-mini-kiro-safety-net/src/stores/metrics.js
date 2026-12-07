// The metrics store: the list of metrics, and changing it.
import { defineStore } from "pinia";

import { api } from "../api.js";

const address = (name) => `/api/metrics/${encodeURIComponent(name)}`;

export const useMetricsStore = defineStore("metrics", {
    state: () => ({
        metrics: [],          // [{ name, kind, color, position }]
        loaded: false,
        error: "",
    }),
    actions: {
        /** Run a request; on failure keep its message in `error` and return false. */
        async attempt(work) {
            this.error = "";
            try {
                await work();
                return true;
            } catch (error) {
                this.error = error.message;
                return false;
            }
        },
        async load() {
            await this.attempt(async () => {
                this.metrics = await api("GET", "/api/metrics");
            });
            this.loaded = true;
        },
        create(fields) {
            return this.attempt(async () => {
                this.metrics.push(await api("POST", "/api/metrics", fields));
            });
        },
        update(name, changes) {
            return this.attempt(async () => {
                const updated = await api("PATCH", address(name), changes);
                this.metrics = this.metrics.map((metric) => (metric.name === name ? updated : metric));
            });
        },
        /** Move a metric `step` places (-1 up, +1 down). */
        move(name, step) {
            const names = this.metrics.map((metric) => metric.name);
            const from = names.indexOf(name);
            const to = from + step;
            if (from < 0 || to < 0 || to >= names.length) return Promise.resolve(false);
            [names[from], names[to]] = [names[to], names[from]];
            return this.attempt(async () => {
                this.metrics = await api("POST", "/api/metrics/order", { names });
            });
        },
        remove(name) {
            return this.attempt(async () => {
                await api("DELETE", address(name));
                this.metrics = this.metrics.filter((metric) => metric.name !== name);
            });
        },
    },
});
