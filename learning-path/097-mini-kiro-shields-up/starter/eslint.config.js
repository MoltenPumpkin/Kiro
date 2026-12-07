// ESLint's settings: JavaScript's recommended rules, Vue's essential ones
// (mistakes, not style), and the browser's globals (window, fetch...).
// Run it with:  npm run lint      Fix what it can by itself:  npx eslint . --fix
import js from "@eslint/js";
import pluginVue from "eslint-plugin-vue";
import globals from "globals";

export default [
    { ignores: ["dist/", "node_modules/"] },
    js.configs.recommended,
    ...pluginVue.configs["flat/essential"],
    {
        files: ["**/*.{js,mjs,vue}"],
        languageOptions: {
            ecmaVersion: "latest",
            sourceType: "module",
            globals: { ...globals.browser, ...globals.node },
        },
        rules: {
            "no-unused-vars": ["error", { argsIgnorePattern: "^_" }],
            "eqeqeq": "error",
        },
    },
];
