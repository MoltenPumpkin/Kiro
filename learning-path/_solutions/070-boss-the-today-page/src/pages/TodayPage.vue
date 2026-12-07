<script setup>
// The Today page: a card per metric for the date in the address.
import { storeToRefs } from "pinia";
import { computed, ref, watch } from "vue";
import { useRoute, useRouter } from "vue-router";

import MetricCard from "../components/MetricCard.vue";
import ModalWindow from "../components/ModalWindow.vue";
import { addDays, isRealDay, localDay, niceDate } from "../dates.js";
import { useDayStore } from "../stores/day.js";

const route = useRoute();
const router = useRouter();
const store = useDayStore();
const { metrics, values, loaded, error } = storeToRefs(store);

const today = localDay();
const date = computed(() => route.params.date ?? today);
const valid = computed(() => isRealDay(date.value) && date.value <= today);
const popup = ref(false);

watch(date, (value) => {
  popup.value = false;
  if (valid.value) store.load(value);
}, { immediate: true });

function valueOf(metric) {
  return values.value[metric.name]?.value ?? null;
}

/** A value as the cards show it. */
function shown(metric) {
  const value = valueOf(metric);
  if (metric.kind === "boolean") return value ? "Yes" : "No";
  if (value === null) return metric.kind === "count" ? "0" : "–";
  return String(value);
}

function go(days) {
  router.push(`/day/${addDays(date.value, days)}`);
}

function onLog(metric, mode, value) {
  store.log(metric.name, date.value, mode, value);
}
</script>

<template>
  <section class="today">
    <p v-if="!valid" class="message">That's not a day you can log: {{ date }}</p>
    <template v-else>
      <nav class="day-nav">
        <button class="prev-day" aria-label="The day before" @click="go(-1)">&lsaquo;</button>
        <button class="date-title" @click="popup = true">{{ niceDate(date) }}</button>
        <button class="next-day" aria-label="The day after" :disabled="date === today" @click="go(1)">&rsaquo;</button>
        <RouterLink v-if="date !== today" class="today-link" to="/">Back to today</RouterLink>
      </nav>

      <p v-if="error" class="message">{{ error }}</p>
      <p v-else-if="loaded && metrics.length === 0" class="message">No metrics yet.</p>

      <div class="cards">
        <MetricCard v-for="metric in metrics" :key="metric.name" :metric="metric" :value="valueOf(metric)"
                    @log="(mode, value) => onLog(metric, mode, value)" />
      </div>

      <ModalWindow v-if="popup" :title="niceDate(date)" @close="popup = false">
        <ul class="summary">
          <li v-for="metric in metrics" :key="metric.name">
            {{ metric.name }}: {{ shown(metric) }} ({{ values[metric.name]?.entries ?? 0 }} entries)
          </li>
        </ul>
      </ModalWindow>
    </template>
  </section>
</template>

<style scoped>
.day-nav { display: flex; align-items: center; gap: 0.5rem; margin-bottom: 1rem; }
.date-title { font-weight: bold; }
.cards { display: flex; flex-wrap: wrap; gap: 1rem; }
</style>
