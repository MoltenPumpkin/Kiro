// contrast.js: how readable is one colour on another? (WCAG 2 maths)

const SHORT = /^#([0-9a-f])([0-9a-f])([0-9a-f])$/i;
const LONG = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/i;
const RGB = /^rgb\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*\)$/i;

/** "#rgb", "#rrggbb" or "rgb(r, g, b)" -> [r, g, b]. */
export function parseColor(text) {
    const value = String(text).trim();
    let channels = null;
    const short = SHORT.exec(value);
    const long = LONG.exec(value);
    const rgb = RGB.exec(value);
    if (short) channels = short.slice(1).map((digit) => parseInt(digit + digit, 16));
    else if (long) channels = long.slice(1).map((pair) => parseInt(pair, 16));
    else if (rgb) channels = rgb.slice(1).map(Number);
    if (!channels || channels.some((channel) => channel > 255)) {
        throw new RangeError(`not a colour: ${text}`);
    }
    return channels;
}

function linear(channel) {
    const c = channel / 255;
    return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
}

function rawLuminance(text) {
    const [r, g, b] = parseColor(text);
    return 0.2126 * linear(r) + 0.7152 * linear(g) + 0.0722 * linear(b);
}

/** Relative luminance, 0 (black) to 1 (white), to 4 decimal places. */
export function luminance(text) {
    return Math.round(rawLuminance(text) * 10000) / 10000;
}

/** The contrast ratio of two colours, 1 to 21, to 2 decimal places. */
export function contrastRatio(a, b) {
    const [dark, light] = [rawLuminance(a), rawLuminance(b)].sort((x, y) => x - y);
    return Math.round(((light + 0.05) / (dark + 0.05)) * 100) / 100;
}

/** "AAA", "AA", "AA large" or "Fail". */
export function rating(ratio) {
    if (ratio >= 7) return "AAA";
    if (ratio >= 4.5) return "AA";
    if (ratio >= 3) return "AA large";
    return "Fail";
}
