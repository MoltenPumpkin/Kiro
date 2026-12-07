/*
 Test helpers shared by this assignment's checks. You don't need to edit this.

 It does three things:
   1. Finds the code to check: your `starter/` folder, unless the
      KIRO_LP_TARGET environment variable points somewhere else (the course
      tools use that to check the solutions).
   2. Runs one example case: calls a function from one of your modules, or
      runs a script with Node.
   3. Loads the example cases from `examples/cases.json`.
*/

import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
export const ASSIGNMENT = path.dirname(HERE);
export const TARGET = path.resolve(process.env.KIRO_LP_TARGET || path.join(ASSIGNMENT, "starter"));

/** All example cases, as an array of objects. */
export function loadCases() {
    const file = path.join(ASSIGNMENT, "examples", "cases.json");
    return JSON.parse(fs.readFileSync(file, "utf8")).cases;
}

/** A value the way the cases file stores it (undefined becomes null). */
function plain(value) {
    return value === undefined ? null : JSON.parse(JSON.stringify(value));
}

/**
 * Call a function exported by one of your modules:
 *   {"call": "water.cupsLeft", "args": [2000, 750]}
 * imports water.js and calls cupsLeft(2000, 750). "tz" sets the time zone
 * first (default "UTC"), so date code gives the same answer everywhere.
 */
export async function call(spec) {
    const dot = spec.call.lastIndexOf(".");
    const moduleName = spec.call.slice(0, dot);
    const functionName = spec.call.slice(dot + 1);
    process.env.TZ = spec.tz || "UTC";
    const module = await import(pathToFileURL(path.join(TARGET, `${moduleName}.js`)).href);
    try {
        const result = await module[functionName](...(spec.args || []));
        return { returns: plain(result) };
    } catch (error) {
        return { raises: error?.name ?? String(error) };
    }
}

/**
 * Run a script with Node in a temporary copy of the code folder:
 *   {"run": "farm.js", "args": [], "stdin": "", "files": {}, "read": []}
 */
export function run(spec) {
    const folder = fs.mkdtempSync(path.join(os.tmpdir(), "kiro-lp-"));
    try {
        fs.cpSync(TARGET, folder, { recursive: true, filter: (p) => !p.includes("node_modules") });
        for (const [name, text] of Object.entries(spec.files || {})) {
            fs.mkdirSync(path.dirname(path.join(folder, name)), { recursive: true });
            fs.writeFileSync(path.join(folder, name), text);
        }
        const proc = spawnSync(process.execPath, [spec.run, ...(spec.args || [])], {
            cwd: folder,
            input: spec.stdin || "",
            encoding: "utf8",
            env: { ...process.env, TZ: spec.tz || "UTC", ...(spec.env || {}) },
            timeout: 20000,
        });
        const result = { stdout: proc.stdout, exit: proc.status };
        if (proc.status !== 0) {
            const lines = proc.stderr.trim().split("\n").filter((line) => line.trim());
            result.error = lines.find((line) => /^\w*Error\b/.test(line)) || lines.at(-1) || "";
        }
        if (spec.read) {
            result.files = {};
            for (const name of spec.read) {
                const file = path.join(folder, name);
                result.files[name] = fs.existsSync(file) ? fs.readFileSync(file, "utf8") : null;
            }
        }
        return result;
    } finally {
        fs.rmSync(folder, { recursive: true, force: true });
    }
}

/** Run one case's input, whatever its kind. */
export async function runCase(spec) {
    if ("call" in spec) return call(spec);
    if ("run" in spec) return run(spec);
    throw new Error(`unknown case kind: ${JSON.stringify(spec)}`);
}
