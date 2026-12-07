// eggs.js: the farm's egg log. Each record: { hen, day, eggs }.

/** All the eggs in the log. */
export function totalEggs(log) {
    let total = 0;
    for (const record of log) {
        total += record.eggs;
    }
    return total;
}

/** Every hen's name, A-Z, each once. */
export function hens(log) {
    return [...new Set(log.map((record) => record.hen))].sort();
}

/** { hen: total eggs } for every hen in the log. */
export function eggsPerHen(log) {
    return log.reduce((tally, record) => {
        tally[record.hen] = (tally[record.hen] ?? 0) + record.eggs;
        return tally;
    }, {});
}

/** The days `hen` laid at least one egg: sorted, each once. */
export function daysLaid(log, hen) {
    const days = log.filter((record) => record.hen === hen && record.eggs > 0).map((record) => record.day);
    return [...new Set(days)].sort();
}

/** The hen's first record in the log, or null. */
export function firstRecord(log, hen) {
    return log.find((record) => record.hen === hen) ?? null;
}

/** The hen with the most eggs on `days`, or null. Ties: first A-Z. */
export function bestHen(log, days) {
    const totals = Object.entries(eggsPerHen(log.filter((record) => days.includes(record.day))));
    const ranked = totals
        .filter(([, eggs]) => eggs > 0)
        .sort(([nameA, eggsA], [nameB, eggsB]) => eggsB - eggsA || nameA.localeCompare(nameB));
    return ranked.length > 0 ? ranked[0][0] : null;
}
