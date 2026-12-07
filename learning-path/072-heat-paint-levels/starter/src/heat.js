// heat.js: from values to heat levels and colours.

/** "#338ced" -> "51 140 237" (also "#rgb"). */
export function hexToRgb(hex) {
    // TODO
}

/** The value that counts as a high day: the goal, or the 90th percentile. */
export function scaleTop(values, goal = 0) {
    // TODO
}

/** 0 for nothing, else 1 to 4. */
export function heatLevel(value, top) {
    // TODO
}
