/*
===============================================================================
 components/Toast.js  -  the message bar at the bottom of the screen
===============================================================================

 Shows state.toast (set with toast() in store.js): a short message, with an
 Undo button when the action can be taken back. role="status" makes screen
 readers announce it.
===============================================================================
*/

import { state } from "../store.js";

export default {
    name: "ToastBar",
    data() {
        return { state };
    },
    methods: {
        undo() {
            const action = state.toast?.undo;
            state.toast = null;           // each Undo works once
            action?.();
        },
    },
    template: `
        <div class="toast_area" role="status" aria-live="polite">
            <transition name="toast">
                <div v-if="state.toast" :key="state.toast.id" class="toast" :class="{ error: state.toast.error }">
                    <span>{{ state.toast.message }}</span>
                    <button v-if="state.toast.undo" class="button small" @click="undo">Undo</button>
                </div>
            </transition>
        </div>
    `,
};
