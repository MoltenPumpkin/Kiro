/*
===============================================================================
 components/AppIcon.js  -  <app-icon name="dumbbell">
===============================================================================

 Draws one icon from icons.js. It takes the text color of whatever it's in
 (styles.css: .icon). Unknown names show the check mark, so a removed icon
 never breaks the page. aria-hidden hides the drawing from screen readers;
 the text next to an icon says what it means.

 v-html inserts the icon's markup as-is. That's safe because it only ever
 comes from icons.js, never from anything typed on the page.
===============================================================================
*/

import { ICONS } from "../icons.js";

export default {
    name: "AppIcon",
    props: {
        name: { type: String, required: true },
        size: { type: Number, default: 20 },
    },
    computed: {
        markup() {
            return ICONS[this.name] ?? ICONS.check;
        },
    },
    template: `
        <svg class="icon" viewBox="0 0 24 24" aria-hidden="true"
             :width="size" :height="size" v-html="markup"></svg>
    `,
};
