// Vite's settings: the Vue plugin turns .vue files into JavaScript, and the
// DevTools plugin adds Vue DevTools to the page while `npm run dev` runs.
// `test` is for Vitest when it runs your own tests (npm run test:mine).
import vue from "@vitejs/plugin-vue";
import { defineConfig } from "vite";
import vueDevTools from "vite-plugin-vue-devtools";

export default defineConfig({
    plugins: [vue(), process.env.VITEST ? null : vueDevTools()],
    test: {
        environment: "jsdom",
    },
});
