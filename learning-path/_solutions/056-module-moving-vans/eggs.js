// eggs.js: egg maths. Each record: { hen, day, eggs }.

export function eggsPerHen(log) {
    return log.reduce((tally, record) => {
        tally[record.hen] = (tally[record.hen] ?? 0) + record.eggs;
        return tally;
    }, {});
}

export function daysLaid(log, hen) {
    const days = log.filter((record) => record.hen === hen && record.eggs > 0).map((record) => record.day);
    return [...new Set(days)].sort();
}

export function bestHen(log, days) {
    const totals = Object.entries(eggsPerHen(log.filter((record) => days.includes(record.day))));
    const ranked = totals
        .filter(([, eggs]) => eggs > 0)
        .sort(([nameA, eggsA], [nameB, eggsB]) => eggsB - eggsA || nameA.localeCompare(nameB));
    return ranked.length > 0 ? ranked[0][0] : null;
}
