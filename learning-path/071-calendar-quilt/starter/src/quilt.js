// quilt.js: laying out a year as week columns.
// Dates are "YYYY-MM-DD" text; weekStart is 0 for Sunday, 1 for Monday.

export const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

/** The first day of the week that `text` is in. */
export function startOfWeek(text, weekStart = 0) {
    // TODO
}

/** The year as weeks: each an array of 7 dates, or null outside the year. */
export function weekColumns(year, weekStart = 0) {
    // TODO
    return [];
}

/** [{ text: "Jan", column: 1 }, ...]: each month over its 1st's week (from 1). */
export function monthLabels(year, weekStart = 0) {
    // TODO
    return [];
}
