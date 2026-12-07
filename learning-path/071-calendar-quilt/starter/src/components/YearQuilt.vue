<script setup>
import { computed } from "vue";

import { weekColumns } from "../quilt.js";

const props = defineProps({
  year: { type: Number, required: true },
  weekStart: { type: Number, default: 0, validator: (value) => value === 0 || value === 1 },
});

const weeks = computed(() => weekColumns(props.year, props.weekStart));
// TODO: the month labels and the weekday labels
</script>

<template>
  <div class="quilt" :style="{ '--weeks': weeks.length }">
    <div class="months">
      <!-- TODO: a <span> per month label -->
    </div>
    <div class="weekdays">
      <!-- TODO: three <span>s -->
    </div>
    <div class="weeks">
      <div v-for="(week, index) in weeks" :key="index" class="week">
        <template v-for="(date, row) in week" :key="row">
          <span v-if="date" class="day" :data-date="date" :title="date"></span>
          <span v-else class="day blank"></span>
        </template>
      </div>
    </div>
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
  grid-template-columns: repeat(var(--weeks), 14px);
  gap: 3px;
  font-size: 0.75rem;
}
.weekdays {
  display: grid;
  grid-template-rows: repeat(7, 14px);
  gap: 3px;
  font-size: 0.7rem;
}
.weeks {
  display: grid;
  grid-auto-flow: column;
  grid-auto-columns: 14px;
  gap: 3px;
}
.week { display: grid; grid-template-rows: repeat(7, 14px); gap: 3px; }
.day { border-radius: 3px; background: #e7d8c0; }
.day.blank { background: none; }
</style>
