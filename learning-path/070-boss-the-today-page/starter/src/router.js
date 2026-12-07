// TODO: the routes (see the handout). This first version has one page.
import { createRouter, createWebHistory } from "vue-router";

import TodayPage from "./pages/TodayPage.vue";

export function createAppRouter(history = createWebHistory()) {
    return createRouter({
        history,
        routes: [{ path: "/", component: TodayPage }],
    });
}
