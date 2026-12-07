<script setup>
import { computed } from "vue";

import { heatLevel, hexToRgb, scaleTop } from "../heat.js";
import { monthLabels, weekColumns } from "../quilt.js";

const props = defineProps({
  year: { type: Number, required: true },
  days: { type: Object, default: () => ({}) },       // "YYYY-MM-DD" -> value
  color: { type: String, default: "#338ced" },
  showNumbers: { type: Boolean, default: false },
});
const emit = defineEmits(["pick"]);

const weeks = computed(() => weekColumns(props.year, 0));
const labels = computed(() => monthLabels(props.year, 0));
const weekdays = [{ text: "Mon", row: 2 }, { text: "Wed", row: 4 }, { text: "Fri", row: 6 }];
const rgb = computed(() => hexToRgb(props.color));
const top = computed(() => scaleTop(Object.values(props.days)));

function valueOf(date) {
  return props.days[date] ?? null;
}
function labelOf(date) {
  return `${date}: ${valueOf(date) ?? "nothing"}`;
}
function numberOf(date) {
  const value = valueOf(date);
  return props.showNumbers && value > 0 ? value : "";
}
</script>

<template>
  <div class="quilt" :style="{ '--weeks': weeks.length, '--rgb': rgb }">
    <div class="months" aria-hidden="true">
      <span v-for="label in labels" :key="label.text" :style="{ gridColumn: label.column }">{{ label.text }}</span>
    </div>
    <div class="weekdays" aria-hidden="true">
      <span v-for="label in weekdays" :key="label.text" :style="{ gridRow: label.row }">{{ label.text }}</span>
    </div>
    <div class="weeks">
      <div v-for="(week, index) in weeks" :key="index" class="week">
        <template v-for="(date, row) in week" :key="row">
          <button v-if="date" class="day" :class="'l' + heatLevel(valueOf(date), top)" :data-date="date"
                  :aria-label="labelOf(date)" :title="labelOf(date)" @click="emit('pick', date)">{{ numberOf(date) }}</button>
          <span v-else class="day blank"></span>
        </template>
      </div>
    </div>
    <p class="legend">
      Less
      <span v-for="n in 5" :key="n" class="swatch" :class="'l' + (n - 1)"></span>
      More
    </p>
  </div>
</template>

<style scoped>
.quilt {
  display: grid;
  grid-template-columns: 2.5rem 1fr;
  grid-template-rows: auto 1fr;
  gap: 4px;
  overflow-x: auto;
}
.months {
  grid-column: 2;
  display: grid;
  grid-template-columns: repeat(var(--weeks), 16px);
  gap: 3px;
  font-size: 0.75rem;
}
.weekdays {
  display: grid;
  grid-template-rows: repeat(7, 16px);
  gap: 3px;
  font-size: 0.7rem;
}
.weeks {
  display: grid;
  grid-auto-flow: column;
  grid-auto-columns: 16px;
  gap: 3px;
}
.week { display: grid; grid-template-rows: repeat(7, 16px); gap: 3px; }
.day, .swatch {
  min-height: 0;
  padding: 0;
  border: none;
  border-radius: 3px;
  background: var(--line);
  font-size: 0.55rem;
}
.day { cursor: pointer; }
.day:focus-visible { outline: 2px solid var(--text); outline-offset: 1px; }
.day.blank { background: none; cursor: default; }
.l1 { background: rgb(var(--rgb) / 25%); }
.l2 { background: rgb(var(--rgb) / 50%); }
.l3 { background: rgb(var(--rgb) / 75%); }
.l4 { background: rgb(var(--rgb)); color: #fff; }
.legend {
  grid-column: 2;
  display: flex;
  align-items: center;
  gap: 3px;
  font-size: 0.75rem;
}
.swatch { display: inline-block; width: 16px; height: 16px; }
</style>
