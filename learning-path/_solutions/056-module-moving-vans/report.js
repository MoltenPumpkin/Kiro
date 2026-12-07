// report.js: the farm report's text.

import { bestHen, daysLaid, eggsPerHen } from "./eggs.js";

export function formatTotals(log) {
    return Object.entries(eggsPerHen(log))
        .map(([hen, eggs]) => `${hen.padEnd(10)} ${String(eggs).padStart(3)} eggs`)
        .join("\n");
}

export function formatHen(log, hen) {
    const days = daysLaid(log, hen);
    return days.length > 0 ? `${hen} laid on: ${days.join(", ")}` : `${hen} hasn't laid yet.`;
}

export function formatBest(log, from, to, days) {
    const best = bestHen(log, days);
    return best ? `Best hen from ${from} to ${to}: ${best}` : "Nobody laid then.";
}
