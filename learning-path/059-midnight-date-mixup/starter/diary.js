// diary.js: the night-owl diary's date helpers.
// Days are "YYYY-MM-DD" text in LOCAL time: the day on the writer's calendar.

export const MONTHS = ["January", "February", "March", "April", "May", "June", "July",
    "August", "September", "October", "November", "December"];
export const WEEKDAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];

/** The local day of a moment (a Date, or text like "2026-12-07T23:30:00-08:00").
 *  Throws a RangeError if it isn't a moment. */
export function dayKey(when) {
    return new Date(when).toISOString().slice(0, 10);
}

/** "2026-12-07" as a Date at local midnight on that day. */
export function parseDay(text) {
    return new Date(text);
}

/** "2026-12-07" -> "December 2026". */
export function monthLabel(text) {
    const date = parseDay(text);
    return `${MONTHS[date.getMonth() + 1]} ${date.getFullYear()}`;
}

/** "2026-12-07" -> "Monday". */
export function weekdayName(text) {
    return WEEKDAYS[parseDay(text).getDay()];
}

/** The day `n` days after `text` (n can be negative). */
export function addDays(text, n) {
    const date = parseDay(text);
    date.setDate(date.getDate() + n);
    return dayKey(date);
}

/** Entries ({ at, text }) grouped by local day: { day: [text, ...] }. */
export function byDay(entries) {
    const days = {};
    for (const entry of entries) {
        const day = dayKey(entry.at);
        days[day] = [...(days[day] ?? []), entry.text];
    }
    return days;
}
