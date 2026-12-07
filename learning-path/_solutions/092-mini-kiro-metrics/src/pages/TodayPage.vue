<script setup>
// Today: every metric and what's logged for it today.
import { storeToRefs } from "pinia";
import { onMounted } from "vue";

import { localDay, niceDate } from "../dates.js";
import { useDayStore } from "../stores/day.js";

const today = localDay();
const store = useDayStore();
const { metrics, loaded, error } = storeToRefs(store);

onMounted(() => store.load(today));

/** A value as the page shows it. */
function shown(metric) {
  if (metric.kind === "boolean") return metric.value ? "Yes" : "No";
  if (metric.value === null) return metric.kind === "count" ? "0" : "–";
  return String(metric.value);
}
</script>

<template>
  <section class="today">
    <h2 class="date-title">{{ niceDate(today) }}</h2>
    <p v-if="error" class="error">{{ error }}</p>
    <p v-else-if="loaded && metrics.length === 0" class="message">No metrics yet.</p>
    <ul class="metric-list">
      <li v-for="metric in metrics" :key="metric.name" class="metric-row">
        <span class="dot" :style="{ background: metric.color }" aria-hidden="true"></span>
        <span class="metric-name">{{ metric.name }}</span>
        <span class="metric-value">{{ shown(metric) }}</span>
      </li>
    </ul>
  </section>
</template>

<style scoped>
.metric-list { list-style: none; padding: 0; display: grid; gap: 0.5rem; }
.metric-row {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem 1rem;
  background: var(--panel);
  border-radius: var(--radius);
}
.metric-value { margin-left: auto; font-weight: bold; }
</style>
