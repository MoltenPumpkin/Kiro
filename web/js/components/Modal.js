/*
===============================================================================
 components/Modal.js  -  a popup window
===============================================================================

     <modal-window title="..." @close="..."> ...content... </modal-window>

 Dims the page behind it and closes on the × button, the Escape key or a
 click on the dimmed area. A "footer" slot holds the buttons along the
 bottom. Focus moves into the popup when it opens, for keyboard users.
===============================================================================
*/

import AppIcon from "./AppIcon.js";

export default {
    name: "ModalWindow",
    components: { AppIcon },
    props: {
        title: { type: String, default: "" },
        wide: { type: Boolean, default: false },
    },
    emits: ["close"],
    mounted() {
        this.onKey = (event) => {
            if (event.key === "Escape") {
                this.$emit("close");
            }
        };
        document.addEventListener("keydown", this.onKey);
        // Focus the first box to type in, or else the popup itself.
        const first = this.$refs.panel.querySelector("input, select, textarea");
        (first ?? this.$refs.panel).focus({ preventScroll: true });
    },
    unmounted() {
        document.removeEventListener("keydown", this.onKey);
    },
    template: `
        <div class="modal_backdrop" @mousedown.self="$emit('close')">
            <section ref="panel" class="modal" :class="{ wide }" role="dialog" aria-modal="true"
                     :aria-label="title" tabindex="-1">
                <header class="modal_header">
                    <slot name="title"><h2>{{ title }}</h2></slot>
                    <button class="icon_button" @click="$emit('close')" aria-label="Close">
                        <app-icon name="x" />
                    </button>
                </header>
                <div class="modal_body"><slot /></div>
                <footer v-if="$slots.footer" class="modal_footer"><slot name="footer" /></footer>
            </section>
        </div>
    `,
};
