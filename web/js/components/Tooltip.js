/*
===============================================================================
 components/Tooltip.js  -  hover labels for anything with data-tip
===============================================================================

 Any element with a data-tip="text" attribute shows that text in a small
 label when the mouse is over it, or when it's focused with the keyboard.
 One tooltip serves the whole page: it listens on the document instead of
 every calendar cell having its own (a year of cells is a lot of them).
 A second line can be added with a "|": data-tip="Dec 5|3 glasses".
===============================================================================
*/

/** How often (ms) a showing tooltip checks that its element is still there. */
const CHECK_EVERY = 200;

export default {
    name: "HoverTip",
    data() {
        return { lines: [], x: 0, y: 0, below: false, visible: false };
    },
    mounted() {
        // The element the tooltip belongs to right now (or null).
        this.target = null;

        this.show = (event) => {
            const target = event.target.closest?.("[data-tip]");
            if (!target) {
                // Over something without a tooltip: hide any old one.
                if (event.type === "mouseover") this.hide();
                return;
            }
            // Focus from a mouse click isn't a reason to show a label: only
            // keyboard focus (Tab) is, which is what :focus-visible means.
            if (event.type === "focusin" && !target.matches(":focus-visible")) {
                return;
            }
            const box = target.getBoundingClientRect();
            this.target = target;
            this.lines = target.dataset.tip.split("|");
            // Centered above the element; flipped below it near the top edge.
            this.x = box.left + box.width / 2;
            this.y = box.top < 60 ? box.bottom + 8 : box.top - 8;
            this.below = box.top < 60;
            this.visible = true;
        };
        this.hide = () => {
            this.target = null;
            this.visible = false;
        };
        this.leave = (event) => {
            if (event.target.closest?.("[data-tip]") === this.target) this.hide();
        };

        /*
         The browser never says "the mouse left" when the element under it is
         removed (a popup closing, a list redrawing), which used to leave the
         tooltip stuck on screen. So while one shows, check every so often
         that its element still exists and is still hovered or focused.
        */
        this.timer = setInterval(() => {
            const target = this.target;
            if (!this.visible || !target) return;
            const stillThere = target.isConnected
                && (target.matches(":hover") || target.matches(":focus-visible"));
            if (!stillThere) this.hide();
        }, CHECK_EVERY);

        // Event name -> what it does. Clicking, typing, scrolling or leaving
        // the window always hides the tooltip.
        this.listeners = {
            mouseover: this.show,
            focusin: this.show,
            mouseout: this.leave,
            focusout: this.leave,
            pointerdown: this.hide,
            keydown: this.hide,
            scroll: this.hide,
        };
        for (const [name, handler] of Object.entries(this.listeners)) {
            document.addEventListener(name, handler, true);
        }
        window.addEventListener("blur", this.hide);
    },
    unmounted() {
        clearInterval(this.timer);
        for (const [name, handler] of Object.entries(this.listeners)) {
            document.removeEventListener(name, handler, true);
        }
        window.removeEventListener("blur", this.hide);
    },
    template: `
        <div v-show="visible" class="tooltip" :class="{ below }" role="tooltip"
             :style="{ left: x + 'px', top: y + 'px' }">
            <strong>{{ lines[0] }}</strong>
            <span v-for="line in lines.slice(1)">{{ line }}</span>
        </div>
    `,
};
