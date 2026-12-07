/*
===============================================================================
 web/js/util.js  -  small shared helpers: dates, numbers, metric kinds, color
===============================================================================

 Dates are passed around as 'YYYY-MM-DD' text everywhere (like the
 database), and only turned into Date objects for arithmetic. Dates are
 built from parts in local time, never parsed from text, because
 new Date("2026-12-06") means midnight UTC, which is the day before in the
 Americas.
===============================================================================
*/

// ---- Settings ---------------------------------------------------------------

/** First day of the week in calendars: 0 = Sunday, 1 = Monday. */
export const WEEK_START = 0;

/**
 * Preset metric colors. These eight, in this order, passed a colorblind
 * safety check (every neighbor stays distinguishable) against the app's
 * dark cards, so new metrics take them in order.
 */
export const PRESET_COLORS = [
    "#338ced", "#e76624", "#00a888", "#d28e05", "#e24d8b", "#0aac23", "#9887ef", "#eb6263",
];

/** The three kinds of metric, as the Metrics editor explains them. */
export const KINDS = [
    { id: "boolean", label: "Yes / No", icon: "check", hint: "Tap when it happens. Days left empty are a no." },
    { id: "count", label: "Count", icon: "plus", hint: "Taps that add up. Workouts, glasses." },
    { id: "number", label: "Number", icon: "hash", hint: "A measurement. Weight, sleep hours." },
];

/** How a day's entries combine into one value (store.py AGGREGATES). */
export const AGGREGATES = {
    sum: "Add them up",
    avg: "Average",
    max: "Highest",
    min: "Lowest",
    last: "Latest",
    count: "Number of entries",
};


/** The usual way each kind combines a day's entries (store.py DEFAULT_AGGREGATE). */
export const DEFAULT_AGGREGATE = { boolean: "max", count: "sum", number: "avg" };


// ---- Dates ------------------------------------------------------------------

/** Add a leading zero: 5 -> "05". */
function two(number) {
    return String(number).padStart(2, "0");
}

/** A Date -> 'YYYY-MM-DD' in local time. */
export function isoDate(date) {
    return `${date.getFullYear()}-${two(date.getMonth() + 1)}-${two(date.getDate())}`;
}

/** 'YYYY-MM-DD' -> a Date at local midnight. */
export function parseIso(text) {
    const [year, month, day] = text.split("-").map(Number);
    return new Date(year, month - 1, day);
}

/** Today's date on this computer's clock. */
export function todayIso() {
    return isoDate(new Date());
}

/** The time now as 'HH:MM:SS'. */
export function nowTime() {
    const now = new Date();
    return `${two(now.getHours())}:${two(now.getMinutes())}:${two(now.getSeconds())}`;
}

/**
 * A stored time as people read it, in their own style:
 * '08:30' -> "8:30 AM" (or "08:30" where 24-hour time is usual), '' -> "All day".
 * Seconds are left off; quick-logged entries have them, but nobody needs them.
 */
export function formatTime(text) {
    if (!text) {
        return "All day";
    }
    const [hours, minutes] = text.split(":").map(Number);
    return new Date(2000, 0, 1, hours, minutes).toLocaleTimeString([], { hour: "numeric", minute: "2-digit" });
}

/**
 * Several values of one day combined the way a metric's "aggregate" setting
 * says (the same rules as store.py aggregate): combine([2, 3], "sum") -> 5.
 */
export function combine(values, how) {
    if (how === "count") return values.length;
    values = values.filter((value) => value !== null && value !== undefined);
    if (!values.length) return null;
    switch (how) {
        case "avg": return values.reduce((a, b) => a + b, 0) / values.length;
        case "max": return Math.max(...values);
        case "min": return Math.min(...values);
        case "last": return values[values.length - 1];
        default: return values.reduce((a, b) => a + b, 0);
    }
}

/** Move a date by a number of days: addDays('2026-12-31', 1) -> '2027-01-01'. */
export function addDays(text, days) {
    const date = parseIso(text);
    date.setDate(date.getDate() + days);
    return isoDate(date);
}

/** Whole days from one date to another. */
export function daysBetween(from, to) {
    return Math.round((parseIso(to) - parseIso(from)) / 86400000);
}

/** 'YYYY-MM-DD' in words. style: "long" (Sunday, December 6, 2026), "medium", "short". */
export function formatDate(text, style = "medium") {
    const options = {
        long: { weekday: "long", month: "long", day: "numeric", year: "numeric" },
        medium: { weekday: "short", month: "short", day: "numeric" },
        short: { month: "short", day: "numeric" },
        year: { month: "short", day: "numeric", year: "numeric" },
    }[style];
    return parseIso(text).toLocaleDateString(undefined, options);
}

/** "Today", "Yesterday", "Tomorrow", or the date in words. */
export function relativeDay(text, today = todayIso()) {
    const names = { 0: "Today", "-1": "Yesterday", 1: "Tomorrow" };
    return names[daysBetween(today, text)] ?? formatDate(text, "medium");
}


// ---- Numbers and values -----------------------------------------------------

/** 1234.5 -> "1,234.5"; keeps up to `digits` decimals, no trailing zeros. */
export function formatNumber(value, digits = 2) {
    if (value === null || value === undefined) {
        return "–";
    }
    return Number(value).toLocaleString(undefined, { maximumFractionDigits: digits });
}

/** A short form for small calendar cells: 1234 -> "1.2k". */
export function compactNumber(value) {
    if (Math.abs(value) >= 10000) {
        return Number(value).toLocaleString(undefined, { notation: "compact", maximumFractionDigits: 1 });
    }
    return formatNumber(value, Math.abs(value) >= 100 ? 0 : 1);
}

/**
 * A metric's value in words: "Yes", "3 glasses", "80.5 kg".
 * A yes/no metric is "No" on any day without a "yes", logged or not.
 */
export function formatValue(value, tracker, digits = 2) {
    if (tracker.kind === "boolean") {
        return value > 0 ? "Yes" : "No";
    }
    if (value === null || value === undefined) {
        return "–";
    }
    return tracker.unit ? `${formatNumber(value, digits)} ${tracker.unit}` : formatNumber(value, digits);
}

/** Whether a day's value counts as "done" (same rule as store.is_done). */
export function isDone(kind, value) {
    if (value === null || value === undefined) {
        return false;
    }
    return kind === "number" ? true : value !== 0;
}


// ---- Colors and heat --------------------------------------------------------

/** '#ed1c24' -> '237 28 36', for CSS: rgb(var(--rgb) / 50%). */
export function hexToRgb(hex) {
    return [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16)).join(" ");
}

/** The first preset color no metric uses yet (or the first, if all are taken). */
export function nextColor(trackers) {
    const used = new Set(trackers.map((tracker) => tracker.color.toLowerCase()));
    return PRESET_COLORS.find((color) => !used.has(color)) ?? PRESET_COLORS[0];
}

/**
 * Work out how to shade a metric's days (heat levels), from the values
 * being shown. Returns a function: value -> level 0 (nothing) to 4 (most).
 *
 *   Yes/no metrics, and metrics set to "color by presence": every done
 *   day is full color.
 *   Totals (sum, count): compared with the daily goal, or else with a
 *   high day (the 90th percentile), so one huge day doesn't wash out the
 *   rest.
 *   Measurements (average, min, max, latest): spread from the lowest to
 *   the highest value shown, so weight 80 vs 82 still shows a difference.
 */
export function heatScale(tracker, values) {
    const settings = tracker.settings;
    if (tracker.kind === "boolean" || settings.color_by === "presence") {
        return (value) => (isDone(tracker.kind, value) ? 4 : 0);
    }

    const numbers = values.filter((value) => value !== null && value !== undefined).sort((a, b) => a - b);
    if (["sum", "count"].includes(settings.aggregate)) {
        const positive = numbers.filter((value) => value > 0);
        const high = settings.goal || positive[Math.floor((positive.length - 1) * 0.9)] || 1;
        return (value) => (value > 0 ? Math.min(4, Math.max(1, Math.ceil((4 * value) / high))) : 0);
    }

    const low = numbers[0];
    const top = numbers[numbers.length - 1];
    return (value) => {
        if (value === null || value === undefined) {
            return 0;
        }
        if (top === low) {
            return 4;
        }
        return 1 + Math.round((3 * (value - low)) / (top - low));
    };
}
