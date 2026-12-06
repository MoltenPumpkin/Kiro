/*
===============================================================================
 web/js/store.js  -  state shared by the whole page
===============================================================================

 One reactive object, `state`, that every view and component can read.
 Vue re-draws whatever uses a value when it changes. It holds:

   trackers      every metric (from GET /api/trackers), in page order
   today         today's date; updated each minute so the page rolls over
                 at midnight even if it stays open
   version       goes up by one after any save. Views watch it and reload
                 their data, so a change made anywhere shows everywhere.
   dayEditor     {tracker, date} while the day popup is open, else null
   metricEditor  {tracker} (null tracker = new metric) while open, else null
   toast         the message at the bottom of the screen, or null

 The functions below are the only ways to change it.
===============================================================================
*/

import { reactive } from "./vue.js";
import { api } from "./api.js";
import { todayIso } from "./util.js";

export const state = reactive({
    trackers: [],
    loaded: false,
    today: todayIso(),
    version: 0,
    dayEditor: null,
    metricEditor: null,
    toast: null,
});

// Keep "today" right if the page is left open past midnight.
setInterval(() => {
    const now = todayIso();
    if (now !== state.today) {
        state.today = now;
    }
}, 60 * 1000);


/** Fetch the metrics again (after creating, editing or deleting one). */
export async function loadTrackers() {
    state.trackers = await api("GET", "/api/trackers");
    state.loaded = true;
}

/** Tell every view that data changed, so they reload. */
export function dataChanged() {
    state.version += 1;
}

/** Find a metric by name. */
export function trackerByName(name) {
    return state.trackers.find((tracker) => tracker.name === name);
}


// ---- Popups -------------------------------------------------------------------

/** Open the day popup for one metric on one date. */
export function openDay(tracker, date) {
    state.dayEditor = { tracker, date };
}

/** Open the metric editor: pass a metric to edit it, or nothing for a new one. */
export function openMetric(tracker = null) {
    state.metricEditor = { tracker };
}


// ---- Toast --------------------------------------------------------------------

let toastTimer = null;

/**
 * Show a short message at the bottom of the screen for a few seconds.
 * options.undo: a function; adds an Undo button that runs it.
 * options.error: true for a red error message.
 */
export function toast(message, options = {}) {
    state.toast = { message, undo: options.undo ?? null, error: Boolean(options.error), id: Date.now() };
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { state.toast = null; }, options.error ? 8000 : 5000);
}

/** Show an error from a failed request. */
export function toastError(error) {
    toast(error.message || String(error), { error: true });
}
