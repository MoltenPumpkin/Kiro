// How a metric's value reads on the page.
//   shownValue("count", null) -> "0"     shownValue("boolean", 1) -> "Yes"
export function shownValue(kind, value) {
    if (kind === "boolean") return value ? "Yes" : "No";
    if (value === null || value === undefined) return kind === "count" ? "0" : "–";
    return String(value);
}
