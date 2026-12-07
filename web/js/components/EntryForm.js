/*
===============================================================================
 components/EntryForm.js  -  the small form for one entry: value, time, notes
===============================================================================

 Used twice by the day editor (components/DayEditor.js): at the bottom to
 add an entry, and in place of a row when that row is being edited.

     <entry-form :tracker="tracker" :entry="row" submit-label="Save"
                 cancelable @save="..." @cancel="..." />

 Props:
   tracker       the metric (its kind decides Yes/No buttons or a number box)
   entry         the entry being edited, or null for a new one
   submitLabel   text on the main button ("Add", "Save")
   cancelable    show a Cancel button (for editing)
   needsTime     start with the time box showing the current time. The day
                 editor sets it when the day already has an all-day entry,
                 since the database allows one per metric per day.

 Emits "save" with { time, value, notes } and "cancel".

 A yes/no metric has no value to choose: an entry means "yes" (a day
 without one is "no"), so its form is just the optional time and note.

 Time is optional: an entry without one counts for the whole day, which is
 what most entries are. So the time box is hidden behind an "Add time"
 button instead of showing an empty --:-- box every time.
===============================================================================
*/

import AppIcon from "./AppIcon.js";
import { nowTime } from "../util.js";

export default {
    name: "EntryForm",
    components: { AppIcon },
    props: {
        tracker: { type: Object, required: true },
        entry: { type: Object, default: null },
        submitLabel: { type: String, default: "Add" },
        cancelable: { type: Boolean, default: false },
        needsTime: { type: Boolean, default: false },
    },
    emits: ["save", "cancel"],
    data() {
        const entry = this.entry;
        let value = "";
        if (entry && entry.value !== null) {
            value = String(entry.value);
        } else if (this.tracker.kind === "boolean") {
            value = "1";            // an entry of a yes/no metric means "yes"
        } else if (!entry && this.tracker.kind === "count") {
            value = String(this.tracker.settings.step ?? 1);
        }
        return {
            form: {
                value,
                // The time box shows hours and minutes only ("08:30").
                time: entry?.time ? entry.time.slice(0, 5) : (this.needsTime ? nowTime().slice(0, 5) : ""),
                hasTime: Boolean(entry?.time) || (!entry && this.needsTime),
                notes: entry?.notes ?? "",
            },
        };
    },
    computed: {
        isBoolean() {
            return this.tracker.kind === "boolean";
        },
    },
    mounted() {
        // When editing, put the cursor straight in the value box.
        if (this.entry) {
            this.$refs.value?.select();
        }
    },
    methods: {
        /** Show the time box, starting at the current time. */
        addTime() {
            this.form.hasTime = true;
            this.form.time = nowTime().slice(0, 5);
            this.$nextTick(() => this.$refs.time?.focus());
        },
        submit() {
            const form = this.form;
            let time = form.hasTime ? form.time : "";
            // An unchanged time keeps its seconds ("22:32:21"), so it still
            // matches the stored entry and never clashes with a neighbour.
            const original = this.entry?.time;
            if (original && time === original.slice(0, 5)) {
                time = original;
            }
            this.$emit("save", { time, value: form.value, notes: form.notes.trim() });
        },
    },
    template: `
        <form class="entry_form" @submit.prevent="submit">
            <div class="entry_form_row">
                <!-- Value: a number with its unit inside the box (yes/no metrics have none) -->
                <label v-if="!isBoolean" class="input_unit">
                    <input ref="value" type="number" step="any" v-model="form.value" required
                           placeholder="Value" aria-label="Value">
                    <span v-if="tracker.unit">{{ tracker.unit }}</span>
                </label>

                <!-- Time: "Add time" until one is wanted -->
                <div v-if="form.hasTime" class="time_field">
                    <input ref="time" type="time" v-model="form.time" required aria-label="Time">
                    <button type="button" class="icon_button small" @click="form.hasTime = false"
                            aria-label="Remove the time (whole day)" data-tip="Whole day instead">
                        <app-icon name="x" :size="14" />
                    </button>
                </div>
                <button v-else type="button" class="chip_button" @click="addTime">
                    <app-icon name="clock" :size="16" /> Add time
                </button>

                <!-- Yes/no: the note fits on this row, beside the time -->
                <input v-if="isBoolean" class="notes_input" v-model="form.notes" maxlength="500"
                       placeholder="Note (optional)" aria-label="Note">
            </div>

            <div class="entry_form_row">
                <input v-if="!isBoolean" class="notes_input" v-model="form.notes" maxlength="500"
                       placeholder="Note (optional)" aria-label="Note">
                <span class="entry_form_buttons">
                    <button v-if="cancelable" type="button" class="button small" @click="$emit('cancel')">Cancel</button>
                    <button type="submit" class="button small primary">
                        <app-icon v-if="!entry" :name="isBoolean ? 'check' : 'plus'" :size="16" /> {{ submitLabel }}
                    </button>
                </span>
            </div>
        </form>
    `,
};
