// Starts mini-Kiro: Pinia for the stores, the router for the pages.
import { createPinia } from "pinia";
import { createApp } from "vue";

import App from "./App.vue";
import { createAppRouter } from "./router.js";
import "./styles.css";

createApp(App).use(createPinia()).use(createAppRouter()).mount("#app");
