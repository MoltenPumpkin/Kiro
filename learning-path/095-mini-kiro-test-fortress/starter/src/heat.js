// heat.js: from values to heat levels and colours.

const SHORT = /^#([0-9a-f])([0-9a-f])([0-9a-f])$/i;
const LONG = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/i;

/** "#338ced" -> "51 140 237" (also "#rgb"). */
export function hexToRgb(hex) {
    const short = SHORT.exec(hex);
    const parts = short ? short.slice(1).map((digit) => digit + digit) : LONG.exec(hex)?.slice(1);
    if (!parts) {
        throw new RangeError(`not a hex colour: ${hex}`);
    }
    return parts.map((pair) => parseInt(pair, 16)).join(" ");
}

/** The value that counts as a high day: the goal, or the 90th percentile. */
export function scaleTop(values, goal = 0) {
    if (goal > 0) {
        return goal;
    }
    const positive = values.filter((value) => value !== null && value > 0).sort((a, b) => a - b);
    if (positive.length === 0) {
        return 1;
    }
    return positive[Math.floor((positive.length - 1) * 0.9)];
}

/** 0 for nothing, else 1 to 4. */
export function heatLevel(value, top) {
    if (value === null || value === undefined || value <= 0) {
        return 0;
    }
    return Math.min(4, Math.max(1, Math.ceil((4 * value) / top)));
}
