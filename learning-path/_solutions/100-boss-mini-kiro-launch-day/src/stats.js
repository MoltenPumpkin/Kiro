// stats.js: numbers about a year of one metric.
// `days` is what GET /api/year answers: {"2026-01-03": 2, "2026-01-04": 5, ...}
import { addDays, isRealDay } from "./dates.js";

const round = (value, places) => Math.round(value * 10 ** places) / 10 ** places;

/** { total, daysLogged, bestStreak, average } */
export function yearStats(days) {
    for (const date of Object.keys(days)) {
        if (!isRealDay(date)) {
            throw new RangeError(`not a date: ${date}`);
        }
    }
    const logged = Object.keys(days)
        .filter((date) => typeof days[date] === "number" && days[date] > 0)
        .sort();
    const total = logged.reduce((sum, date) => sum + days[date], 0);

    let bestStreak = 0;
    let run = 0;
    let previous = null;
    for (const date of logged) {
        run = previous !== null && addDays(previous, 1) === date ? run + 1 : 1;
        bestStreak = Math.max(bestStreak, run);
        previous = date;
    }

    return {
        total: round(total, 2),
        daysLogged: logged.length,
        bestStreak,
        average: logged.length === 0 ? 0 : round(total / logged.length, 1),
    };
}
