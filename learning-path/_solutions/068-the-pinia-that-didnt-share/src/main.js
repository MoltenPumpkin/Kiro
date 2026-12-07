// Starts the app with Pinia installed, so every component can use the stores.
import { createPinia } from "pinia";
import { createApp } from "vue";

import App from "./App.vue";

createApp(App).use(createPinia()).mount("#app");
