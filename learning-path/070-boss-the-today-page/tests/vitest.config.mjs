/*
 Vitest settings for this assignment's checks. You don't need to edit this.

 Run the checks from your project folder (starter/):

     npm test

 The checks use the packages your project installed (`npm install`), so
 this file links tests/node_modules to your project's node_modules first.
*/

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const TARGET = path.resolve(process.env.KIRO_LP_TARGET || path.join(path.dirname(HERE), "starter"));
const modules = path.join(TARGET, "node_modules");

if (!fs.existsSync(path.join(modules, "vue"))) {
    throw new Error(`No packages in ${TARGET}: run "npm install" there first.`);
}

const link = path.join(HERE, "node_modules");
let current = null;
try {
    current = fs.realpathSync(link);
} catch {
    // no link yet
}
if (current !== fs.realpathSync(modules)) {
    fs.rmSync(link, { force: true, recursive: false });
    fs.symlinkSync(modules, link, "junction");
}

const vue = (await import(pathToFileURL(path.join(modules, "@vitejs/plugin-vue/dist/index.mjs")).href)).default;

export default {
    root: TARGET,
    plugins: [vue()],
    test: {
        dir: HERE,
        include: ["*.test.mjs"],
        environment: "jsdom",
        env: { TZ: "UTC" },
        fileParallelism: false,
    },
};
