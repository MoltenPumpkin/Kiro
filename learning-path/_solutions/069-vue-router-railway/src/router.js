// The railway's map: which address shows which station.
import { createRouter, createWebHistory } from "vue-router";

import EastLine from "./pages/EastLine.vue";
import EastStop from "./pages/EastStop.vue";
import HomeStation from "./pages/HomeStation.vue";
import LostStation from "./pages/LostStation.vue";
import NorthStation from "./pages/NorthStation.vue";
import SouthStation from "./pages/SouthStation.vue";
import { PLATFORMS } from "./stations.js";

const routes = [
    { path: "/", name: "home", component: HomeStation },
    { path: "/north", name: "north", component: NorthStation },
    { path: "/south/:platform", name: "south", component: SouthStation },
    { path: "/east", name: "east", component: EastLine },
    { path: "/east/:stop", name: "east-stop", component: EastStop },
    // Anything else: the lost property office. Must stay last.
    { path: "/:pathMatch(.*)*", name: "lost", component: LostStation },
];

/** The router. The checks pass a pretend history; the app uses the browser's. */
export function createAppRouter(history = createWebHistory()) {
    const router = createRouter({ history, routes });
    // Only real platforms: anything else goes to platform 1. A global guard,
    // because beforeEnter doesn't run when only the platform changes.
    router.beforeEach((to) => {
        if (to.name === "south" && !PLATFORMS.includes(Number(to.params.platform))) {
            return "/south/1";
        }
        return true;
    });
    return router;
}
