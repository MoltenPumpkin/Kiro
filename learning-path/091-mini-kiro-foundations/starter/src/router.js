// mini-Kiro's pages. TODO: "/" shows TodayPage; anything else goes back to "/".
import { createRouter, createWebHistory } from "vue-router";

import TodayPage from "./pages/TodayPage.vue";

export function createAppRouter(history = createWebHistory()) {
    return createRouter({
        history,
        routes: [
            { path: "/:pathMatch(.*)*", component: TodayPage },
        ],
    });
}
