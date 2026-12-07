// The step store, shared by every widget: steps walked today, and the goal.
import { defineStore } from "pinia";

export const useStepsStore = defineStore("steps", {
    state: () => ({ steps: 0, goal: 10000 }),

    getters: {
        /** How far to the goal, 0 to 100 (whole numbers). */
        percent: (state) => Math.min(100, Math.round((state.steps / state.goal) * 100)),
        /** Steps still to walk (never below 0). */
        remaining: (state) => Math.max(0, state.goal - state.steps),
    },

    actions: {
        /** Add some steps: a whole number above 0, else nothing happens. */
        add(amount) {
            if (Number.isInteger(amount) && amount > 0) {
                this.steps += amount;
            }
        },
        reset() {
            this.steps = 0;
        },
        /** A new goal: a whole number of at least 1000. Returns false if not. */
        setGoal(goal) {
            if (!Number.isInteger(goal) || goal < 1000) {
                return false;
            }
            this.goal = goal;
            return true;
        },
    },
});
