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

export default {
    name: "HoverTip",
    data() {
        return { lines: [], x: 0, y: 0, below: false, visible: false };
    },
    mounted() {
        this.show = (event) => {
            const target = event.target.closest?.("[data-tip]");
            if (!target) {
                return;
            }
            const box = target.getBoundingClientRect();
            this.lines = target.dataset.tip.split("|");
            // Centered above the element; flipped below it near the top edge.
            this.x = box.left + box.width / 2;
            this.y = box.top < 60 ? box.bottom + 8 : box.top - 8;
            this.below = box.top < 60;
            this.visible = true;
        };
        this.hide = (event) => {
            if (event.target.closest?.("[data-tip]")) {
                this.visible = false;
            }
        };
        document.addEventListener("mouseover", this.show);
        document.addEventListener("focusin", this.show);
        document.addEventListener("mouseout", this.hide);
        document.addEventListener("focusout", this.hide);
        document.addEventListener("scroll", () => { this.visible = false; }, true);
    },
    unmounted() {
        document.removeEventListener("mouseover", this.show);
        document.removeEventListener("focusin", this.show);
        document.removeEventListener("mouseout", this.hide);
        document.removeEventListener("focusout", this.hide);
    },
    template: `
        <div v-show="visible" class="tooltip" :class="{ below }" role="tooltip"
             :style="{ left: x + 'px', top: y + 'px' }">
            <strong>{{ lines[0] }}</strong>
            <span v-for="line in lines.slice(1)">{{ line }}</span>
        </div>
    `,
};
