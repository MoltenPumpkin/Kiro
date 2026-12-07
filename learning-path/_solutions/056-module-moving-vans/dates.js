// dates.js: date maths on "YYYY-MM-DD" text.

const PATTERN = /^\d{4}-\d{2}-\d{2}$/;

/** Every day from `from` to `to`, both included, as "YYYY-MM-DD" text. */
export function daysBetween(from, to) {
    if (!PATTERN.test(from) || !PATTERN.test(to)) {
        throw new RangeError("dates look like 2026-12-01");
    }
    const days = [];
    const day = new Date(`${from}T00:00:00Z`);
    const last = new Date(`${to}T00:00:00Z`);
    if (Number.isNaN(day.getTime()) || Number.isNaN(last.getTime())) {
        throw new RangeError("dates look like 2026-12-01");
    }
    while (day <= last) {
        days.push(day.toISOString().slice(0, 10));
        day.setUTCDate(day.getUTCDate() + 1);
    }
    return days;
}
