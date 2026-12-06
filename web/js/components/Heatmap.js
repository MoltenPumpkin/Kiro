/*
===============================================================================
 components/Heatmap.js  -  a year of one metric, one square per day
===============================================================================

     <year-heatmap :tracker="t" :year="2026" :days="{...}" :today="..." />

 Like a GitHub contribution graph: each column is a week, each row a
 weekday, so the days line up by weekday. Stronger color = a bigger day
 (see heatScale in util.js for how "bigger" is decided). Hover a square for
 its date and value; click it to open that day.

 The color is the metric's own, set as --rgb on the wrapper; styles.css
 turns levels l1-l4 into stronger shades of it. Empty days are neutral grey,
 so color always means "something was logged".
===============================================================================
*/

import { WEEK_START, addDays, formatDate, formatValue, heatScale, hexToRgb, parseIso, isoDate } from "../util.js";
import { openDay } from "../store.js";

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];

export default {
    name: "YearHeatmap",
    props: {
        tracker: { type: Object, required: true },
        year: { type: Number, required: true },
        days: { type: Object, required: true },
        today: { type: String, required: true },
    },
    computed: {
        /** Every square, in order: whole weeks from before Jan 1 to after Dec 31. */
        cells() {
            const first = new Date(this.year, 0, 1);
            const start = addDays(isoDate(first), -((first.getDay() - WEEK_START + 7) % 7));
            const end = `${this.year}-12-31`;
            const level = heatScale(this.tracker, Object.values(this.days));

            const cells = [];
            for (let day = start; day <= end || cells.length % 7; day = addDays(day, 1)) {
                const inYear = day.startsWith(String(this.year));
                const value = this.days[day] ?? null;
                cells.push({
                    date: day,
                    inYear,
                    value,
                    level: level(value),
                    no: this.tracker.kind === "boolean" && value === 0,
                    future: day > this.today,
                    isToday: day === this.today,
                    tip: `${formatDate(day, "year")}|${value === null ? "Nothing logged" : formatValue(value, this.tracker)}`,
                });
            }
            return cells;
        },
        /** Month names, placed above the first week that has the 1st in it. */
        monthLabels() {
            const labels = [];
            this.cells.forEach((cell, index) => {
                if (cell.inYear && cell.date.endsWith("-01")) {
                    labels.push({ text: MONTHS[parseIso(cell.date).getMonth()], column: Math.floor(index / 7) + 1 });
                }
            });
            return labels;
        },
        /** Every other weekday name down the left side, in calendar order. */
        weekdayLabels() {
            return [1, 3, 5].map((row) => ({ text: WEEKDAYS[(row + WEEK_START) % 7], row: row + 1 }));
        },
        weeks() {
            return this.cells.length / 7;
        },
        rgb() {
            return hexToRgb(this.tracker.color);
        },
        isBoolean() {
            return this.tracker.kind === "boolean" || this.tracker.settings.color_by === "presence";
        },
    },
    /*
     On a narrow screen the year doesn't fit and scrolls sideways. Start it
     scrolled to the far right so the latest weeks show first.
    */
    mounted() {
        const box = this.$refs.scroll;
        box.scrollLeft = box.scrollWidth;
    },
    methods: {
        open(cell) {
            openDay(this.tracker.name, cell.date);
        },
    },
    template: `
        <div class="heatmap" :style="{ '--rgb': rgb, '--weeks': weeks }">
            <div class="heatmap_scroll" ref="scroll">
                <div class="heatmap_months" aria-hidden="true">
                    <span v-for="label in monthLabels" :style="{ gridColumn: label.column }">{{ label.text }}</span>
                </div>
                <div class="heatmap_body">
                    <div class="heatmap_weekdays" aria-hidden="true">
                        <span v-for="label in weekdayLabels" :style="{ gridRow: label.row }">{{ label.text }}</span>
                    </div>
                    <div class="heatmap_grid">
                        <template v-for="cell in cells" :key="cell.date">
                            <button v-if="cell.inYear" class="hcell"
                                    :class="['l' + cell.level, { no: cell.no, future: cell.future, today: cell.isToday }]"
                                    :data-tip="cell.tip" :aria-label="cell.tip.replace('|', ': ')"
                                    @click="open(cell)"></button>
                            <span v-else class="hcell blank"></span>
                        </template>
                    </div>
                </div>
            </div>

            <div class="legend" aria-hidden="true">
                <template v-if="isBoolean">
                    <span class="hcell l0"></span> Not logged
                    <span v-if="tracker.kind === 'boolean'" class="hcell l0 no"></span>
                    <template v-if="tracker.kind === 'boolean'">No</template>
                    <span class="hcell l4"></span> {{ tracker.kind === 'boolean' ? 'Yes' : 'Logged' }}
                </template>
                <template v-else>
                    Less
                    <span v-for="n in 5" class="hcell" :class="'l' + (n - 1)"></span>
                    More
                </template>
            </div>
        </div>
    `,
};
