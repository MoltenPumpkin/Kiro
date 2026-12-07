// audit.js: the accessibility audit the checks run on every page (in a
// real browser, on your built app). It returns a list of problems; the
// checks want an empty list. It's a small, strict subset of what tools
// like axe or Lighthouse check, and it can't judge everything: see
// CHECKLIST.md for what you test yourself.
() => {
    const issues = [];
    const add = (rule, element) => issues.push(`${rule}: ${describe(element)}`);
    function describe(element) {
        if (!element || !element.tagName) return "the page";
        const tag = element.tagName.toLowerCase();
        const id = element.id ? `#${element.id}` : "";
        const cls = [...element.classList].slice(0, 2).map((c) => `.${c}`).join("");
        return tag + id + cls;
    }
    const visible = (el) => {
        const style = getComputedStyle(el);
        return style.display !== "none" && style.visibility !== "hidden" && el.getClientRects().length > 0;
    };
    const byId = (id) => document.getElementById(id);
    function nameOf(el) {
        const labelledby = el.getAttribute("aria-labelledby");
        if (labelledby) return labelledby.split(/\s+/).map((id) => byId(id)?.textContent ?? "").join(" ").trim();
        if (el.getAttribute("aria-label")) return el.getAttribute("aria-label").trim();
        if (["INPUT", "SELECT", "TEXTAREA"].includes(el.tagName)) {
            if (el.id) {
                const label = document.querySelector(`label[for="${CSS.escape(el.id)}"]`);
                if (label) return label.textContent.trim();
            }
            const wrap = el.closest("label");
            if (wrap) return wrap.textContent.trim() || "x";
            if (el.type === "submit" || el.type === "button") return el.value;
            return el.getAttribute("title") || "";
        }
        if (el.tagName === "IMG") return el.getAttribute("alt") ?? "";
        return (el.textContent.trim() || el.querySelector("img[alt]")?.alt || el.getAttribute("title") || "");
    }

    if (!document.documentElement.lang) add("html needs a lang", document.documentElement);
    if (!document.title.trim()) add("the page needs a title", null);
    if (!document.querySelector("main")) add("no <main> landmark", null);
    if (document.querySelectorAll("h1").length !== 1) add(`one h1 per page (found ${document.querySelectorAll("h1").length})`, null);

    let last = 0;
    for (const heading of document.querySelectorAll("h1, h2, h3, h4, h5, h6")) {
        if (!visible(heading)) continue;
        const level = Number(heading.tagName[1]);
        if (last && level > last + 1) add(`heading skips from h${last} to h${level}`, heading);
        last = level;
    }

    for (const el of document.querySelectorAll("button, a[href], input:not([type=hidden]), select, textarea, [role=button]")) {
        if (!visible(el)) continue;
        if (!nameOf(el)) add("no accessible name", el);
    }
    for (const img of document.querySelectorAll("img")) {
        if (!img.hasAttribute("alt")) add("img needs alt", img);
    }
    for (const table of document.querySelectorAll("table")) {
        if (!table.querySelector("caption") && !table.getAttribute("aria-label")) add("table needs a caption", table);
        if (!table.querySelector("th")) add("table needs header cells", table);
    }
    const ids = {};
    for (const el of document.querySelectorAll("[id]")) ids[el.id] = (ids[el.id] || 0) + 1;
    for (const [id, n] of Object.entries(ids)) if (n > 1) issues.push(`duplicate id: #${id}`);

    // Text contrast (WCAG AA: 4.5, or 3 for large text).
    const rgb = (text) => (text.match(/[\d.]+/g) || []).map(Number);
    const lum = ([r, g, b]) => {
        const f = (c) => { c /= 255; return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; };
        return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
    };
    function background(el) {
        for (let node = el; node; node = node.parentElement) {
            const parts = rgb(getComputedStyle(node).backgroundColor);
            if (parts.length === 3 || (parts.length === 4 && parts[3] === 1)) return parts.slice(0, 3);
            if (parts.length === 4 && parts[3] > 0) return null;      // see-through: can't tell
        }
        return [255, 255, 255];
    }
    const seen = new Set();
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
        const el = walker.currentNode.parentElement;
        if (!walker.currentNode.textContent.trim() || seen.has(el) || !visible(el)) continue;
        seen.add(el);
        const style = getComputedStyle(el);
        if (style.opacity === "0") continue;
        const fg = rgb(style.color);
        const bg = background(el);
        if (!bg || (fg.length === 4 && fg[3] < 1)) continue;
        const [a, b] = [lum(fg.slice(0, 3)), lum(bg)].sort((x, y) => y - x);
        const ratio = (a + 0.05) / (b + 0.05);
        const size = parseFloat(style.fontSize);
        const large = size >= 24 || (size >= 18.66 && Number(style.fontWeight) >= 700);
        if (ratio < (large ? 3 : 4.5) && !el.closest("button:disabled")) {
            add(`contrast ${ratio.toFixed(2)} is under ${large ? 3 : 4.5}`, el);
        }
    }
    return [...new Set(issues)].sort();
}
