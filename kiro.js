/*
===============================================================================
 kiro.js  -  the code behind Kiro's popup menus
===============================================================================

 Loaded by kiro_template.html. It makes two menus work:

   Day menu      Click a day cell -> a popup lists that day's entries for
                 that tracker. Each entry can be edited (time, value, notes)
                 and saved, or deleted. A new entry can be added at the bottom.

   Metrics menu  The "Metrics" button -> a popup lists every metric with its
                 color and entry count. Colors can be changed, metrics can be
                 deleted (with all their entries), and new ones added.

 How saving works: every change is sent to server.py with fetch(), which
 calls the matching function in app.py to update my_data.db. The calendar
 itself is drawn by Python, so after a menu that changed something is
 closed, the page reloads to show the new data.

 None of this works if kiro.html is opened straight from disk: the page has
 to come from server.py (http://localhost:8000).
===============================================================================
*/


// ----------------------------------------------------------------------------
// Shared helpers
// ----------------------------------------------------------------------------

/**
 * Talk to server.py. Sends `body` (if given) as JSON and returns the JSON
 * answer. If the server answers with an error, this throws an Error holding
 * the server's message, so callers can show it.
 */
async function api(method, url, body) {
    const options = { method, headers: {} };
    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }

    const response = await fetch(url, options);
    if (!response.ok) {
        throw new Error(await response.text());
    }
    return response.json();
}

/**
 * Make an HTML element in one line:
 *   el("input", { name: "notes", value: "hi" })
 * `props` are set as properties on the element; `children` are added
 * inside it. Values are set as properties and text, never as HTML, so
 * anything typed into notes can't break the page.
 */
function el(tag, props = {}, children = []) {
    const element = document.createElement(tag);
    Object.assign(element, props);
    element.append(...children);
    return element;
}

/** Show a message under a menu. kind "error" turns it red. */
function showStatus(statusElement, message, kind = "ok") {
    statusElement.textContent = message;
    statusElement.className = "status " + kind;
}

/**
 * Turn a date like "2026-12-05" into "Saturday, December 5, 2026".
 * "T00:00" makes the browser read the date as local time; without it
 * the date can show up as the day before in some time zones.
 */
function prettyDate(isoDate) {
    return new Date(isoDate + "T00:00").toLocaleDateString(undefined, {
        weekday: "long", year: "numeric", month: "long", day: "numeric",
    });
}

/** Capitalize the first letter: "lift" -> "Lift". */
function capitalize(text) {
    return text.charAt(0).toUpperCase() + text.slice(1);
}

/*
 * Set to true whenever something is saved. When a menu closes, the page
 * reloads only if this is true, so just looking doesn't cause a reload.
 */
let somethingChanged = false;

/** Reload the page if anything was saved while a menu was open. */
function reloadIfChanged() {
    if (somethingChanged) {
        location.reload();
    }
}


// ----------------------------------------------------------------------------
// Day menu
// ----------------------------------------------------------------------------

const dayDialog = document.getElementById("day_dialog");
const dayTitle = document.getElementById("day_title");
const dayEntries = document.getElementById("day_entries");
const dayStatus = document.getElementById("day_status");
const newEntryForm = document.getElementById("new_entry_form");

// The tracker and date the day menu is showing right now.
let currentDay = { tracker: null, date: null };

/**
 * Open the day menu for one tracker on one date. Called when a day cell
 * is clicked.
 */
async function openDay(tracker, date) {
    currentDay = { tracker, date };
    dayTitle.textContent = `${capitalize(tracker)} · ${prettyDate(date)}`;
    showStatus(dayStatus, "");
    newEntryForm.reset();          // clear what was typed last time
    dayDialog.showModal();         // show the popup, dim the page behind it
    newEntryForm.time.focus();     // put the cursor in the new entry's time box
    await loadDayEntries();
}

/** Ask the server for this day's entries and draw one row for each. */
async function loadDayEntries() {
    const { tracker, date } = currentDay;
    const query = new URLSearchParams({ tracker, date });

    let entries;
    try {
        entries = await api("GET", "/api/entries?" + query);
    } catch (error) {
        showStatus(dayStatus, error.message, "error");
        return;
    }

    if (entries.length === 0) {
        dayEntries.replaceChildren(el("p", { className: "muted", textContent: "No entries yet." }));
    } else {
        dayEntries.replaceChildren(...entries.map(entryRow));
    }
}

/**
 * Build one editable row for an existing entry:
 *   [time] [value] [notes] [Save] [Delete]
 */
function entryRow(entry) {
    const time = el("input", { type: "time", value: entry.time, ariaLabel: "Time" });
    const value = el("input", {
        type: "number", step: "any", ariaLabel: "Value",
        value: entry.value === null ? "" : entry.value,
    });
    const notes = el("input", { value: entry.notes || "", placeholder: "notes", ariaLabel: "Notes" });

    const saveButton = el("button", { type: "button", className: "button primary", textContent: "Save" });
    const deleteButton = el("button", { type: "button", className: "button danger", textContent: "Delete" });

    // Save: send the edited values to the server.
    saveButton.addEventListener("click", async () => {
        try {
            await api("PUT", `/api/entries/${entry.id}`, {
                time: time.value,
                value: value.value,
                notes: notes.value,
            });
            somethingChanged = true;
            showStatus(dayStatus, "Saved.");
            await loadDayEntries();   // redraw, in case the time order changed
        } catch (error) {
            showStatus(dayStatus, error.message, "error");
        }
    });

    // Delete: ask first, then remove the entry.
    deleteButton.addEventListener("click", async () => {
        const label = entry.time ? `the ${entry.time} entry` : "this entry";
        if (!confirm(`Delete ${label}?`)) {
            return;
        }
        try {
            await api("DELETE", `/api/entries/${entry.id}`);
            somethingChanged = true;
            showStatus(dayStatus, "Deleted.");
            await loadDayEntries();
        } catch (error) {
            showStatus(dayStatus, error.message, "error");
        }
    });

    // The buttons share the last grid column, so they go in one wrapper.
    const buttons = el("span", { className: "row_buttons" }, [saveButton, deleteButton]);
    return el("div", { className: "entry_row" }, [time, value, notes, buttons]);
}

// Add: the form at the bottom of the day menu creates a new entry.
newEntryForm.addEventListener("submit", async (event) => {
    event.preventDefault();   // stop the browser's normal form submit (a page load)
    try {
        await api("POST", "/api/entries", {
            tracker: currentDay.tracker,
            date: currentDay.date,
            time: newEntryForm.time.value,
            value: newEntryForm.value.value,
            notes: newEntryForm.notes.value,
        });
        somethingChanged = true;
        showStatus(dayStatus, "Added.");
        newEntryForm.reset();
        await loadDayEntries();
    } catch (error) {
        showStatus(dayStatus, error.message, "error");
    }
});

// Clicking any day cell opens the day menu. One listener on the whole page
// handles every cell, instead of one listener per cell.
document.addEventListener("click", (event) => {
    const cell = event.target.closest(".cell");
    if (cell) {
        openDay(cell.dataset.tracker, cell.dataset.date);
    }
});

// "close" fires however the menu was closed: the × button, the Escape key,
// or a click outside it (below).
dayDialog.addEventListener("close", reloadIfChanged);


// ----------------------------------------------------------------------------
// Metrics menu
// ----------------------------------------------------------------------------

const metricsDialog = document.getElementById("metrics_dialog");
const metricList = document.getElementById("metric_list");
const metricsStatus = document.getElementById("metrics_status");
const newMetricForm = document.getElementById("new_metric_form");

/** Open the metrics menu. Called by the "Metrics" button. */
async function openMetrics() {
    showStatus(metricsStatus, "");
    metricsDialog.showModal();
    await loadMetrics();
}

/** Ask the server for every metric and draw one row for each. */
async function loadMetrics() {
    let trackers;
    try {
        trackers = await api("GET", "/api/trackers");
    } catch (error) {
        showStatus(metricsStatus, error.message, "error");
        return;
    }

    if (trackers.length === 0) {
        metricList.replaceChildren(el("p", { className: "muted", textContent: "No metrics yet." }));
    } else {
        metricList.replaceChildren(...trackers.map(metricRow));
    }
}

/**
 * Build one row for an existing metric:
 *   [color] name   N entries   [Delete]
 */
function metricRow(tracker) {
    const color = el("input", { type: "color", value: tracker.color, ariaLabel: "Color" });
    const name = el("span", { className: "metric_name", textContent: capitalize(tracker.name) });
    const count = el("span", {
        className: "muted",
        textContent: `${tracker.entries} ${tracker.entries === 1 ? "entry" : "entries"}`,
    });
    const deleteButton = el("button", { type: "button", className: "button danger", textContent: "Delete" });

    // Recolor: "change" fires once the color picker is closed, so this saves
    // once instead of on every tiny drag of the picker.
    color.addEventListener("change", async () => {
        try {
            await api("PUT", `/api/trackers/${encodeURIComponent(tracker.name)}`, { color: color.value });
            somethingChanged = true;
            showStatus(metricsStatus, `${capitalize(tracker.name)} recolored.`);
        } catch (error) {
            showStatus(metricsStatus, error.message, "error");
        }
    });

    // Delete: removes the metric AND every entry in it, so ask clearly first.
    deleteButton.addEventListener("click", async () => {
        const question = tracker.entries > 0
            ? `Delete "${tracker.name}" and all ${tracker.entries} of its entries? This can't be undone.`
            : `Delete "${tracker.name}"?`;
        if (!confirm(question)) {
            return;
        }
        try {
            await api("DELETE", `/api/trackers/${encodeURIComponent(tracker.name)}`);
            somethingChanged = true;
            showStatus(metricsStatus, `${capitalize(tracker.name)} deleted.`);
            await loadMetrics();
        } catch (error) {
            showStatus(metricsStatus, error.message, "error");
        }
    });

    return el("div", { className: "metric_row" }, [color, name, count, deleteButton]);
}

// Add: the form at the bottom of the metrics menu creates a new metric.
newMetricForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const name = newMetricForm.metric_name.value.trim().toLowerCase();
    try {
        await api("POST", "/api/trackers", { name, color: newMetricForm.color.value });
        somethingChanged = true;
        showStatus(metricsStatus, `${capitalize(name)} added.`);
        newMetricForm.metric_name.value = "";   // keep the color, clear the name
        await loadMetrics();
    } catch (error) {
        showStatus(metricsStatus, error.message, "error");
    }
});

// Swatches: clicking one copies its color into the new-metric color box.
document.querySelectorAll(".swatch").forEach((swatch) => {
    swatch.addEventListener("click", () => {
        newMetricForm.color.value = swatch.dataset.color;
    });
});

document.getElementById("open_metrics").addEventListener("click", openMetrics);
metricsDialog.addEventListener("close", reloadIfChanged);


// ----------------------------------------------------------------------------
// Both menus: close when the dimmed area outside the popup is clicked.
// A click on the dim backdrop is reported as a click on the <dialog> itself,
// but so is a click on the dialog's own padding, so we also check that the
// click landed outside the dialog's box.
// ----------------------------------------------------------------------------

for (const dialog of [dayDialog, metricsDialog]) {
    dialog.addEventListener("click", (event) => {
        if (event.target !== dialog) {
            return;   // clicked something inside the menu
        }
        const box = dialog.getBoundingClientRect();
        const outside = event.clientX < box.left || event.clientX > box.right ||
                        event.clientY < box.top || event.clientY > box.bottom;
        if (outside) {
            dialog.close();
        }
    });
}
