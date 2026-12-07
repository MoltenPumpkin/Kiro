// app.js: the farm report.
//
//   node app.js totals              eggs per hen
//   node app.js hen NAME            the days one hen laid
//   node app.js best FROM TO        the best hen between two dates

const LOG = [
    { hen: "Henrietta", day: "2026-12-01", eggs: 2 },
    { hen: "Clucky", day: "2026-12-01", eggs: 1 },
    { hen: "Dot", day: "2026-12-01", eggs: 1 },
    { hen: "Henrietta", day: "2026-12-02", eggs: 0 },
    { hen: "Clucky", day: "2026-12-02", eggs: 2 },
    { hen: "Henrietta", day: "2026-12-03", eggs: 3 },
    { hen: "Clucky", day: "2026-12-03", eggs: 1 },
    { hen: "Dot", day: "2026-12-03", eggs: 1 },
];

function eggsPerHen(log) {
    return log.reduce((tally, record) => {
        tally[record.hen] = (tally[record.hen] ?? 0) + record.eggs;
        return tally;
    }, {});
}

function daysLaid(log, hen) {
    const days = log.filter((record) => record.hen === hen && record.eggs > 0).map((record) => record.day);
    return [...new Set(days)].sort();
}

function bestHen(log, days) {
    const totals = Object.entries(eggsPerHen(log.filter((record) => days.includes(record.day))));
    const ranked = totals
        .filter(([, eggs]) => eggs > 0)
        .sort(([nameA, eggsA], [nameB, eggsB]) => eggsB - eggsA || nameA.localeCompare(nameB));
    return ranked.length > 0 ? ranked[0][0] : null;
}

function daysBetween(from, to) {
    // Every day from `from` to `to`, both included, as "YYYY-MM-DD" text.
    const pattern = /^\d{4}-\d{2}-\d{2}$/;
    if (!pattern.test(from) || !pattern.test(to)) {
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

function formatTotals(log) {
    return Object.entries(eggsPerHen(log))
        .map(([hen, eggs]) => `${hen.padEnd(10)} ${String(eggs).padStart(3)} eggs`)
        .join("\n");
}

function formatHen(log, hen) {
    const days = daysLaid(log, hen);
    return days.length > 0 ? `${hen} laid on: ${days.join(", ")}` : `${hen} hasn't laid yet.`;
}

function formatBest(log, from, to, days) {
    const best = bestHen(log, days);
    return best ? `Best hen from ${from} to ${to}: ${best}` : "Nobody laid then.";
}

function main(args) {
    const [command, ...rest] = args;
    try {
        if (command === "totals") {
            console.log(formatTotals(LOG));
        } else if (command === "hen" && rest.length === 1) {
            console.log(formatHen(LOG, rest[0]));
        } else if (command === "best" && rest.length === 2) {
            console.log(formatBest(LOG, rest[0], rest[1], daysBetween(rest[0], rest[1])));
        } else {
            console.error("Usage: node app.js totals | hen NAME | best FROM TO");
            process.exitCode = 2;
        }
    } catch (error) {
        console.error(`Sorry: ${error.message}`);
        process.exitCode = 2;
    }
}

main(process.argv.slice(2));
