// app.js: mini-Kiro's quick-log boxes. See the handout for what it does.

const COLORS = ["#338ced", "#e76624", "#00a888", "#d28e05", "#e24d8b", "#0aac23", "#9887ef", "#eb6263"];

const boxes = document.querySelector("#boxes");
const message = document.querySelector("#message");

const pad = (n) => String(n).padStart(2, "0");

/** Today's local date as "YYYY-MM-DD" (assignment 59). */
function localDay(date = new Date()) {
    return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`;
}

/** True for a "YYYY-MM-DD" text that names a real day. */
function isRealDay(text) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(text)) {
        return false;
    }
    const [year, month, day] = text.split("-").map(Number);
    const date = new Date(year, month - 1, day);
    return date.getFullYear() === year && date.getMonth() === month - 1 && date.getDate() === day;
}

/** Call the API: JSON in and out, X-Kiro on, errors thrown (assignment 58). */
async function api(method, url, body) {
    const options = { method, headers: { "X-Kiro": "1" } };
    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }
    const response = await fetch(url, options);
    const data = await response.json();
    if (!response.ok) {
        throw new Error(data.error || `Request failed (${response.status})`);
    }
    return data;
}

/** How a value is shown for each kind of metric. */
function shown(metric, value) {
    if (metric.kind === "boolean") {
        return value ? "Yes" : "No";
    }
    if (value === null) {
        return metric.kind === "number" ? "–" : "0";
    }
    return String(value);
}

/** One box, and a show(value) function that updates it. */
function makeBox(metric, index, today) {
    const box = document.createElement("button");
    box.className = "box";
    box.dataset.metric = metric.name;
    box.style.setProperty("--color", COLORS[index % COLORS.length]);
    box.disabled = metric.kind === "number";

    const icon = document.createElement("span");
    icon.className = "icon";
    icon.textContent = metric.name[0].toUpperCase();
    const name = document.createElement("span");
    name.className = "name";
    name.textContent = metric.name;
    const value = document.createElement("span");
    value.className = "value";
    box.append(icon, name, value);

    let current = null;
    function show(newValue) {
        current = newValue;
        value.textContent = shown(metric, newValue);
        box.title = `${metric.name}: ${value.textContent}`;
    }

    box.addEventListener("click", async () => {
        message.textContent = "";
        const body = metric.kind === "boolean"
            ? { metric: metric.name, date: today, mode: "set", value: current ? null : 1 }
            : { metric: metric.name, date: today, mode: "add", value: 1 };
        try {
            show((await api("POST", "/api/log", body)).value);
        } catch (error) {
            message.textContent = error.message;
        }
    });

    return { box, show };
}

async function start() {
    const asked = new URLSearchParams(location.search).get("today");
    if (asked !== null && !isRealDay(asked)) {
        message.textContent = `That's not a date: ${asked}`;
        return;
    }
    const today = asked ?? localDay();
    document.querySelector("#today").textContent = today;
    try {
        const metrics = await api("GET", "/api/metrics");
        if (metrics.length === 0) {
            message.textContent = "No metrics yet.";
            return;
        }
        for (const [index, metric] of metrics.entries()) {
            const { box, show } = makeBox(metric, index, today);
            boxes.append(box);
            const day = await api("GET", `/api/day?metric=${encodeURIComponent(metric.name)}&date=${today}`);
            show(day.value);
        }
    } catch (error) {
        message.textContent = error.message;
    }
}

start();
