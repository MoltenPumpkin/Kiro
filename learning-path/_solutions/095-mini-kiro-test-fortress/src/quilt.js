// quilt.js: laying out a year as week columns.
// Dates are "YYYY-MM-DD" text; weekStart is 0 for Sunday, 1 for Monday.

export const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

const pad = (n) => String(n).padStart(2, "0");

/** A Date as "YYYY-MM-DD" in local time. */
function isoDate(date) {
    return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`;
}

/** "YYYY-MM-DD" as a local Date; RangeError if it isn't a real date. */
function parse(text) {
    if (typeof text !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(text)) {
        throw new RangeError(`not a date: ${text}`);
    }
    const [year, month, day] = text.split("-").map(Number);
    const date = new Date(year, month - 1, day);
    if (date.getMonth() !== month - 1 || date.getDate() !== day) {
        throw new RangeError(`not a date: ${text}`);
    }
    return date;
}

/** The first day of the week that `text` is in. */
export function startOfWeek(text, weekStart = 0) {
    const date = parse(text);
    date.setDate(date.getDate() - ((date.getDay() - weekStart + 7) % 7));
    return isoDate(date);
}

/** The year as weeks: each an array of 7 dates, or null outside the year. */
export function weekColumns(year, weekStart = 0) {
    if (!Number.isInteger(year) || year < 1000 || year > 9999) {
        throw new RangeError(`not a year: ${year}`);
    }
    const weeks = [];
    const day = parse(startOfWeek(`${year}-01-01`, weekStart));
    while (day.getFullYear() <= year) {
        const week = [];
        for (let i = 0; i < 7; i += 1) {
            week.push(day.getFullYear() === year ? isoDate(day) : null);
            day.setDate(day.getDate() + 1);
        }
        weeks.push(week);
    }
    return weeks;
}

/** [{ text: "Jan", column: 1 }, ...]: each month over its 1st's week (from 1). */
export function monthLabels(year, weekStart = 0) {
    return weekColumns(year, weekStart).flatMap((week, index) => {
        const first = week.find((date) => date !== null && date.endsWith("-01"));
        return first ? [{ text: MONTHS[Number(first.slice(5, 7)) - 1], column: index + 1 }] : [];
    });
}
