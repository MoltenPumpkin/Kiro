/*
===============================================================================
 components/DayEditor.js  -  the popup for one metric on one day
===============================================================================

 Opened by clicking a calendar square, or the pencil on a Today card
 (store.openDay). Lists that day's entries, each editable: time, value
 (a Yes/No choice for yes/no metrics) and notes, then Save or Delete.
 A row at the bottom adds a new entry. The arrows step to the day before
 or after without closing.

 Entries imported from Strava, Garmin or files show where they came from,
 with their details (distance, time, heart rate ...) from the entry's data.
 Every save calls dataChanged(), so the page behind updates straight away.
===============================================================================
*/

import AppIcon from "./AppIcon.js";
import ModalWindow from "./Modal.js";
import { api, withQuery } from "../api.js";
import { state, trackerByName, dataChanged, toast, toastError } from "../store.js";
import { addDays, formatDate, formatNumber, hexToRgb } from "../util.js";

/** An entry -> the editable copy shown in a row. */
function toRow(entry) {
    return {
        ...entry,
        editValue: entry.value === null ? "" : String(entry.value),
        editTime: entry.time,
        editNotes: entry.notes ?? "",
    };
}

export default {
    name: "DayEditor",
    components: { AppIcon, ModalWindow },
    data() {
        return { state, rows: [], loading: true, adding: this.blankEntry() };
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
        isBoolean() {
            return this.tracker?.kind === "boolean";
        },
    },
    watch: {
        date: { handler: "load", immediate: true },
    },
    methods: {
        blankEntry() {
            const kind = trackerByName(state.dayEditor?.tracker)?.kind;
            return { time: "", value: kind === "number" ? "" : "1", notes: "" };
        },
        async load() {
            this.loading = true;
            try {
                const result = await api("GET", withQuery("/api/entries", {
                    tracker: state.dayEditor.tracker, start: this.date, end: this.date, order: "asc",
                }));
                this.rows = result.entries.map(toRow);
            } catch (error) {
                toastError(error);
            }
            this.loading = false;
            this.adding = this.blankEntry();
        },
        /** Has this row been changed since it was loaded? */
        isDirty(row) {
            return row.editTime !== row.time || row.editNotes !== (row.notes ?? "")
                || row.editValue !== (row.value === null ? "" : String(row.value));
        },
        async save(row) {
            try {
                await api("PUT", `/api/entries/${row.id}`, {
                    time: row.editTime, value: row.editValue, notes: row.editNotes,
                });
                toast("Saved");
                dataChanged();
                await this.load();
            } catch (error) {
                toastError(error.message.includes("exists")
                    ? new Error("There's already an entry at that time.") : error);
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
        async add() {
            try {
                await api("POST", "/api/entries", {
                    tracker: this.tracker.name, date: this.date, ...this.adding,
                });
                dataChanged();
                await this.load();
            } catch (error) {
                toastError(error.message.includes("exists")
                    ? new Error("There's already an entry at that time. Pick another time or edit it.") : error);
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

            <p v-if="!loading && !rows.length" class="muted empty_line">Nothing logged on this day yet.</p>

            <div v-if="rows.length" class="entry_table">
                <div class="entry_row labels">
                    <span>Time</span><span>Value</span><span>Notes</span><span></span>
                </div>
                <div v-for="row in rows" :key="row.id" class="entry_block">
                    <div class="entry_row">
                        <input type="time" v-model="row.editTime" :step="row.editTime.length > 5 ? 1 : 60" aria-label="Time">
                        <select v-if="isBoolean" v-model="row.editValue" aria-label="Value">
                            <option value="1">Yes</option>
                            <option value="0">No</option>
                        </select>
                        <div v-else class="with_unit">
                            <input type="number" step="any" v-model="row.editValue" aria-label="Value">
                            <span v-if="tracker.unit" class="unit">{{ tracker.unit }}</span>
                        </div>
                        <input v-model="row.editNotes" placeholder="Notes" aria-label="Notes">
                        <span class="row_buttons">
                            <button class="button small primary" :disabled="!isDirty(row)" @click="save(row)">Save</button>
                            <button class="icon_button small danger" @click="remove(row)" aria-label="Delete entry"
                                    data-tip="Delete">
                                <app-icon name="trash" :size="16" />
                            </button>
                        </span>
                    </div>
                    <div v-if="row.source !== 'manual'" class="entry_source">
                        <span class="source_tag">{{ row.source }}</span>
                        <span v-for="fact in details(row.data)">{{ fact }}</span>
                    </div>
                </div>
            </div>

            <form class="entry_row add_row" @submit.prevent="add">
                <input type="time" v-model="adding.time" aria-label="Time for new entry">
                <select v-if="isBoolean" v-model="adding.value" aria-label="Value for new entry">
                    <option value="1">Yes</option>
                    <option value="0">No</option>
                </select>
                <div v-else class="with_unit">
                    <input type="number" step="any" v-model="adding.value" placeholder="Value" aria-label="Value for new entry">
                    <span v-if="tracker.unit" class="unit">{{ tracker.unit }}</span>
                </div>
                <input v-model="adding.notes" placeholder="Notes" aria-label="Notes for new entry">
                <button class="button small primary" type="submit">
                    <app-icon name="plus" :size="16" /> Add
                </button>
            </form>
            <p class="muted hint_line">Leave the time empty for an entry that covers the whole day.</p>
        </modal-window>
    `,
};
