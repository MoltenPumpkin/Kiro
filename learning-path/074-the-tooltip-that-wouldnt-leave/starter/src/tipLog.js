// tipLog.js: counts every time a tooltip is shown (for the counter on the page).
import { ref } from "vue";

export const shown = ref([]);

export function logShown(text) {
    shown.value.push(text);
}
