/*
===============================================================================
 components/MetricEditor.js  -  create or edit a metric
===============================================================================

 Opened with store.openMetric() (new) or openMetric(tracker) (edit). Every
 setting of a metric is here:

   Name, Kind      yes/no, count or number (see util.js KINDS)
   Unit            shown after numbers ("kg", "glasses")
   Icon, Color     how it looks everywhere
   Daily value     how several entries on one day combine (sum, average...)
   Goal            a daily target; counts show progress toward it, and the
                   calendar's strongest color means "goal reached"
   Step            how much one tap on the Today page adds (counts)
   Show numbers    the calendar shows each day's number in its square
                   (a month-by-month layout) instead of a compact heatmap
   Color by        stronger color for bigger days, or the same color for
                   every logged day

 The badge beside the name previews the icon and color as you pick them. Renaming a metric
 keeps all its entries (the backend moves them to the new name).
===============================================================================
*/

import AppIcon from "./AppIcon.js";
import ModalWindow from "./Modal.js";
import { api } from "../api.js";
import { METRIC_ICONS } from "../icons.js";
import { state, loadTrackers, dataChanged, toast, toastError } from "../store.js";
import { AGGREGATES, DEFAULT_AGGREGATE, KINDS, PRESET_COLORS, hexToRgb, nextColor } from "../util.js";

/** Which daily-value choices make sense for each kind. */
const AGGREGATE_CHOICES = {
    count: ["sum", "max", "count"],
    number: ["avg", "last", "min", "max", "sum"],
};

const UNIT_SUGGESTIONS = ["kg", "lb", "km", "mi", "min", "h", "steps", "glasses", "pages", "kcal", "ml", "$"];

export default {
    name: "MetricEditor",
    components: { AppIcon, ModalWindow },
    data() {
        const tracker = state.metricEditor.tracker;
        const settings = tracker?.settings ?? {};
        return {
            original: tracker?.name ?? null,
            form: {
                name: tracker?.name ?? "",
                kind: tracker?.kind ?? "count",
                unit: tracker?.unit ?? "",
                icon: tracker?.icon ?? "check",
                color: tracker?.color ?? nextColor(state.trackers),
                aggregate: settings.aggregate ?? "sum",
                goal: settings.goal ?? "",
                step: settings.step ?? 1,
                show_values: settings.show_values ?? false,
                color_by: settings.color_by ?? "value",
            },
            saving: false,
            KINDS, AGGREGATES, PRESET_COLORS, UNIT_SUGGESTIONS,
            icons: Object.keys(METRIC_ICONS),
        };
    },
    computed: {
        isNew() {
            return this.original === null;
        },
        tracker() {
            return state.metricEditor.tracker;
        },
        aggregateChoices() {
            return AGGREGATE_CHOICES[this.form.kind] ?? [];
        },
        rgb() {
            return hexToRgb(this.form.color);
        },
        /** A color picked with the custom picker, not one of the presets. */
        isCustomColor() {
            return !PRESET_COLORS.includes(this.form.color.toLowerCase());
        },
    },
    watch: {
        // Choosing another kind switches to that kind's usual way of combining
        // a day's entries (counts add up, numbers average), like the backend.
        "form.kind"(kind) {
            this.form.aggregate = DEFAULT_AGGREGATE[kind];
        },
    },
    methods: {
        close() {
            state.metricEditor = null;
        },
        async save() {
            const form = this.form;
            const body = {
                name: form.name.trim().toLowerCase(),
                kind: form.kind,
                unit: form.kind === "boolean" ? "" : form.unit.trim(),
                icon: form.icon,
                color: form.color,
                settings: {
                    aggregate: form.kind === "boolean" ? null : form.aggregate,
                    goal: form.kind === "boolean" || form.goal === "" ? null : form.goal,
                    step: form.step || 1,
                    show_values: form.show_values,
                    color_by: form.color_by,
                },
            };
            this.saving = true;
            try {
                if (this.isNew) {
                    await api("POST", "/api/trackers", body);
                } else {
                    await api("PUT", `/api/trackers/${encodeURIComponent(this.original)}`, body);
                }
                await loadTrackers();
                dataChanged();
                toast(this.isNew ? `Added ${body.name}` : "Saved");
                this.close();
            } catch (error) {
                toastError(error.message.includes("exists")
                    ? new Error(`There's already a metric called "${body.name}".`) : error);
            }
            this.saving = false;
        },
        async remove() {
            const count = this.tracker.entries;
            const question = count
                ? `Delete "${this.original}" and all ${count} of its entries? This can't be undone.`
                : `Delete "${this.original}"?`;
            if (!confirm(question)) {
                return;
            }
            try {
                await api("DELETE", `/api/trackers/${encodeURIComponent(this.original)}`);
                await loadTrackers();
                dataChanged();
                toast(`Deleted ${this.original}`);
                this.close();
            } catch (error) {
                toastError(error);
            }
        },
    },
    template: `
        <modal-window :title="isNew ? 'New metric' : 'Edit metric'" wide @close="close">
            <form id="metric_form" class="metric_editor" :style="{ '--rgb': rgb }" @submit.prevent="save">

                <!-- Name, with a badge previewing the chosen icon and color -->
                <div class="name_row">
                    <span class="badge large" aria-hidden="true"><app-icon :name="form.icon" :size="24" /></span>
                    <label class="field grow">
                        <span>Name</span>
                        <input v-model="form.name" maxlength="40" required placeholder="e.g. water, weight, meditate">
                    </label>
                </div>

                <section class="form_section">
                    <h3 class="section_label">Type</h3>
                    <div class="kind_choices" role="radiogroup" aria-label="Kind of metric">
                        <label v-for="kind in KINDS" class="kind_choice" :class="{ selected: form.kind === kind.id }">
                            <input type="radio" name="kind" :value="kind.id" v-model="form.kind">
                            <span class="kind_icon"><app-icon :name="kind.icon" :size="18" /></span>
                            <span class="kind_text">
                                <strong>{{ kind.label }}</strong>
                                <span class="muted">{{ kind.hint }}</span>
                            </span>
                        </label>
                    </div>
                </section>

                <section v-if="form.kind !== 'boolean'" class="form_section">
                    <h3 class="section_label">Details</h3>
                    <div class="details_grid">
                        <label class="field">
                            <span>Unit</span>
                            <input v-model="form.unit" list="unit_list" maxlength="12" placeholder="glasses, kg, km ...">
                            <datalist id="unit_list"><option v-for="unit in UNIT_SUGGESTIONS" :value="unit"></option></datalist>
                        </label>
                        <label class="field">
                            <span>Daily goal</span>
                            <input type="number" step="any" min="0" v-model="form.goal" placeholder="None">
                        </label>
                        <label v-if="form.kind === 'count'" class="field">
                            <span>One tap adds</span>
                            <input type="number" step="any" min="0" v-model.number="form.step">
                        </label>
                        <label class="field">
                            <span>A day's entries</span>
                            <select v-model="form.aggregate">
                                <option v-for="choice in aggregateChoices" :value="choice">{{ AGGREGATES[choice] }}</option>
                            </select>
                        </label>
                    </div>
                </section>

                <section class="form_section">
                    <h3 class="section_label">Look</h3>
                    <div class="color_picker" role="group" aria-label="Color">
                        <button v-for="color in PRESET_COLORS" type="button" class="swatch"
                                :class="{ selected: form.color.toLowerCase() === color }" :style="{ background: color }"
                                :aria-label="'Color ' + color" :aria-pressed="form.color.toLowerCase() === color"
                                @click="form.color = color"></button>
                        <!-- Any other color: a rainbow swatch over the browser's color picker -->
                        <label class="swatch custom_swatch" :class="{ selected: isCustomColor }" data-tip="Any color"
                               :style="isCustomColor ? { background: form.color } : null">
                            <input type="color" v-model="form.color" aria-label="Pick any color">
                        </label>
                    </div>
                    <div class="icon_picker" role="group" aria-label="Icon">
                        <button v-for="icon in icons" type="button" class="icon_choice"
                                :class="{ selected: form.icon === icon }" :data-tip="icon"
                                :aria-label="icon" :aria-pressed="form.icon === icon" @click="form.icon = icon">
                            <app-icon :name="icon" :size="20" />
                        </button>
                    </div>
                </section>

                <section class="form_section">
                    <h3 class="section_label">Calendar</h3>
                    <label class="switch_row">
                        <span class="switch_text">
                            <strong>Show numbers</strong>
                            <span class="muted">Write each day's value in its square.</span>
                        </span>
                        <input type="checkbox" class="switch" v-model="form.show_values">
                    </label>
                    <label v-if="form.kind !== 'boolean'" class="switch_row">
                        <span class="switch_text">
                            <strong>One color for every logged day</strong>
                            <span class="muted">Instead of stronger colors for bigger days.</span>
                        </span>
                        <input type="checkbox" class="switch" :checked="form.color_by === 'presence'"
                               @change="form.color_by = $event.target.checked ? 'presence' : 'value'">
                    </label>
                </section>
            </form>

            <template #footer>
                <button v-if="!isNew" class="button danger" type="button" @click="remove">
                    <app-icon name="trash" :size="16" /> Delete
                </button>
                <span class="spacer"></span>
                <button class="button" type="button" @click="close">Cancel</button>
                <button class="button primary" type="submit" form="metric_form" :disabled="saving">
                    {{ isNew ? 'Create metric' : 'Save' }}
                </button>
            </template>
        </modal-window>
    `,
};
