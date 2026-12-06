/*
===============================================================================
 views/MetricsView.js  -  the list of metrics: add, edit, reorder
===============================================================================

 Every metric with its kind, entry count and date range. The arrows move a
 metric up or down; that order is used on every page. "Edit" opens the
 metric editor (components/MetricEditor.js), where it can also be deleted.
===============================================================================
*/

import AppIcon from "../components/AppIcon.js";
import { api } from "../api.js";
import { state, loadTrackers, dataChanged, openMetric, toastError } from "../store.js";
import { KINDS, AGGREGATES, formatDate, hexToRgb } from "../util.js";

export default {
    name: "MetricsView",
    components: { AppIcon },
    data() {
        return { state, AGGREGATES };
    },
    methods: {
        kindLabel(kind) {
            return KINDS.find((k) => k.id === kind)?.label ?? kind;
        },
        /** Swap a metric with its neighbour and save the new order. */
        async move(index, direction) {
            const names = state.trackers.map((t) => t.name);
            const other = index + direction;
            [names[index], names[other]] = [names[other], names[index]];
            try {
                await api("PUT", "/api/trackers/order", { names });
                await loadTrackers();
                dataChanged();
            } catch (error) {
                toastError(error);
            }
        },
        rgb: (tracker) => hexToRgb(tracker.color),
        openMetric,
        formatDate,
    },
    template: `
        <section class="page">
            <header class="page_header">
                <div>
                    <h1>Metrics</h1>
                    <p class="muted">What you track, and how each one is shown.</p>
                </div>
                <button class="button primary" @click="openMetric()"><app-icon name="plus" :size="16" /> New metric</button>
            </header>

            <div v-if="state.loaded && !state.trackers.length" class="empty_state">
                <app-icon name="sliders" :size="40" />
                <h2>No metrics yet</h2>
                <p class="muted">Add one, or import from Strava, Garmin or a spreadsheet on the Import page.</p>
            </div>

            <ul class="metric_list">
                <li v-for="(tracker, index) in state.trackers" :key="tracker.name" :style="{ '--rgb': rgb(tracker) }">
                    <span class="badge"><app-icon :name="tracker.icon" /></span>
                    <div class="metric_list_main">
                        <strong>{{ tracker.name }}</strong>
                        <span class="muted">
                            {{ kindLabel(tracker.kind) }}<template v-if="tracker.unit"> · {{ tracker.unit }}</template><template v-if="tracker.kind !== 'boolean'"> · {{ AGGREGATES[tracker.settings.aggregate].toLowerCase() }} per day</template><template v-if="tracker.settings.goal"> · goal {{ tracker.settings.goal }}</template>
                        </span>
                    </div>
                    <span class="muted metric_list_count">
                        {{ tracker.entries.toLocaleString() }} {{ tracker.entries === 1 ? 'entry' : 'entries' }}
                        <template v-if="tracker.first_date"><br>{{ formatDate(tracker.first_date, 'year') }} – {{ formatDate(tracker.last_date, 'year') }}</template>
                    </span>
                    <div class="row_buttons">
                        <button class="icon_button small" :disabled="index === 0" @click="move(index, -1)"
                                :aria-label="'Move ' + tracker.name + ' up'" data-tip="Move up">
                            <app-icon name="chevron-up" :size="16" />
                        </button>
                        <button class="icon_button small" :disabled="index === state.trackers.length - 1"
                                @click="move(index, 1)" :aria-label="'Move ' + tracker.name + ' down'" data-tip="Move down">
                            <app-icon name="chevron-down" :size="16" />
                        </button>
                        <button class="button small" @click="openMetric(tracker)">Edit</button>
                    </div>
                </li>
            </ul>
        </section>
    `,
};
