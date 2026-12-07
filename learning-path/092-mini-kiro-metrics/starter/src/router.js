// mini-Kiro's pages. Anything unknown goes back to Today.
import { createRouter, createWebHistory } from "vue-router";

import TodayPage from "./pages/TodayPage.vue";

export function createAppRouter(history = createWebHistory()) {
    return createRouter({
        history,
        routes: [
            { path: "/", name: "today", component: TodayPage },
            { path: "/:pathMatch(.*)*", redirect: "/" },
        ],
    });
}
