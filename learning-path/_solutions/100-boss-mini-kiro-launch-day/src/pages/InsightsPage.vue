<script setup>
// Insights: a year of one metric, as tiles and a heatmap (from assignment 80).
import { computed, onMounted, ref, watch } from "vue";

import { api } from "../api.js";
import ModalWindow from "../components/ModalWindow.vue";
import StatTiles from "../components/StatTiles.vue";
import YearHeatmap from "../components/YearHeatmap.vue";
import { useStoredSetting } from "../composables/useStoredSetting.js";
import { niceDate } from "../dates.js";

const props = defineProps({
  year: { type: Number, default: () => new Date().getFullYear() },
});

const thisYear = new Date().getFullYear();
const metrics = ref([]);
const metric = ref("");
const shownYear = ref(props.year);
const days = ref({});
const loaded = ref(false);
const error = ref("");
const picked = ref(null);
const showNumbers = useStoredSetting("minikiro.showNumbers", false, (value) => typeof value === "boolean");
const color = computed(() => metrics.value.find((item) => item.name === metric.value)?.color ?? "#338ced");

onMounted(async () => {
  try {
    metrics.value = await api("GET", "/api/metrics");
    metric.value = metrics.value[0]?.name ?? "";
  } catch (problem) {
    error.value = problem.message;
  }
  loaded.value = true;
});

watch([metric, shownYear], async ([name, year]) => {
  if (!name) return;
  error.value = "";
  try {
    const answer = await api("GET", `/api/year?metric=${encodeURIComponent(name)}&year=${year}`);
    days.value = answer.days;
  } catch (problem) {
    days.value = {};
    error.value = problem.message;
  }
});

function pickedText() {
  const value = days.value[picked.value];
  return value === undefined || value === null
    ? `Nothing logged for ${metric.value}.`
    : `${metric.value}: ${value}`;
}
</script>

<template>
  <section class="insights">
    <h2>Insights</h2>
    <p v-if="loaded && metrics.length === 0 && !error" class="message">No metrics yet.</p>
    <template v-else>
      <div class="controls">
        <label>Metric
          <select id="metric" v-model="metric">
            <option v-for="item in metrics" :key="item.name" :value="item.name">{{ item.name }}</option>
          </select>
        </label>
        <button class="prev-year" aria-label="The year before" @click="shownYear -= 1">&lsaquo;</button>
        <strong class="year">{{ shownYear }}</strong>
        <button class="next-year" aria-label="The year after" :disabled="shownYear >= thisYear"
                @click="shownYear += 1">&rsaquo;</button>
        <label><input id="show-numbers" v-model="showNumbers" type="checkbox"> Show numbers</label>
      </div>

      <p v-if="error" class="error" role="alert">{{ error }}</p>
      <StatTiles :days="days" />
      <YearHeatmap :year="shownYear" :days="days" :color="color" :show-numbers="showNumbers" @pick="picked = $event" />

      <ModalWindow v-if="picked" :title="niceDate(picked)" @close="picked = null">
        <p class="picked-value">{{ pickedText() }}</p>
      </ModalWindow>
    </template>
  </section>
</template>

<style scoped>
.controls { display: flex; flex-wrap: wrap; align-items: center; gap: 0.75rem; margin-bottom: 1rem; }
.picked-value { font-size: 1.25rem; }
</style>
