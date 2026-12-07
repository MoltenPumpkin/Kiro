// mini-Kiro's pages. Anything unknown goes back to Today.
//
// Today is part of the main bundle: it's the first page almost everyone
// opens. The others are loaded the first time they're visited
// (`() => import(...)`), so Vite builds each into its own file.
import { createRouter, createWebHistory } from "vue-router";

import TodayPage from "./pages/TodayPage.vue";

export function createAppRouter(history = createWebHistory()) {
    return createRouter({
        history,
        routes: [
            { path: "/", name: "today", component: TodayPage },
            { path: "/metrics", name: "metrics", component: () => import("./pages/MetricsPage.vue") },
            { path: "/insights", name: "insights", component: () => import("./pages/InsightsPage.vue") },
            { path: "/entries", name: "entries", component: () => import("./pages/EntriesPage.vue") },
            { path: "/:pathMatch(.*)*", redirect: "/" },
        ],
    });
}
