// Vite's settings. While `npm run dev` runs, requests to /api/... go on to
// the Python API (python3 server.py, port 8070).
import vue from "@vitejs/plugin-vue";
import { defineConfig } from "vite";
import vueDevTools from "vite-plugin-vue-devtools";

export default defineConfig({
    plugins: [vue(), process.env.VITEST ? null : vueDevTools()],
    server: {
        proxy: { "/api": "http://localhost:8070" },
    },
    test: {
        environment: "jsdom",
    },
});
