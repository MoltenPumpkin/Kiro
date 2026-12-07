// contrast.js: how readable is one colour on another? (WCAG 2 maths)

/** "#rgb", "#rrggbb" or "rgb(r, g, b)" -> [r, g, b]. */
export function parseColor(text) {
    // TODO
}

/** Relative luminance, 0 (black) to 1 (white), to 4 decimal places. */
export function luminance(text) {
    // TODO
}

/** The contrast ratio of two colours, 1 to 21, to 2 decimal places. */
export function contrastRatio(a, b) {
    // TODO
}

/** "AAA", "AA", "AA large" or "Fail". */
export function rating(ratio) {
    // TODO
}
