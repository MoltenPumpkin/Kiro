// The pages: Today, any other day, and anything else back to Today.
import { createRouter, createWebHistory } from "vue-router";

import TodayPage from "./pages/TodayPage.vue";

export function createAppRouter(history = createWebHistory()) {
    return createRouter({
        history,
        routes: [
            { path: "/", name: "today", component: TodayPage },
            { path: "/day/:date", name: "day", component: TodayPage },
            { path: "/:pathMatch(.*)*", redirect: "/" },
        ],
    });
}
