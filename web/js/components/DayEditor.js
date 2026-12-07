/*
===============================================================================
 components/DayEditor.js  -  the popup for one metric on one day
===============================================================================

 Opened by clicking a calendar square, or the pencil on a Today card
 (store.openDay). The arrows step to the day before or after without
 closing. From top to bottom:

   Day total     the day's value, combined the metric's way (add up,
                 average ...), and how many entries make it
   Entry list    one tidy row per entry: time ("All day" without one),
                 value, note. Click a row (or its pencil) to edit it in
                 place; the bin deletes it, with Undo in the message.
   Add an entry  the same small form (components/EntryForm.js)

 Entries imported from Strava, Garmin or files show where they came from,
 with their details (distance, time, heart rate ...) from the entry's data.
 Every change calls dataChanged(), so the page behind updates straight away.
===============================================================================
*/

import AppIcon from "./AppIcon.js";
import ModalWindow from "./Modal.js";
import EntryForm from "./EntryForm.js";
import { api, withQuery } from "../api.js";
import { state, trackerByName, dataChanged, toast, toastError } from "../store.js";
import { AGGREGATES, DEFAULT_AGGREGATE, addDays, combine, formatDate, formatNumber, formatTime, formatValue, hexToRgb } from "../util.js";

export default {
    name: "DayEditor",
    components: { AppIcon, ModalWindow, EntryForm },
    data() {
        return {
            state,
            rows: [],
            loading: true,
            editing: null,   // id of the entry being edited, if any
            formKey: 0,      // bumped after adding, so the add form starts fresh
        };
    },
    computed: {
        tracker() {
            return trackerByName(state.dayEditor.tracker);
        },
        date() {
            return state.dayEditor.date;
        },
        rgb() {
            return hexToRgb(this.tracker?.color ?? "#888888");
        },
        /** The day's value, combined the way the metric combines entries. */
        total() {
            return combine(this.rows.map((row) => row.value), this.aggregate);
        },
        isBoolean() {
            return this.tracker.kind === "boolean";
        },
        /** Whether the day has its one allowed all-day (untimed) entry. */
        hasAllDay() {
            return this.rows.some((row) => !row.time);
        },
        aggregate() {
            return this.tracker.settings.aggregate ?? DEFAULT_AGGREGATE[this.tracker.kind];
        },
        /** "3 entries · added up", or just "1 entry". */
        summary() {
            const count = this.rows.length;
            const words = count === 1 ? "1 entry" : `${count} entries`;
            if (count < 2 || this.tracker.kind === "boolean") {
                return words;
            }
            return `${words} · ${AGGREGATES[this.aggregate].toLowerCase()}`;
        },
    },
    watch: {
        date: { handler: "load", immediate: true },
    },
    methods: {
        async load() {
            this.loading = true;
            try {
                const result = await api("GET", withQuery("/api/entries", {
                    tracker: state.dayEditor.tracker, start: this.date, end: this.date, order: "asc",
                }));
                this.rows = result.entries;
            } catch (error) {
                toastError(error);
            }
            this.loading = false;
            this.editing = null;
        },
        async save(row, values) {
            try {
                await api("PUT", `/api/entries/${row.id}`, values);
                toast("Saved");
                dataChanged();
                await this.load();
            } catch (error) {
                toastError(error.message.includes("exists")
                    ? new Error(values.time ? "There's already an entry at that time." : "This day already has an all-day entry.")
                    : error);
            }
        },
        async remove(row) {
            try {
                const deleted = await api("DELETE", `/api/entries/${row.id}`);
                dataChanged();
                await this.load();
                // Undo puts it back (as a manual entry, with the same values).
                toast("Entry deleted", {
                    undo: async () => {
                        await api("POST", "/api/entries", {
                            tracker: deleted.tracker, date: deleted.date, time: deleted.time,
                            value: deleted.value, notes: deleted.notes,
                        });
                        dataChanged();
                        if (state.dayEditor) {
                            await this.load();
                        }
                    },
                });
            } catch (error) {
                toastError(error);
            }
        },
        async add(values) {
            try {
                await api("POST", "/api/entries", {
                    tracker: this.tracker.name, date: this.date, ...values,
                });
                dataChanged();
                await this.load();
                this.formKey += 1;
            } catch (error) {
                let message = "There's already an entry at that time. Pick another time or edit it.";
                if (!values.time) {
                    message = "A day can have one all-day entry. Edit that one, or give this one a time.";
                }
                toastError(error.message.includes("exists") ? new Error(message) : error);
            }
        },
        shift(days) {
            state.dayEditor = { ...state.dayEditor, date: addDays(this.date, days) };
        },
        close() {
            state.dayEditor = null;
        },
        /** Short facts about an imported activity, e.g. ["5.01 km", "30 min"]. */
        details(data) {
            if (!data) {
                return [];
            }
            const facts = [];
            if (data.distance_m) facts.push(`${formatNumber(data.distance_m / 1000)} km`);
            if (data.duration_s) facts.push(`${formatNumber(data.duration_s / 60, 0)} min`);
            if (data.elevation_m) facts.push(`${formatNumber(data.elevation_m, 0)} m climb`);
            if (data.avg_hr) facts.push(`${formatNumber(data.avg_hr, 0)} bpm`);
            if (data.calories) facts.push(`${formatNumber(data.calories, 0)} kcal`);
            return facts;
        },
        formatDate,
        formatTime,
        formatValue,
    },
    template: `
        <modal-window v-if="tracker" @close="close">
            <template #title>
                <div class="day_title" :style="{ '--rgb': rgb }">
                    <span class="badge"><app-icon :name="tracker.icon" /></span>
                    <div>
                        <h2>{{ tracker.name }}</h2>
                        <div class="day_nav">
                            <button class="icon_button small" @click="shift(-1)" aria-label="Day before">
                                <app-icon name="chevron-left" :size="16" />
                            </button>
                            <span>{{ formatDate(date, 'long') }}</span>
                            <button class="icon_button small" @click="shift(1)" aria-label="Day after">
                                <app-icon name="chevron-right" :size="16" />
                            </button>
                        </div>
                    </div>
                </div>
            </template>

            <div v-if="rows.length || isBoolean" class="day_summary">
                <span class="day_total">{{ formatValue(total, tracker) }}</span>
                <span v-if="rows.length" class="muted">{{ summary }}</span>
                <span v-else class="muted">Nothing logged, so this day counts as no.</span>
            </div>
            <p v-else-if="!loading" class="muted empty_line">Nothing logged on this day yet.</p>

            <ul v-if="rows.length" class="entry_list">
                <li v-for="row in rows" :key="row.id" class="entry_item" :class="{ editing: editing === row.id }">
                    <entry-form v-if="editing === row.id" :tracker="tracker" :entry="row" submit-label="Save"
                                cancelable @save="save(row, $event)" @cancel="editing = null" />

                    <template v-else>
                        <!-- The whole row opens the editor; the buttons are the keyboard way. -->
                        <div class="entry_view" @click="editing = row.id">
                            <span class="entry_time" :class="{ all_day: !row.time }">{{ formatTime(row.time) }}</span>
                            <div class="entry_main">
                                <span class="entry_value">{{ formatValue(row.value, tracker) }}</span>
                                <span v-if="row.notes" class="entry_notes">{{ row.notes }}</span>
                                <div v-if="row.source !== 'manual'" class="entry_source">
                                    <span class="source_tag">{{ row.source }}</span>
                                    <span v-for="fact in details(row.data)">{{ fact }}</span>
                                </div>
                            </div>
                        </div>
                        <span class="entry_actions">
                            <button class="icon_button small" @click="editing = row.id"
                                    aria-label="Edit entry" data-tip="Edit">
                                <app-icon name="pen" :size="16" />
                            </button>
                            <button class="icon_button small danger" @click="remove(row)"
                                    aria-label="Delete entry" data-tip="Delete">
                                <app-icon name="trash" :size="16" />
                            </button>
                        </span>
                    </template>
                </li>
            </ul>

            <!-- A yes/no day that's already "yes" needs nothing more added. -->
            <section v-if="!(isBoolean && total > 0)" class="add_entry">
                <h3 class="section_label">{{ isBoolean ? 'Mark this day done' : 'Add an entry' }}</h3>
                <entry-form :key="formKey + (hasAllDay ? '-timed' : '')" :tracker="tracker"
                            :submit-label="isBoolean ? 'Mark done' : 'Add'"
                            :needs-time="hasAllDay" @save="add" />
            </section>
        </modal-window>
    `,
};
