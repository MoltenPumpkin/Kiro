/*
===============================================================================
 views/TodayView.js  -  the Today page: log everything for a day, fast
===============================================================================

 Two layouts, switched with Cards / Cells at the top (the choice is
 remembered in this browser):

 Cards: one card per metric, with the control that suits its kind:

   Yes / No   one Mark done button. Tap it again to clear the day (a day
              without an entry counts as "no").
   Count      tap the card's big button to add one step (e.g. +1 glass);
              the minus button takes one back. A bar fills toward the goal.
   Number     type the value and press Enter (or Save).

 Every card also shows the last 14 days as a strip of squares, and the
 current streak.

 Cells: every metric as one small square, like a calendar square, with its
 icon on top. The square's color is that day's value (grey = nothing yet)
 and a small corner badge shows the number. Clicking a square logs: yes/no
 toggles done, a count adds one step, and a number (which needs typing)
 opens the day's popup. Right-click a square to open the popup for any
 metric. The arrows at the top move to earlier days, so a missed
 day can be filled in the same quick way. Each action shows a message with
 Undo where it can be undone.

 Data comes from GET /api/overview for the 14 days ending on the chosen
 date; logging uses POST /api/log (store.log in the backend).
===============================================================================
*/

import AppIcon from "../components/AppIcon.js";
import { api, withQuery } from "../api.js";
import { state, dataChanged, openDay, openMetric, toast, toastError } from "../store.js";
import {
    addDays, compactNumber, formatDate, formatNumber, formatValue, heatScale, hexToRgb, isDone, nowTime, relativeDay,
} from "../util.js";

const STRIP_DAYS = 14;

/** Where the Cards / Cells choice is remembered (the browser's localStorage). */
const LAYOUT_KEY = "kiro.todayLayout";

export default {
    name: "TodayView",
    components: { AppIcon },
    data() {
        return {
            state,
            date: state.today,
            overview: [],
            drafts: {},
            loading: true,
            layout: localStorage.getItem(LAYOUT_KEY) === "cells" ? "cells" : "cards",
            popped: null,          // the cell that just logged, for its little bounce
        };
    },
    computed: {
        isToday() {
            return this.date === state.today;
        },
        title() {
            return relativeDay(this.date, state.today);
        },
        /** Each metric with what its card needs. */
        cards() {
            return this.overview.map((tracker) => {
                const value = tracker.days[this.date] ?? null;
                const level = heatScale(tracker, Object.values(tracker.days));
                const goal = tracker.settings.goal;
                return {
                    tracker,
                    value,
                    level: level(value),
                    badge: this.badge(tracker, value),
                    cellTip: this.cellTip(tracker, value),
                    done: isDone(tracker.kind, value),
                    rgb: hexToRgb(tracker.color),
                    progress: goal ? Math.min(1, (value ?? 0) / goal) : null,
                    streak: tracker.stats.current_streak,
                    strip: Array.from({ length: STRIP_DAYS }, (_, i) => {
                        const day = addDays(this.date, i - STRIP_DAYS + 1);
                        const dayValue = tracker.days[day] ?? null;
                        return {
                            date: day,
                            level: level(dayValue),
                            tip: `${formatDate(day, "medium")}|${dayValue === null && tracker.kind !== "boolean"
                                ? "Nothing logged" : formatValue(dayValue, tracker)}`,
                        };
                    }),
                    latest: tracker.stats.latest,
                };
            });
        },
    },
    watch: {
        layout(value) {
            localStorage.setItem(LAYOUT_KEY, value);
        },
        date: "load",
        "state.version": "load",
        "state.today"(today, previous) {
            // Follow midnight if the page was showing "today".
            if (this.date === previous) {
                this.date = today;
            }
        },
    },
    created() {
        this.load();
    },
    methods: {
        /** The number in a cell's corner: a count or number, nothing for yes/no or empty. */
        badge(tracker, value) {
            if (tracker.kind === "boolean" || value === null || value === undefined) {
                return null;
            }
            return compactNumber(value);
        },
        /** A cell's tooltip: name, the day's value, and what a click does. */
        cellTip(tracker, value) {
            const shown = value === null && tracker.kind !== "boolean" ? "Nothing logged" : formatValue(value, tracker);
            let action = "Click to enter a value";
            if (tracker.kind === "boolean") {
                action = value > 0 ? "Click to undo" : "Click to mark done";
            } else if (tracker.kind === "count") {
                action = `Click to add ${formatNumber(tracker.settings.step)}${tracker.unit ? " " + tracker.unit : ""}`;
            }
            const name = tracker.name.charAt(0).toUpperCase() + tracker.name.slice(1);
            return `${name}|${shown}|${action}`;
        },
        /** Clicking a cell: the same quick log as that metric's card. */
        async tap(card) {
            const tracker = card.tracker;
            if (tracker.kind === "number") {
                openDay(tracker.name, this.date);
                return;
            }
            if (tracker.kind === "boolean") {
                await this.toggle(tracker, card.value);
            } else {
                await this.add(tracker);
            }
            // Restart the bounce even when the same cell is clicked twice quickly.
            this.popped = null;
            this.$nextTick(() => { this.popped = tracker.name; });
        },

        async load() {
            try {
                this.overview = await api("GET", withQuery("/api/overview", {
                    start: addDays(this.date, -(STRIP_DAYS - 1)), end: this.date, today: this.date,
                }));
            } catch (error) {
                toastError(error);
            }
            this.loading = false;
        },

        /** Send a quick log, show the new value at once, then refresh stats. */
        async log(tracker, mode, value, time = "") {
            const result = await api("POST", "/api/log", {
                tracker: tracker.name, date: this.date, mode, value, time,
            });
            const card = this.overview.find((t) => t.name === tracker.name);
            if (result.value === null) {
                delete card.days[this.date];
            } else {
                card.days[this.date] = result.value;
            }
            dataChanged();
            return result;
        },

        /** Count: add one step. Today's taps get the current time; past days none. */
        async add(tracker, direction = 1) {
            const step = tracker.settings.step * direction;
            const time = this.isToday && direction > 0 ? nowTime() : "";
            try {
                if (direction < 0) {
                    await this.removeLatest(tracker);
                    return;
                }
                const result = await this.log(tracker, "add", step, time);
                toast(`${tracker.name}: ${formatValue(result.value, tracker)}`, {
                    undo: () => this.log(tracker, "add", -step, time).catch(toastError),
                });
            } catch (error) {
                toastError(error);
            }
        },

        /** Count minus button: take one step off the day's latest entry. */
        async removeLatest(tracker) {
            const { entries } = await api("GET", withQuery("/api/entries", {
                tracker: tracker.name, start: this.date, end: this.date, limit: 1,
            }));
            if (!entries.length) {
                return;
            }
            const latest = entries[0];
            const step = tracker.settings.step;
            const result = await this.log(tracker, "add", -step, latest.time);
            toast(`${tracker.name}: ${formatValue(result.value ?? 0, tracker)}`, {
                undo: () => this.log(tracker, "add", step, latest.time).catch(toastError),
            });
        },

        /**
         Yes/No: one button. Tapping it marks the day "yes"; tapping it again
         clears the day, back to the default "no".
        */
        async toggle(tracker, current) {
            const wasDone = current > 0;
            try {
                await this.log(tracker, "set", wasDone ? null : 1);
                toast(`${tracker.name}: ${wasDone ? "no" : "yes"}`, {
                    undo: () => this.log(tracker, "set", wasDone ? 1 : null).catch(toastError),
                });
            } catch (error) {
                toastError(error);
            }
        },

        /** Number: save what was typed in the card's box. */
        async saveNumber(tracker) {
            const text = this.drafts[tracker.name];
            if (text === undefined || text === "") {
                return;
            }
            try {
                const result = await this.log(tracker, "set", Number(text));
                this.drafts[tracker.name] = "";
                toast(`${tracker.name}: ${formatValue(result.value, tracker)}`);
            } catch (error) {
                toastError(error);
            }
        },

        shift(days) {
            this.date = addDays(this.date, days);
        },
        goToday() {
            this.date = state.today;
        },
        openDay,
        openMetric,
        formatValue,
        formatNumber,
        formatDate,
    },
    template: `
        <section class="page">
            <header class="page_header">
                <div>
                    <h1>{{ title }}</h1>
                    <p class="muted">{{ formatDate(date, 'long') }}</p>
                </div>
                <div class="date_controls">
                    <!-- Cards or compact cells -->
                    <div class="segmented layout_switch" role="group" aria-label="Layout">
                        <button type="button" :class="{ chosen: layout === 'cards' }" :aria-pressed="layout === 'cards'"
                                @click="layout = 'cards'" data-tip="One card per metric">
                            <app-icon name="list" :size="16" /> Cards
                        </button>
                        <button type="button" :class="{ chosen: layout === 'cells' }" :aria-pressed="layout === 'cells'"
                                @click="layout = 'cells'" data-tip="Small squares, click to log">
                            <app-icon name="grid" :size="16" /> Cells
                        </button>
                    </div>
                    <!-- Day arrows, kept together on one line -->
                    <div class="day_arrows">
                    <button class="icon_button" @click="shift(-1)" aria-label="Previous day" data-tip="Previous day">
                        <app-icon name="chevron-left" />
                    </button>
                    <button class="button" :disabled="isToday" @click="goToday">Today</button>
                    <button class="icon_button" :disabled="isToday" @click="shift(1)" aria-label="Next day" data-tip="Next day">
                        <app-icon name="chevron-right" />
                    </button>
                    </div>
                </div>
            </header>

            <div v-if="!loading && !overview.length" class="empty_state">
                <app-icon name="sliders" :size="40" />
                <h2>Start by adding a metric</h2>
                <p class="muted">A metric is anything you want to track: a habit, a count, a measurement.</p>
                <button class="button primary" @click="openMetric()"><app-icon name="plus" :size="16" /> New metric</button>
            </div>

            <!-- Cells: one square per metric -->
            <div v-if="layout === 'cells' && overview.length" class="cell_grid">
                <div v-for="card in cards" :key="card.tracker.name" class="metric_cell_item" :style="{ '--rgb': card.rgb }">
                    <button class="metric_cell" :class="['l' + card.level, { done: card.done, pop: popped === card.tracker.name }]"
                            :data-tip="card.cellTip" :aria-label="card.cellTip.replaceAll('|', '. ')"
                            @click="tap(card)" @contextmenu.prevent="openDay(card.tracker.name, date)">
                        <app-icon :name="card.tracker.icon" :size="26" />
                        <span v-if="card.badge !== null" class="cell_badge">{{ card.badge }}</span>
                        <span v-else-if="card.tracker.kind === 'boolean' && card.done" class="cell_badge">
                            <app-icon name="check" :size="11" />
                        </span>
                    </button>
                    <span class="metric_cell_name">{{ card.tracker.name }}</span>
                </div>
                <div class="metric_cell_item">
                    <button class="metric_cell add_cell" @click="openMetric()" aria-label="New metric" data-tip="New metric">
                        <app-icon name="plus" :size="24" />
                    </button>
                    <span class="metric_cell_name">New</span>
                </div>
            </div>

            <div v-else class="card_grid">
                <article v-for="card in cards" :key="card.tracker.name" class="metric_card"
                         :class="{ done: card.done }" :style="{ '--rgb': card.rgb }">

                    <header class="metric_card_header">
                        <span class="badge"><app-icon :name="card.tracker.icon" /></span>
                        <div class="metric_card_title">
                            <h2>{{ card.tracker.name }}</h2>
                            <span v-if="card.streak > 1" class="streak" :data-tip="card.streak + ' days in a row'">
                                <app-icon name="flame" :size="14" /> {{ card.streak }}
                            </span>
                        </div>
                        <button class="icon_button small" @click="openDay(card.tracker.name, date)"
                                :aria-label="'Edit ' + card.tracker.name + ' entries'" data-tip="Edit entries">
                            <app-icon name="pen" :size="16" />
                        </button>
                    </header>

                    <!-- Yes / No: one toggle; an empty day means "no" -->
                    <button v-if="card.tracker.kind === 'boolean'" class="answer" :class="{ chosen: card.done }"
                            :aria-pressed="card.done" @click="toggle(card.tracker, card.value)">
                        <span class="answer_box"><app-icon name="check" :size="18" /></span>
                        {{ card.done ? 'Done' : 'Mark done' }}
                    </button>

                    <!-- Count -->
                    <div v-else-if="card.tracker.kind === 'count'" class="counter">
                        <button class="count_button" @click="add(card.tracker)"
                                :aria-label="'Add ' + card.tracker.settings.step + ' to ' + card.tracker.name">
                            <span class="count_value">{{ formatNumber(card.value ?? 0) }}</span>
                            <span class="count_unit">
                                <template v-if="card.tracker.settings.goal">of {{ formatNumber(card.tracker.settings.goal) }}&nbsp;</template>{{ card.tracker.unit }}
                            </span>
                            <span class="count_hint"><app-icon name="plus" :size="14" /> {{ formatNumber(card.tracker.settings.step) }}</span>
                        </button>
                        <button class="icon_button" :disabled="!card.value" @click="add(card.tracker, -1)"
                                :aria-label="'Take one off ' + card.tracker.name" data-tip="Take one off">
                            <app-icon name="minus" />
                        </button>
                    </div>

                    <!-- Number -->
                    <form v-else class="number_entry" @submit.prevent="saveNumber(card.tracker)">
                        <div class="number_now">
                            <span class="count_value">{{ card.value === null ? '–' : formatNumber(card.value) }}</span>
                            <span class="count_unit">{{ card.tracker.unit }}</span>
                        </div>
                        <div class="with_unit">
                            <input type="number" step="any" v-model="drafts[card.tracker.name]"
                                   :placeholder="card.latest ? 'Last: ' + formatNumber(card.latest.value) : 'Enter value'"
                                   :aria-label="card.tracker.name + ' value'">
                            <button class="button small primary" type="submit">Save</button>
                        </div>
                    </form>

                    <div v-if="card.progress !== null" class="progress" role="progressbar"
                         :aria-valuenow="Math.round(card.progress * 100)" aria-valuemin="0" aria-valuemax="100">
                        <span :style="{ width: (card.progress * 100) + '%' }"></span>
                    </div>

                    <div class="strip" aria-label="Last 14 days">
                        <button v-for="day in card.strip" :key="day.date" class="hcell"
                                :class="['l' + day.level, { today: day.date === date }]"
                                :data-tip="day.tip" :aria-label="day.tip.replace('|', ': ')"
                                @click="openDay(card.tracker.name, day.date)"></button>
                    </div>
                </article>

                <button v-if="overview.length" class="metric_card add_card" @click="openMetric()">
                    <app-icon name="plus" :size="28" />
                    <span>New metric</span>
                </button>
            </div>
        </section>
    `,
};
