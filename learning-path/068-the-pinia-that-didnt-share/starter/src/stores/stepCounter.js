// The first version of the step store, from before the widgets shared one.
import { defineStore } from "pinia";

export const useStepsStore = defineStore("step-counter", {
    state: () => ({ steps: 0, goal: 10000 }),

    getters: {
        percent: (state) => Math.min(100, Math.round((state.steps / state.goal) * 100)),
        remaining: (state) => Math.max(0, state.goal - state.steps),
    },

    actions: {
        add(amount) {
            if (Number.isInteger(amount) && amount > 0) {
                this.steps += amount;
            }
        },
        reset() {
            this.steps = 0;
        },
        setGoal(goal) {
            if (!Number.isInteger(goal) || goal < 1000) {
                return false;
            }
            this.goal = goal;
            return true;
        },
    },
});
