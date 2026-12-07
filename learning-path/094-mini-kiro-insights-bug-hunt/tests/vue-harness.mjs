/*
 Test helpers shared by this assignment's checks. You don't need to edit this.

 The checks run inside Vitest (see vitest.config.mjs next to this file). For
 each example case this file:
   1. finds the code to check: your `starter/` folder, unless the
      KIRO_LP_TARGET environment variable points somewhere else (the course
      tools use that to check the solutions);
   2. mounts one of your components with Vue Test Utils, in a pretend
      browser (jsdom), with a fake server for any `fetch` calls;
   3. follows the case's steps (clicks, typing, ...) and records what the
      checking steps find.
 Then the result is compared with the expected one from examples/cases.json.
*/

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

import { flushPromises, mount } from "@vue/test-utils";
import { expect, vi } from "vitest";
import { nextTick } from "vue";

const HERE = path.dirname(fileURLToPath(import.meta.url));
export const ASSIGNMENT = path.dirname(HERE);
export const TARGET = path.resolve(process.env.KIRO_LP_TARGET || path.join(ASSIGNMENT, "starter"));

/** All example cases. */
export function loadCases() {
    const file = process.env.KIRO_LP_CASES || path.join(ASSIGNMENT, "examples", "cases.json");
    // In a full-stack assignment the Python checks take the other cases.
    return JSON.parse(fs.readFileSync(file, "utf8")).cases.filter((c) => isVueCase(c.input));
}

/** Mounting a component, or calling "src/file.js:function". */
export function isVueCase(input) {
    return "mount" in input || ("call" in input && input.call.includes(":"));
}

/** Run one case and compare (or, for the course tools, record) the result. */
export async function checkCase(example) {
    const result = await runCase(example.input);
    if (process.env.KIRO_LP_RECORD) {
        fs.appendFileSync(process.env.KIRO_LP_RECORD, JSON.stringify({ name: example.name, result }) + "\n");
    } else {
        expect(result).toEqual(example.expected);
    }
}

/** A value the way the cases file stores it (undefined becomes null). */
function plain(value) {
    return value === undefined ? null : JSON.parse(JSON.stringify(value));
}

/** Import one of your files, e.g. "src/components/Card.vue". */
function load(file) {
    return import(/* @vite-ignore */ path.join(TARGET, file));
}

/** Text the way a person reads it: spaces and line breaks squeezed. */
function squeeze(text) {
    return text.replace(/\s+/g, " ").trim();
}

/** Let Vue and any pending fetches finish. */
async function settle() {
    await flushPromises();
    await nextTick();
    await flushPromises();
}

/**
 * A fake `fetch`: answers from `api`, keyed "METHOD /path?query".
 * A list of answers is used in order (the last one repeats). An answer with
 * "hold": true waits until a ["release"] step, so a check can look at the
 * page while the request is still on its way.
 */
function fakeFetch(api, requests, held) {
    const used = {};
    return async (url, options = {}) => {
        const method = (options.method || "GET").toUpperCase();
        const address = new URL(String(url), "http://localhost").pathname + new URL(String(url), "http://localhost").search;
        const key = `${method} ${address}`;
        requests.push(options.body ? `${key} ${options.body}` : key);
        let answer = api[key] ?? { status: 404, json: { error: "nothing here" } };
        if (Array.isArray(answer)) {
            used[key] = (used[key] ?? -1) + 1;
            answer = answer[Math.min(used[key], answer.length - 1)];
        }
        if (answer.hold) await new Promise((resolve) => held.push(resolve));
        const status = answer.status ?? 200;
        const body = "json" in answer ? JSON.stringify(answer.json) : answer.body ?? "";
        return new Response(status === 204 ? null : body, {
            status,
            headers: { "Content-Type": "json" in answer ? "application/json" : "text/plain" },
        });
    };
}

/**
 * Mount a component and follow steps:
 *   {"mount": "src/components/Card.vue", "props": {...}, "slots": {...},
 *    "pinia": true, "router": "src/router.js", "at": "/north",
 *    "api": {...}, "now": "2026-12-07T09:00:00", "timers": true, "tz": "Pacific/Auckland",
 *    "storage": {"key": "value"}, "steps": [["click", "button"], ["text", "h1"]]}
 */
export async function mountCase(spec) {
    vi.resetModules();          // each case starts with fresh copies of your files
    const found = [];
    const requests = [];
    const warnings = [];
    const errors = [];
    const held = [];
    const realFetch = globalThis.fetch;
    const realZone = process.env.TZ;
    if (spec.tz) process.env.TZ = spec.tz;     // Node notices the change at once
    document.body.innerHTML = "";
    localStorage.clear();
    for (const [key, value] of Object.entries(spec.storage || {})) {
        localStorage.setItem(key, value);
    }
    globalThis.fetch = fakeFetch(spec.api || {}, requests, held);
    if (spec.timers || spec.now) {
        // Fake clocks; setImmediate stays real so promises can still settle.
        vi.useFakeTimers({ toFake: spec.timers
            ? ["setTimeout", "clearTimeout", "setInterval", "clearInterval", "Date"]
            : ["Date"] });
        if (spec.now) vi.setSystemTime(new Date(spec.now));
    }
    const plugins = [];
    let router = null;
    if (spec.pinia) {
        const { createPinia, setActivePinia } = await import("pinia");
        const pinia = createPinia();
        setActivePinia(pinia);
        plugins.push(pinia);
    }
    if (spec.router) {
        const { createMemoryHistory } = await import("vue-router");
        const module = await load(spec.router);
        router = module.createAppRouter(createMemoryHistory());
        plugins.push(router);
        await router.push(spec.at || "/");
        await router.isReady();
    }
    const host = document.createElement("div");
    document.body.append(host);
    let wrapper;
    try {
        const component = (await load(spec.mount)).default;
        wrapper = mount(component, {
            props: spec.props || {},
            slots: spec.slots || {},
            attachTo: host,
            global: {
                plugins,
                config: {
                    warnHandler: (message) => warnings.push(message),
                    errorHandler: (error) => errors.push(`${error?.name ?? "Error"}: ${error?.message ?? error}`),
                },
            },
        });
        await settle();
        for (const step of spec.steps || []) {
            const result = await doStep(step, wrapper, { requests, warnings, errors, router, held });
            if (result !== NOTHING) found.push(plain(result));
        }
    } catch (error) {
        return { error: `${error?.name ?? "Error"}: ${error?.message ?? error}`.split("\n")[0] };
    } finally {
        wrapper?.unmount();
        vi.useRealTimers();
        globalThis.fetch = realFetch;
        if (realZone === undefined) delete process.env.TZ;
        else process.env.TZ = realZone;
    }
    return { found };
}

const NOTHING = Symbol("nothing");

function one(selector) {
    const element = document.querySelector(selector);
    if (!element) throw new Error(`nothing matches ${selector}`);
    return element;
}

async function doStep(step, wrapper, context) {
    const [action, selector, extra] = step;
    switch (action) {
        // Things a person does. Each waits for Vue to update afterwards.
        case "click":
            one(selector).click();
            break;
        case "fill": {
            const element = one(selector);
            element.value = extra;
            element.dispatchEvent(new Event("input", { bubbles: true }));
            element.dispatchEvent(new Event("change", { bubbles: true }));
            break;
        }
        case "check": {
            const element = one(selector);
            element.checked = extra ?? true;
            element.dispatchEvent(new Event("change", { bubbles: true }));
            break;
        }
        case "select": {
            const element = one(selector);
            element.value = extra;
            element.dispatchEvent(new Event("change", { bubbles: true }));
            break;
        }
        case "press":
            one(selector).dispatchEvent(new KeyboardEvent("keydown", { key: extra, bubbles: true }));
            one(selector).dispatchEvent(new KeyboardEvent("keyup", { key: extra, bubbles: true }));
            break;
        case "hover":
            one(selector).dispatchEvent(new MouseEvent("mouseover", { bubbles: true }));
            break;
        case "unhover":
            // The mouse moves from the element to the page around it.
            one(selector).dispatchEvent(new MouseEvent("mouseout", { bubbles: true, relatedTarget: document.body }));
            break;
        case "focus":
            one(selector).focus();
            break;
        case "blur":
            one(selector).blur();
            break;
        case "tick":
            vi.advanceTimersByTime(selector);
            break;
        case "release":
            // let every held request answer now
            context.held.splice(0).forEach((resolve) => resolve());
            break;
        case "props":
            await wrapper.setProps(selector);
            break;
        case "go":
            await context.router.push(selector);
            break;
        case "call": {
            // ["call", "src/stores/cart.js", "useCartStore.add", [args]]: call a store action
            const [hook, name] = extra.split(".");
            const store = (await load(selector))[hook]();
            await store[name](...(step[3] || []));
            break;
        }
        // Things the checks look at. Each records what it finds.
        case "text":
            return document.querySelector(selector) ? squeeze(one(selector).textContent) : null;
        case "texts":
            return [...document.querySelectorAll(selector)].map((element) => squeeze(element.textContent));
        case "count":
            return document.querySelectorAll(selector).length;
        case "exists":
            return document.querySelector(selector) !== null;
        case "attr":
            return document.querySelector(selector)?.getAttribute(extra) ?? null;
        case "value":
            return one(selector).type === "checkbox" ? one(selector).checked : one(selector).value;
        case "classes":
            return [...one(selector).classList].sort();
        case "style":
            return one(selector).style.getPropertyValue(extra);
        case "emitted":
            return wrapper.emitted(selector) ?? [];
        case "store": {
            // ["store", "src/stores/cart.js", "useCartStore.total"]
            const [hook, name] = extra.split(".");
            return (await load(selector))[hook]()[name];
        }
        case "route":
            return context.router.currentRoute.value.fullPath;
        case "requests":
            return context.requests.splice(0);
        case "warnings":
            return context.warnings.splice(0).map((message) => message.split("\n")[0]);
        case "errors":
            return context.errors.splice(0);
        case "storage":
            return localStorage.getItem(selector);
        case "focused":
            return document.activeElement === document.body ? null : describe(document.activeElement);
        case "css":
            // ["css", "src/App.vue", ".sidebar", "position", "(max-width: 640px)"]
            return cssValue(fs.readFileSync(path.join(TARGET, selector), "utf8"), extra, step[3], step[4] ?? null);
        default:
            throw new Error(`unknown step: ${action}`);
    }
    await settle();
    return NOTHING;
}

/** A short name for an element: tag, id and classes, e.g. "button#go.big". */
function describe(element) {
    return element.tagName.toLowerCase() + (element.id ? `#${element.id}` : "")
        + [...element.classList].map((name) => `.${name}`).join("");
}

/** Every CSS rule in some CSS (or a .vue file's <style> blocks), with its @media. */
function cssRules(text, media = null, out = []) {
    let i = 0;
    while (i < text.length) {
        const open = text.indexOf("{", i);
        if (open < 0) break;
        let head = text.slice(i, open);
        head = head.slice(head.lastIndexOf(";") + 1).trim();
        let depth = 1;
        let j = open + 1;
        while (j < text.length && depth > 0) {
            if (text[j] === "{") depth += 1;
            else if (text[j] === "}") depth -= 1;
            j += 1;
        }
        const body = text.slice(open + 1, j - 1);
        if (head.startsWith("@media")) {
            cssRules(body, head.slice(6).trim(), out);
        } else if (!head.startsWith("@")) {
            out.push({ selectors: head.split(",").map((part) => part.trim().replace(/\s+/g, " ")), media, body });
        }
        i = j;
    }
    return out;
}

/** The value a property is given for exactly `selector` (the last one wins), or null. */
function cssValue(source, selector, property, media) {
    let css = source;
    if (/<style/.test(source)) {
        css = [...source.matchAll(/<style[^>]*>([\s\S]*?)<\/style>/g)].map((match) => match[1]).join("\n");
    }
    css = css.replace(/\/\*[\s\S]*?\*\//g, "");
    const squash = (text) => (text === null ? null : text.replace(/\s+/g, ""));
    let value = null;
    for (const rule of cssRules(css)) {
        if (squash(rule.media) !== squash(media) || !rule.selectors.includes(selector)) continue;
        for (const declaration of rule.body.split(";")) {
            const colon = declaration.indexOf(":");
            if (colon > 0 && declaration.slice(0, colon).trim() === property) {
                value = declaration.slice(colon + 1).trim();
            }
        }
    }
    return value;
}

/**
 * Call a function exported by one of your files:
 *   {"call": "src/money.js:format", "args": [1234]}
 */
export async function callCase(spec) {
    vi.resetModules();
    const [file, name] = spec.call.split(":");
    try {
        return { returns: plain(await (await load(file))[name](...(spec.args || []))) };
    } catch (error) {
        return { raises: error?.name ?? String(error) };
    }
}

/** Run one case's input, whatever its kind. */
export async function runCase(spec) {
    if ("mount" in spec) return mountCase(spec);
    if ("call" in spec) return callCase(spec);
    throw new Error(`unknown case kind: ${JSON.stringify(spec)}`);
}
