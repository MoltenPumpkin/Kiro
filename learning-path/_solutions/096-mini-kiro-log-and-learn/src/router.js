// mini-Kiro's pages. Anything unknown goes back to Today.
import { createRouter, createWebHistory } from "vue-router";

import InsightsPage from "./pages/InsightsPage.vue";
import MetricsPage from "./pages/MetricsPage.vue";
import TodayPage from "./pages/TodayPage.vue";

export function createAppRouter(history = createWebHistory()) {
    return createRouter({
        history,
        routes: [
            { path: "/", name: "today", component: TodayPage },
            { path: "/metrics", name: "metrics", component: MetricsPage },
            { path: "/insights", name: "insights", component: InsightsPage },
            { path: "/:pathMatch(.*)*", redirect: "/" },
        ],
    });
}
