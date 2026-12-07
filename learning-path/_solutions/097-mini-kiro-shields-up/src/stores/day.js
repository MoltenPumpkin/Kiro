// The day store: every metric with its value on one date, and logging to it.
//
// Logging is optimistic: the page shows the new value at once, then the
// server's answer replaces it. If the server says no, the old value comes
// back and `error` says why. A toast offers Undo for a few seconds.
import { defineStore } from "pinia";

import { api } from "../api.js";
import { shownValue } from "../format.js";

export const TOAST_TIME = 5000;     // ms the toast stays up
let toastTimer = null;

export const useDayStore = defineStore("day", {
    state: () => ({
        date: null,
        metrics: [],          // [{ name, kind, color, position, value }]
        loaded: false,
        error: "",
        saving: {},           // { Water: true } while a request is on its way
        toast: null,          // { text, name, before }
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

        /** Log a value: "add" adds to a count, "set" replaces (null clears). */
        async log(name, mode, value, { undoable = true } = {}) {
            const metric = this.metrics.find((item) => item.name === name);
            if (!metric) return;
            const old = metric.value;
            metric.value = mode === "add" ? (old ?? 0) + value : value;     // the guess
            this.saving[name] = true;
            this.error = "";
            try {
                const answer = await api("POST", "/api/log", { metric: name, date: this.date, mode, value });
                metric.value = answer.value;                                // the truth
                if (undoable) {
                    this.showToast({
                        text: `${name} is now ${shownValue(metric.kind, answer.value)}`,
                        name,
                        before: answer.before,
                    });
                }
            } catch (error) {
                metric.value = old;                                         // roll back
                this.error = `Couldn't save ${name}: ${error.message}`;
            } finally {
                delete this.saving[name];
            }
        },

        /** Put the value from before the last change back. */
        async undo() {
            const toast = this.toast;
            if (!toast) return;
            this.hideToast();
            await this.log(toast.name, "set", toast.before, { undoable: false });
        },

        showToast(toast) {
            clearTimeout(toastTimer);
            this.toast = toast;
            toastTimer = setTimeout(() => this.hideToast(), TOAST_TIME);
        },

        hideToast() {
            clearTimeout(toastTimer);
            this.toast = null;
        },
    },
});
