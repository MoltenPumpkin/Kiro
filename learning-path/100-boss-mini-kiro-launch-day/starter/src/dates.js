// Dates as "YYYY-MM-DD" text, in local time (assignment 59).

const MONTHS = ["January", "February", "March", "April", "May", "June", "July",
    "August", "September", "October", "November", "December"];
const WEEKDAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];

const pad = (n) => String(n).padStart(2, "0");

/** A Date's local day as text; today if no Date is given. */
export function localDay(date = new Date()) {
    return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`;
}

function parts(text) {
    return text.split("-").map(Number);
}

/** True for "YYYY-MM-DD" text that names a real day. */
export function isRealDay(text) {
    if (typeof text !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(text)) return false;
    const [year, month, day] = parts(text);
    const date = new Date(year, month - 1, day);
    return date.getFullYear() === year && date.getMonth() === month - 1 && date.getDate() === day;
}

/** The day `n` days after `text` (n can be negative). */
export function addDays(text, n) {
    const [year, month, day] = parts(text);
    return localDay(new Date(year, month - 1, day + n));
}

/** "2026-12-07" -> "Monday 7 December 2026". */
export function niceDate(text) {
    const [year, month, day] = parts(text);
    const date = new Date(year, month - 1, day);
    return `${WEEKDAYS[date.getDay()]} ${day} ${MONTHS[month - 1]} ${year}`;
}
