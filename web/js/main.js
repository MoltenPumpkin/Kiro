/*
===============================================================================
 web/js/main.js  -  starts the page: navigation, pages, popups
===============================================================================

 The app is one page (a "single-page app"): switching pages swaps the view
 component without reloading. The address after "#" says which page is
 showing, so the browser's back button and bookmarks work:

     #/today   #/insights   #/entries   #/import   #/metrics

 Anything after "?" in it (e.g. #/import?strava=connected) is passed to the
 page as `query`.

 Popups (day editor, metric editor), the hover tooltip and the toast live
 here too, above every page, and open from anywhere through store.js.
===============================================================================
*/

import { createApp } from "./vue.js";
import AppIcon from "./components/AppIcon.js";
import DayEditor from "./components/DayEditor.js";
import MetricEditor from "./components/MetricEditor.js";
import HoverTip from "./components/Tooltip.js";
import ToastBar from "./components/Toast.js";
import TodayView from "./views/TodayView.js";
import InsightsView from "./views/InsightsView.js";
import EntriesView from "./views/EntriesView.js";
import ImportView from "./views/ImportView.js";
import MetricsView from "./views/MetricsView.js";
import { state, loadTrackers, toastError } from "./store.js";

/** The pages, in menu order: address, menu label, icon, component. */
const PAGES = [
    { path: "today", label: "Today", icon: "today", view: TodayView },
    { path: "insights", label: "Insights", icon: "grid", view: InsightsView },
    { path: "entries", label: "Entries", icon: "list", view: EntriesView },
    { path: "import", label: "Import", icon: "upload", view: ImportView },
    { path: "metrics", label: "Metrics", icon: "sliders", view: MetricsView },
];

/** Read the page name and query from the address: "#/import?x=1" -> ["import", {x: "1"}]. */
function readHash() {
    const [path, search] = location.hash.replace(/^#\/?/, "").split("?");
    const page = PAGES.find((p) => p.path === path) ?? PAGES[0];
    return { page, query: Object.fromEntries(new URLSearchParams(search ?? "")) };
}

const App = {
    components: { AppIcon, DayEditor, MetricEditor, HoverTip, ToastBar },
    data() {
        return { state, route: readHash(), PAGES };
    },
    created() {
        window.addEventListener("hashchange", () => { this.route = readHash(); });
        loadTrackers().catch(toastError);
    },
    template: `
        <div class="app">
            <nav class="sidebar" aria-label="Pages">
                <a class="brand" href="#/today">Kiro</a>
                <a v-for="page in PAGES" :key="page.path" :href="'#/' + page.path" class="nav_link"
                   :class="{ active: route.page.path === page.path }"
                   :aria-current="route.page.path === page.path ? 'page' : null">
                    <app-icon :name="page.icon" />
                    <span>{{ page.label }}</span>
                </a>
            </nav>

            <main class="content">
                <component :is="route.page.view" :key="route.page.path" :query="route.query" />
            </main>

            <day-editor v-if="state.dayEditor" :key="state.dayEditor.tracker" />
            <metric-editor v-if="state.metricEditor" />
            <hover-tip />
            <toast-bar />
        </div>
    `,
};

createApp(App).mount("#app");
