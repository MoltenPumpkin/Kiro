<script setup>
import { computed } from "vue";

const props = defineProps({
  year: { type: Number, required: true },
  month: { type: Number, required: true, validator: (value) => Number.isInteger(value) && value >= 1 && value <= 12 },
  days: { type: Object, default: () => ({}) },        // "YYYY-MM-DD" -> value
  weekStart: { type: Number, default: 0 },             // 0 Sunday, 1 Monday
});

const NAMES = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July",
  "August", "September", "October", "November", "December"];
const pad = (n) => String(n).padStart(2, "0");

const title = computed(() => `${MONTH_NAMES[props.month - 1]} ${props.year}`);
const headers = computed(() => NAMES.map((_, i) => NAMES[(i + props.weekStart) % 7]));

/** null for each blank box, then { date, day, value } for each day. */
const cells = computed(() => {
  const first = new Date(props.year, props.month - 1, 1);
  const blanks = (first.getDay() - props.weekStart + 7) % 7;
  const length = new Date(props.year, props.month, 0).getDate();
  const out = Array(blanks).fill(null);
  for (let day = 1; day <= length; day += 1) {
    const date = `${props.year}-${pad(props.month)}-${pad(day)}`;
    out.push({ date, day, value: props.days[date] ?? null });
  }
  return out;
});
</script>

<template>
  <section class="month">
    <h3 class="title">{{ title }}</h3>
    <div class="grid">
      <span v-for="name in headers" :key="name" class="weekday">{{ name }}</span>
      <template v-for="(cell, index) in cells" :key="index">
        <span v-if="!cell" class="blank"></span>
        <div v-else class="cell" :class="{ 'has-value': cell.value !== null }" :data-date="cell.date">
          <span class="num">{{ cell.day }}</span>
          <span class="value">{{ cell.value ?? "" }}</span>
        </div>
      </template>
    </div>
  </section>
</template>

<style scoped>
.grid { display: grid; grid-template-columns: repeat(7, 3.5rem); gap: 4px; }
.weekday { font-size: 0.8rem; text-align: center; color: #666; }
.cell { border: 1px solid #ddd; border-radius: 6px; height: 3rem; padding: 2px 4px; display: flex; flex-direction: column; }
.cell.has-value { background: #e3f0ff; }
.num { font-size: 0.7rem; color: #888; }
.value { font-weight: bold; text-align: center; }
</style>
