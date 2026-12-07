// The railway's map: which address shows which station.
import { createRouter, createWebHistory } from "vue-router";

import HomeStation from "./pages/HomeStation.vue";
import NorthStation from "./pages/NorthStation.vue";
import SouthStation from "./pages/SouthStation.vue";

const routes = [
    { path: "/", name: "home", component: HomeStation },
    { path: "/north", name: "north", component: NorthStation },
    { path: "/south/:platform", name: "south", component: SouthStation },
];

/** The router. The checks pass a pretend history; the app uses the browser's. */
export function createAppRouter(history = createWebHistory()) {
    return createRouter({ history, routes });
}
