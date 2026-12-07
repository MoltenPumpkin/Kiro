<script setup>
// Today: a card for every metric, logging straight from the card.
import { storeToRefs } from "pinia";
import { onMounted } from "vue";

import MetricCard from "../components/MetricCard.vue";
import { useStoredSetting } from "../composables/useStoredSetting.js";
import { localDay, niceDate } from "../dates.js";
import { useDayStore } from "../stores/day.js";

const today = localDay();
const store = useDayStore();
const { metrics, loaded, error, saving, toast } = storeToRefs(store);
const layout = useStoredSetting("minikiro.layout", "cards", (value) => ["cards", "cells"].includes(value));

onMounted(() => store.load(today));
</script>

<template>
  <section class="today">
    <div class="today-top">
      <h2 class="date-title">{{ niceDate(today) }}</h2>
      <div class="layout-switch" role="group" aria-label="Layout">
        <button type="button" class="layout-cards" :aria-pressed="layout === 'cards' ? 'true' : 'false'"
                @click="layout = 'cards'">Cards</button>
        <button type="button" class="layout-cells" :aria-pressed="layout === 'cells' ? 'true' : 'false'"
                @click="layout = 'cells'">Cells</button>
      </div>
    </div>
    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <p v-if="loaded && metrics.length === 0 && !error" class="message">No metrics yet.</p>
    <ul class="metric-list" :class="layout">
      <MetricCard v-for="metric in metrics" :key="metric.name" :metric="metric"
                  :saving="Boolean(saving[metric.name])"
                  @log="(mode, value) => store.log(metric.name, mode, value)" />
    </ul>
    <div v-if="toast" class="toast" role="status">
      <span class="toast-text">{{ toast.text }}</span>
      <button type="button" class="undo" @click="store.undo()">Undo</button>
    </div>
  </section>
</template>

<style scoped>
.today-top { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 1rem; }
.layout-switch { display: flex; gap: 0.25rem; }
.layout-switch [aria-pressed="true"] { border-color: var(--accent); }
.metric-list { list-style: none; padding: 0; display: grid; gap: 0.5rem; }
.metric-list.cells { grid-template-columns: repeat(auto-fill, minmax(10rem, 1fr)); }
.toast {
  position: fixed;
  bottom: 1.5rem;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.5rem 0.5rem 0.5rem 1rem;
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: var(--radius);
}
</style>
