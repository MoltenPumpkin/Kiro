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
    // TODO: reduce
}

/** The days `hen` laid at least one egg: sorted, each once. */
export function daysLaid(log, hen) {
    // TODO: filter, map, Set
}

/** The hen's first record in the log, or null. */
export function firstRecord(log, hen) {
    // TODO: find
}

/** The hen with the most eggs on `days` (an array of days), or null if
 *  nobody laid any then. On a tie, the name that comes first A-Z. */
export function bestHen(log, days) {
    // TODO
}
