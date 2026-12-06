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

 A live preview shows the Today card as you change things. Renaming a metric
 keeps all its entries (the backend moves them to the new name).
===============================================================================
*/

import AppIcon from "./AppIcon.js";
import ModalWindow from "./Modal.js";
import { api } from "../api.js";
import { METRIC_ICONS } from "../icons.js";
import { state, loadTrackers, dataChanged, toast, toastError } from "../store.js";
import { AGGREGATES, KINDS, PRESET_COLORS, hexToRgb, nextColor } from "../util.js";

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
    },
    watch: {
        // A new kind starts on that kind's usual daily value.
        "form.kind"(kind) {
            if (!this.aggregateChoices.includes(this.form.aggregate)) {
                this.form.aggregate = kind === "number" ? "avg" : "sum";
            }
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
            <form id="metric_form" class="metric_editor" @submit.prevent="save">

                <!-- Live preview of the Today card -->
                <div class="preview_card" :style="{ '--rgb': rgb }" aria-hidden="true">
                    <span class="badge large"><app-icon :name="form.icon" :size="26" /></span>
                    <div>
                        <div class="preview_name">{{ form.name || 'Name' }}</div>
                        <div class="muted">
                            {{ KINDS.find(k => k.id === form.kind).label }}<template v-if="form.unit && form.kind !== 'boolean'"> · {{ form.unit }}</template>
                        </div>
                    </div>
                </div>

                <label class="field">
                    <span>Name</span>
                    <input v-model="form.name" maxlength="40" required placeholder="e.g. water, weight, meditate">
                </label>

                <fieldset class="field">
                    <legend>What kind of metric?</legend>
                    <div class="kind_choices">
                        <label v-for="kind in KINDS" class="kind_choice" :class="{ selected: form.kind === kind.id }">
                            <input type="radio" name="kind" :value="kind.id" v-model="form.kind">
                            <strong>{{ kind.label }}</strong>
                            <span class="muted">{{ kind.hint }}</span>
                        </label>
                    </div>
                </fieldset>

                <div v-if="form.kind !== 'boolean'" class="field_row">
                    <label class="field">
                        <span>Unit</span>
                        <input v-model="form.unit" list="unit_list" maxlength="12" placeholder="optional">
                        <datalist id="unit_list"><option v-for="unit in UNIT_SUGGESTIONS" :value="unit"></option></datalist>
                    </label>
                    <label class="field">
                        <span>Daily goal</span>
                        <input type="number" step="any" min="0" v-model="form.goal" placeholder="optional">
                    </label>
                    <label v-if="form.kind === 'count'" class="field">
                        <span>One tap adds</span>
                        <input type="number" step="any" min="0" v-model.number="form.step">
                    </label>
                    <label class="field">
                        <span>Several entries in a day</span>
                        <select v-model="form.aggregate">
                            <option v-for="choice in aggregateChoices" :value="choice">{{ AGGREGATES[choice] }}</option>
                        </select>
                    </label>
                </div>

                <fieldset class="field">
                    <legend>Icon</legend>
                    <div class="icon_picker" :style="{ '--rgb': rgb }">
                        <button v-for="icon in icons" type="button" class="icon_choice"
                                :class="{ selected: form.icon === icon }" :data-tip="icon"
                                :aria-label="icon" :aria-pressed="form.icon === icon" @click="form.icon = icon">
                            <app-icon :name="icon" />
                        </button>
                    </div>
                </fieldset>

                <fieldset class="field">
                    <legend>Color</legend>
                    <div class="color_picker">
                        <button v-for="color in PRESET_COLORS" type="button" class="swatch"
                                :class="{ selected: form.color === color }" :style="{ background: color }"
                                :aria-label="'Color ' + color" @click="form.color = color"></button>
                        <label class="custom_color" data-tip="Any color">
                            <input type="color" v-model="form.color" aria-label="Pick any color">
                        </label>
                    </div>
                </fieldset>

                <fieldset class="field">
                    <legend>Calendar</legend>
                    <label class="toggle">
                        <input type="checkbox" v-model="form.show_values">
                        <span>Show each day's number in its square</span>
                    </label>
                    <label v-if="form.kind !== 'boolean'" class="toggle">
                        <input type="checkbox" :checked="form.color_by === 'presence'"
                               @change="form.color_by = $event.target.checked ? 'presence' : 'value'">
                        <span>Same color for every logged day (instead of stronger for bigger days)</span>
                    </label>
                </fieldset>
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
