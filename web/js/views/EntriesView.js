/*
===============================================================================
 views/EntriesView.js  -  every entry in a table, with filters and export
===============================================================================

 Shows entries newest first, 100 at a time ("Show more" loads the next
 hundred). Filter by metric, by where entries came from (typed in, Strava,
 Garmin, a CSV ...) and by date range. Clicking a row opens that day in the
 day popup to edit it. The export buttons download a full JSON backup (it
 can be imported back) or a CSV for spreadsheets.
===============================================================================
*/

import AppIcon from "../components/AppIcon.js";
import { api, withQuery } from "../api.js";
import { state, trackerByName, openDay, toastError } from "../store.js";
import { formatDate, formatValue, hexToRgb } from "../util.js";

const PAGE = 100;

export default {
    name: "EntriesView",
    components: { AppIcon },
    data() {
        return {
            state,
            filters: { tracker: "", source: "", start: "", end: "" },
            entries: [],
            total: 0,
            loading: true,
        };
    },
    computed: {
        sources() {
            return ["manual", "strava", "garmin", "csv", "file", "backup"];
        },
    },
    watch: {
        filters: { handler() { this.load(); }, deep: true },
        "state.version"() { this.load(); },
    },
    created() {
        this.load();
    },
    methods: {
        /** Load the first page again (append=false) or the next page. */
        async load(append = false) {
            try {
                const result = await api("GET", withQuery("/api/entries", {
                    ...this.filters, limit: PAGE, offset: append ? this.entries.length : 0,
                }));
                this.entries = append ? this.entries.concat(result.entries) : result.entries;
                this.total = result.total;
            } catch (error) {
                toastError(error);
            }
            this.loading = false;
        },
        clearFilters() {
            this.filters = { tracker: "", source: "", start: "", end: "" };
        },
        trackerOf(entry) {
            return trackerByName(entry.tracker) ?? { name: entry.tracker, kind: "count", unit: "", color: "#888888", icon: "check" };
        },
        rgb: (tracker) => hexToRgb(tracker.color),
        openDay,
        formatDate,
        formatValue,
    },
    template: `
        <section class="page">
            <header class="page_header">
                <div>
                    <h1>Entries</h1>
                    <p class="muted">{{ total.toLocaleString() }} {{ total === 1 ? 'entry' : 'entries' }}</p>
                </div>
                <div class="date_controls">
                    <a class="button" href="/api/export.csv" download><app-icon name="download" :size="16" /> CSV</a>
                    <a class="button" href="/api/export.json" download><app-icon name="download" :size="16" /> Backup (JSON)</a>
                </div>
            </header>

            <div class="filters">
                <select v-model="filters.tracker" aria-label="Metric">
                    <option value="">All metrics</option>
                    <option v-for="t in state.trackers" :value="t.name">{{ t.name }}</option>
                </select>
                <select v-model="filters.source" aria-label="Source">
                    <option value="">All sources</option>
                    <option v-for="s in sources" :value="s">{{ s === 'manual' ? 'typed in' : s }}</option>
                </select>
                <label class="inline_field">From <input type="date" v-model="filters.start"></label>
                <label class="inline_field">To <input type="date" v-model="filters.end"></label>
                <button class="button" @click="clearFilters">Clear</button>
            </div>

            <div class="table_wrap">
                <table class="entries_table">
                    <thead>
                        <tr><th>Date</th><th>Time</th><th>Metric</th><th class="number">Value</th><th>Notes</th><th>Source</th></tr>
                    </thead>
                    <tbody>
                        <tr v-for="entry in entries" :key="entry.id" tabindex="0"
                            @click="openDay(entry.tracker, entry.date)" @keydown.enter="openDay(entry.tracker, entry.date)">
                            <td>{{ formatDate(entry.date, 'year') }}</td>
                            <td class="muted">{{ entry.time ? entry.time.slice(0, 5) : '–' }}</td>
                            <td>
                                <span class="metric_label" :style="{ '--rgb': rgb(trackerOf(entry)) }">
                                    <span class="badge tiny"><app-icon :name="trackerOf(entry).icon" :size="12" /></span>
                                    {{ entry.tracker }}
                                </span>
                            </td>
                            <td class="number">{{ formatValue(entry.value, trackerOf(entry)) }}</td>
                            <td class="notes_cell">{{ entry.notes }}</td>
                            <td><span class="source_tag">{{ entry.source === 'manual' ? 'typed in' : entry.source }}</span></td>
                        </tr>
                        <tr v-if="!loading && !entries.length">
                            <td colspan="6" class="muted empty_line">No entries match.</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            <button v-if="entries.length < total" class="button wide" @click="load(true)">
                Show more ({{ (total - entries.length).toLocaleString() }} left)
            </button>
        </section>
    `,
};
