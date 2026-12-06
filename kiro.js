/*
===============================================================================
 kiro.js  -  the code behind Kiro's popup menus
===============================================================================

 Loaded by kiro_template.html. It makes these parts of the page work:

   Quick log     The colored boxes at the top. Clicking one adds 1 to that
                 metric for right now; the box and today's calendar cell
                 update on the spot, and a message with an Undo button pops
                 up. The pencil on a box opens today in the day menu.

   Day menu      Click a day cell -> a popup lists that day's entries for
                 that tracker. Each entry can be edited (time, value, notes)
                 and saved, or deleted. A new entry can be added at the bottom.

   Metrics menu  The "Metrics" button (or the "New metric" box) -> a popup
                 lists every metric with its icon, color and entry count.
                 Icons and colors can be changed, metrics can be deleted
                 (with all their entries), and new ones added with a name,
                 color and icon.

 How saving works: every change is sent to server.py with fetch(), which
 calls the matching function in app.py to update my_data.db. Quick logs
 update the page in place. The menus can change a lot at once, so after a
 menu that changed something is closed, the page reloads to show it.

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

/** Add a leading zero to single digits: 5 -> "05". */
function twoDigits(number) {
    return String(number).padStart(2, "0");
}

/** Today's date on this computer's clock, as "YYYY-MM-DD". */
function todayIso() {
    const now = new Date();
    return `${now.getFullYear()}-${twoDigits(now.getMonth() + 1)}-${twoDigits(now.getDate())}`;
}

/** The time right now, as "HH:MM" (24-hour). */
function nowTime() {
    const now = new Date();
    return `${twoDigits(now.getHours())}:${twoDigits(now.getMinutes())}`;
}

/** Show a number without a pointless ".0": 2 -> "2", 180.5 -> "180.5". */
function formatNumber(value) {
    return String(Number(value));
}

/** Turn "#ed1c24" into "237 28 36", the form the CSS --tracker-rgb uses. */
function hexToRgb(hex) {
    return [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16)).join(" ");
}

/*
 * Every icon's SVG markup, read from the JSON the template wrote into the
 * page (see icons.py). It arrives as [name, markup] pairs, in icons.py
 * order, and becomes { "check": "<path .../>", "star": ..., ... }.
 * Object.keys(ICONS) keeps that order, so every icon picker matches.
 */
const ICONS = Object.fromEntries(JSON.parse(document.getElementById("icon_data").textContent));

/**
 * Make an <svg> element for an icon name, for rows this file builds itself.
 * The markup comes from icons.py, our own code, so using innerHTML here is
 * safe; nothing typed on the page ever goes into it.
 */
function iconSvg(name) {
    const holder = document.createElement("span");
    holder.innerHTML =
        `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">${ICONS[name] || ICONS.check}</svg>`;
    return holder.firstElementChild;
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
// Toast: the small message bar at the bottom of the screen
// ----------------------------------------------------------------------------

const toast = document.getElementById("toast");
const toastText = document.getElementById("toast_text");
const toastUndo = document.getElementById("toast_undo");

let toastTimer = null;     // the countdown that hides the toast
let toastUndoAction = null;   // what the Undo button does right now

/**
 * Show a message for a few seconds. If `undoAction` is a function, an Undo
 * button is shown that runs it. kind "error" turns the message red.
 */
function showToast(message, undoAction = null, kind = "ok") {
    toastText.textContent = message;
    toast.className = "toast " + kind;
    toastUndoAction = undoAction;
    toastUndo.hidden = !undoAction;
    toast.hidden = false;

    // Restart the countdown, so a new message gets its full time on screen.
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { toast.hidden = true; }, 6000);
}

toastUndo.addEventListener("click", () => {
    const action = toastUndoAction;
    toastUndoAction = null;    // each Undo only works once
    toast.hidden = true;
    if (action) {
        action();
    }
});


// ----------------------------------------------------------------------------
// Quick log: the colored boxes at the top of the page
// ----------------------------------------------------------------------------

/**
 * Show a metric's new total for a day on the page, without reloading:
 * the box at the top (if the day is today) and the day's calendar cell.
 * `day` is the server's answer: { total, count }.
 */
function showDayTotal(tracker, date, day) {
    // CSS.escape makes a tracker name like "body fat" safe inside a selector.
    const name = CSS.escape(tracker);

    if (date === todayIso()) {
        const box = document.querySelector(`.quick_box[data-tracker="${name}"]`);
        if (box) {
            box.classList.toggle("done", day.count > 0);
            box.querySelector(".quick_today").textContent =
                day.count > 0 ? `Today · ${formatNumber(day.total)}` : "Not logged today";
        }
    }

    const cell = document.querySelector(`.cell[data-tracker="${name}"][data-date="${date}"]`);
    if (cell) {   // missing if the date isn't in the year being shown
        cell.classList.toggle("filled", day.total !== 0);
        cell.title = day.total !== 0 ? `${date}: ${formatNumber(day.total)}` : date;
    }
}

/** Play the box's short "pop" animation, so a click is clearly felt. */
function popBox(tracker) {
    const box = document.querySelector(`.quick_box[data-tracker="${CSS.escape(tracker)}"]`);
    if (!box) {
        return;
    }
    box.classList.remove("pop");
    void box.offsetWidth;          // forces the browser to restart the animation
    box.classList.add("pop");
}

/**
 * Log 1 for a metric, right now. The date and time are taken once and
 * kept, so Undo takes back exactly this click even if the minute changes.
 */
async function quickLog(tracker) {
    const date = todayIso();
    const time = nowTime();
    try {
        const day = await api("POST", "/api/quick_log", { tracker, date, time });
        showDayTotal(tracker, date, day);
        popBox(tracker);
        showToast(`Logged ${capitalize(tracker)} at ${time}`, () => undoQuickLog(tracker, date, time));
    } catch (error) {
        showToast(error.message, null, "error");
    }
}

/** Take back one quick log (the toast's Undo button). */
async function undoQuickLog(tracker, date, time) {
    try {
        const day = await api("POST", "/api/quick_log", { tracker, date, time, undo: true });
        showDayTotal(tracker, date, day);
        showToast(`Undid ${capitalize(tracker)} at ${time}`);
    } catch (error) {
        showToast(error.message, null, "error");
    }
}

// One listener handles every box: the big area logs, the pencil edits today.
document.addEventListener("click", (event) => {
    const logButton = event.target.closest(".quick_log");
    if (logButton) {
        quickLog(logButton.dataset.tracker);
        return;
    }
    const editButton = event.target.closest(".quick_edit");
    if (editButton) {
        openDay(editButton.dataset.tracker, todayIso());
    }
});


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
 * Build a grid of icon buttons, one per icon. `selected` is highlighted;
 * clicking an icon highlights it and calls onPick(name). Used for every
 * existing metric's icon picker (the new-metric picker is in the template).
 */
function iconGrid(selected, onPick) {
    const grid = el("div", { className: "icon_grid" });
    for (const name of Object.keys(ICONS)) {
        const button = el("button", {
            type: "button", title: name, ariaLabel: name,
            className: "icon_choice" + (name === selected ? " selected" : ""),
        }, [iconSvg(name)]);
        button.addEventListener("click", () => {
            grid.querySelectorAll(".selected").forEach((b) => b.classList.remove("selected"));
            button.classList.add("selected");
            onPick(name);
        });
        grid.append(button);
    }
    return grid;
}

/**
 * Build one row for an existing metric:
 *   [icon] [color] name   N entries   [Delete]
 * plus an icon grid under it, hidden until the icon button is clicked.
 */
function metricRow(tracker) {
    // The icon button shows the metric's icon in its color.
    const iconButton = el("button", {
        type: "button", className: "metric_preview small",
        title: "Change icon", ariaLabel: `Change ${tracker.name}'s icon`,
    }, [iconSvg(tracker.icon)]);
    iconButton.style.setProperty("--tracker-rgb", tracker.rgb);

    // The picker under the row. Picking saves straight away.
    const picker = iconGrid(tracker.icon, async (icon) => {
        try {
            await api("PUT", `/api/trackers/${encodeURIComponent(tracker.name)}`, { icon });
            somethingChanged = true;
            iconButton.replaceChildren(iconSvg(icon));
            showStatus(metricsStatus, `${capitalize(tracker.name)}'s icon changed.`);
        } catch (error) {
            showStatus(metricsStatus, error.message, "error");
        }
    });
    picker.hidden = true;
    iconButton.addEventListener("click", () => { picker.hidden = !picker.hidden; });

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
            iconButton.style.setProperty("--tracker-rgb", hexToRgb(color.value));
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

    const row = el("div", { className: "metric_row" }, [iconButton, color, name, count, deleteButton]);
    return el("div", { className: "metric_item" }, [row, picker]);
}

// Add: the form at the bottom of the metrics menu creates a new metric.
newMetricForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const name = newMetricForm.metric_name.value.trim().toLowerCase();
    try {
        await api("POST", "/api/trackers", {
            name,
            color: newMetricForm.color.value,
            icon: newMetricForm.icon.value,
        });
        somethingChanged = true;
        showStatus(metricsStatus, `${capitalize(name)} added.`);
        newMetricForm.metric_name.value = "";   // keep the color and icon, clear the name
        await loadMetrics();
    } catch (error) {
        showStatus(metricsStatus, error.message, "error");
    }
});

// The preview box next to the name: shows the picked icon in the picked color.
const newMetricPreview = document.getElementById("new_metric_preview");

/** Redraw the preview from the form's current color and icon. */
function updatePreview() {
    newMetricPreview.style.setProperty("--tracker-rgb", hexToRgb(newMetricForm.color.value));
    newMetricPreview.replaceChildren(iconSvg(newMetricForm.icon.value));
}

// "input" fires on every change of the color picker, so the preview follows live.
newMetricForm.color.addEventListener("input", updatePreview);

// Swatches: clicking one copies its color into the new-metric color box.
document.querySelectorAll(".swatch").forEach((swatch) => {
    swatch.addEventListener("click", () => {
        newMetricForm.color.value = swatch.dataset.color;
        updatePreview();
    });
});

// New-metric icon picker (drawn by the template): clicking an icon picks it.
const newIconGrid = document.getElementById("new_icon_grid");
newIconGrid.querySelectorAll(".icon_choice").forEach((button) => {
    button.addEventListener("click", () => {
        newIconGrid.querySelectorAll(".selected").forEach((b) => b.classList.remove("selected"));
        button.classList.add("selected");
        newMetricForm.icon.value = button.dataset.icon;   // the hidden input sent on submit
        updatePreview();
    });
});

document.getElementById("open_metrics").addEventListener("click", openMetrics);

// The "New metric" box at the end of the top row: open the menu and put the
// cursor straight in the name box.
document.getElementById("quick_add").addEventListener("click", async () => {
    await openMetrics();
    newMetricForm.metric_name.focus();
});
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
