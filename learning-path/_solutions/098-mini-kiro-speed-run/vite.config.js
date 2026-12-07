// Vite's settings. While `npm run dev` runs, requests to /api/... go on to
// mini-Kiro's Python server (python3 server.py, port 8100).
import vue from "@vitejs/plugin-vue";
import { defineConfig } from "vite";
import vueDevTools from "vite-plugin-vue-devtools";

export default defineConfig({
    plugins: [vue(), process.env.VITEST ? null : vueDevTools()],
    server: {
        proxy: { "/api": "http://localhost:8100" },
    },
    test: {
        environment: "jsdom",
    },
});
