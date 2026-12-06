/*
===============================================================================
 views/InsightsView.js  -  a year of every metric: heatmaps and stats
===============================================================================

 One card per metric for the chosen year:

   Stat tiles   the numbers that suit the kind of metric:
                  yes/no    days done, % of days, current and best streak
                  count     total, days logged, daily average, best day
                  number    latest, average, lowest, highest
   Calendar     a compact heatmap, or month calendars with each day's
                number in its square when the metric's "show numbers"
                setting is on. The button in the card's corner flips it.

 Click any square to open that day. The year and a single-metric filter
 are at the top.
===============================================================================
*/

import AppIcon from "../components/AppIcon.js";
import YearHeatmap from "../components/Heatmap.js";
import MonthGrid from "../components/MonthGrid.js";
import { api, withQuery } from "../api.js";
import { state, loadTrackers, dataChanged, openMetric, toastError } from "../store.js";
import { daysBetween, formatDate, formatNumber, formatValue, hexToRgb } from "../util.js";

export default {
    name: "InsightsView",
    components: { AppIcon, YearHeatmap, MonthGrid },
    data() {
        return {
            state,
            year: Number(state.today.slice(0, 4)),
            only: "",
            overview: [],
            loading: true,
        };
    },
    computed: {
        shown() {
            return this.only ? this.overview.filter((t) => t.name === this.only) : this.overview;
        },
        /** Days of the chosen year so far (all of it for past years). */
        daysSoFar() {
            const end = this.state.today.startsWith(String(this.year)) ? this.state.today : `${this.year}-12-31`;
            return Math.max(1, daysBetween(`${this.year}-01-01`, end) + 1);
        },
    },
    watch: {
        year: "load",
        "state.version": "load",
    },
    created() {
        this.load();
    },
    methods: {
        async load() {
            try {
                this.overview = await api("GET", withQuery("/api/overview", {
                    start: `${this.year}-01-01`, end: `${this.year}-12-31`, today: state.today,
                }));
            } catch (error) {
                toastError(error);
            }
            this.loading = false;
        },

        /** The stat tiles for a metric: [{label, value, hint?}]. */
        tiles(tracker) {
            const s = tracker.stats;
            const value = (v) => formatValue(v, tracker, 1);
            const streaks = [
                { label: "Current streak", value: `${s.current_streak} ${s.current_streak === 1 ? "day" : "days"}` },
                { label: "Best streak", value: `${s.longest_streak} ${s.longest_streak === 1 ? "day" : "days"}` },
            ];
            if (tracker.kind === "boolean") {
                return [
                    { label: "Days done", value: formatNumber(s.done_days) },
                    { label: "Of days so far", value: `${Math.round((100 * s.done_days) / this.daysSoFar)}%` },
                    ...streaks,
                ];
            }
            const goal = tracker.settings.goal
                ? [{ label: "Goal reached", value: `${s.goal_days} ${s.goal_days === 1 ? "day" : "days"}` }] : [];
            if (tracker.kind === "count" || tracker.settings.aggregate === "sum") {
                return [
                    { label: "Total", value: value(s.total) },
                    { label: "Days logged", value: formatNumber(s.done_days) },
                    { label: "Daily average", value: value(s.average) },
                    { label: "Best day", value: value(s.best) },
                    ...goal,
                    streaks[0],
                ];
            }
            return [
                { label: "Latest", value: s.latest ? value(s.latest.value) : "–",
                  hint: s.latest ? formatDate(s.latest.date, "short") : "" },
                { label: "Average", value: value(s.average) },
                { label: "Lowest", value: value(s.lowest) },
                { label: "Highest", value: value(s.best) },
                ...goal,
                { label: "Days logged", value: formatNumber(s.done_days) },
            ];
        },

        /** Flip a metric between heatmap and numbers, and remember it. */
        async toggleNumbers(tracker) {
            const show = !tracker.settings.show_values;
            tracker.settings.show_values = show;          // show it straight away
            try {
                await api("PUT", `/api/trackers/${encodeURIComponent(tracker.name)}`, {
                    settings: { show_values: show },
                });
                await loadTrackers();
            } catch (error) {
                tracker.settings.show_values = !show;
                toastError(error);
            }
        },
        rgb: (tracker) => hexToRgb(tracker.color),
        openMetric,
        dataChanged,
    },
    template: `
        <section class="page">
            <header class="page_header">
                <div>
                    <h1>Insights</h1>
                    <p class="muted">Every day of {{ year }}, metric by metric.</p>
                </div>
                <div class="date_controls">
                    <select v-model="only" aria-label="Show metric">
                        <option value="">All metrics</option>
                        <option v-for="t in state.trackers" :value="t.name">{{ t.name }}</option>
                    </select>
                    <button class="icon_button" @click="year -= 1" aria-label="Previous year"><app-icon name="chevron-left" /></button>
                    <span class="year_label">{{ year }}</span>
                    <button class="icon_button" @click="year += 1" aria-label="Next year"><app-icon name="chevron-right" /></button>
                </div>
            </header>

            <div v-if="!loading && !overview.length" class="empty_state">
                <app-icon name="grid" :size="40" />
                <h2>No metrics yet</h2>
                <button class="button primary" @click="openMetric()">New metric</button>
            </div>

            <article v-for="tracker in shown" :key="tracker.name" class="insight_card" :style="{ '--rgb': rgb(tracker) }">
                <header class="insight_header">
                    <span class="badge"><app-icon :name="tracker.icon" /></span>
                    <div class="insight_title">
                        <h2>{{ tracker.name }}</h2>
                        <span class="muted">
                            {{ tracker.kind === 'boolean' ? 'Yes / No' : tracker.kind === 'count' ? 'Count' : 'Number' }}<template v-if="tracker.unit"> · {{ tracker.unit }}</template>
                        </span>
                    </div>
                    <button class="icon_button" :class="{ active: tracker.settings.show_values }"
                            @click="toggleNumbers(tracker)" :aria-pressed="tracker.settings.show_values"
                            :data-tip="tracker.settings.show_values ? 'Show as heatmap' : 'Show numbers'"
                            aria-label="Show numbers on the calendar">
                        <app-icon :name="tracker.settings.show_values ? 'grid' : 'hash'" />
                    </button>
                    <button class="icon_button" @click="openMetric(tracker)" data-tip="Metric settings"
                            :aria-label="'Settings for ' + tracker.name">
                        <app-icon name="sliders" />
                    </button>
                </header>

                <dl class="stat_tiles">
                    <div v-for="tile in tiles(tracker)" class="stat_tile">
                        <dt>{{ tile.label }}</dt>
                        <dd>{{ tile.value }} <small v-if="tile.hint" class="muted">{{ tile.hint }}</small></dd>
                    </div>
                </dl>

                <month-grid v-if="tracker.settings.show_values"
                            :tracker="tracker" :year="year" :days="tracker.days" :today="state.today" />
                <year-heatmap v-else :tracker="tracker" :year="year" :days="tracker.days" :today="state.today" />
            </article>
        </section>
    `,
};
