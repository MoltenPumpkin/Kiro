/*
===============================================================================
 components/MonthGrid.js  -  a year as 12 month calendars, numbers inside
===============================================================================

     <month-grid :tracker="t" :year="2026" :days="{...}" :today="..." />

 Used instead of the heatmap when a metric's "Show numbers on the
 calendar" setting is on: the cells are big enough to hold each day's
 value. Colors follow the same heat levels as the heatmap. The number's
 color is picked for contrast with its cell (dark text on strong colors),
 never the metric's own color, so it's always readable.
===============================================================================
*/

import AppIcon from "./AppIcon.js";
import { WEEK_START, compactNumber, formatDate, formatValue, heatScale, hexToRgb } from "../util.js";
import { openDay } from "../store.js";

const LETTERS = ["S", "M", "T", "W", "T", "F", "S"];

export default {
    name: "MonthGrid",
    components: { AppIcon },
    props: {
        tracker: { type: Object, required: true },
        year: { type: Number, required: true },
        days: { type: Object, required: true },
        today: { type: String, required: true },
    },
    computed: {
        /** Weekday letters across the top, starting on WEEK_START. */
        letters() {
            return LETTERS.map((_, i) => LETTERS[(i + WEEK_START) % 7]);
        },
        /** 12 months, each with its blank lead-in squares and its days. */
        months() {
            const level = heatScale(this.tracker, Object.values(this.days));
            const months = [];
            for (let month = 0; month < 12; month += 1) {
                const first = new Date(this.year, month, 1);
                const count = new Date(this.year, month + 1, 0).getDate();
                const days = [];
                for (let day = 1; day <= count; day += 1) {
                    const date = `${this.year}-${String(month + 1).padStart(2, "0")}-${String(day).padStart(2, "0")}`;
                    const value = this.days[date] ?? null;
                    days.push({
                        date, day, value,
                        level: level(value),
                        future: date > this.today,
                        isToday: date === this.today,
                        tip: `${formatDate(date, "year")}|${value === null && this.tracker.kind !== "boolean" ? "Nothing logged" : formatValue(value, this.tracker)}`,
                    });
                }
                months.push({
                    name: first.toLocaleDateString(undefined, { month: "long" }),
                    blanks: (first.getDay() - WEEK_START + 7) % 7,
                    days,
                });
            }
            return months;
        },
        rgb() {
            return hexToRgb(this.tracker.color);
        },
    },
    methods: {
        open(day) {
            openDay(this.tracker.name, day.date);
        },
        label(value) {
            return compactNumber(value);
        },
    },
    template: `
        <div class="month_grid" :style="{ '--rgb': rgb }">
            <div v-for="month in months" :key="month.name" class="month">
                <div class="month_name">{{ month.name }}</div>
                <div class="month_cells">
                    <span v-for="letter in letters" class="weekday_letter" aria-hidden="true">{{ letter }}</span>
                    <span v-for="n in month.blanks" class="mcell blank"></span>
                    <button v-for="day in month.days" :key="day.date" class="mcell"
                            :class="['l' + day.level, { future: day.future, today: day.isToday }]"
                            :data-tip="day.tip" :aria-label="day.tip.replace('|', ': ')" @click="open(day)">
                        <span class="mcell_day">{{ day.day }}</span>
                        <!-- Yes/no: a tick on "yes" days; "no" days stay empty. -->
                        <span v-if="tracker.kind === 'boolean' ? day.value > 0 : day.value !== null" class="mcell_value">
                            <app-icon v-if="tracker.kind === 'boolean'" name="check" :size="14" />
                            <template v-else>{{ label(day.value) }}</template>
                        </span>
                    </button>
                </div>
            </div>
        </div>
    `,
};
