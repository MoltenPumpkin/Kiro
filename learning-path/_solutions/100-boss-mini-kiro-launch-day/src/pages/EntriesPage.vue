<script setup>
// Entries: everything logged, one row each, newest first. Filter, delete, export.
import { storeToRefs } from "pinia";
import { computed, onMounted, reactive, ref, watch } from "vue";

import ModalWindow from "../components/ModalWindow.vue";
import { niceDate } from "../dates.js";
import { shownValue } from "../format.js";
import { useEntriesStore } from "../stores/entries.js";
import { useMetricsStore } from "../stores/metrics.js";

const store = useEntriesStore();
const metricsStore = useMetricsStore();
const { entries, loaded, error } = storeToRefs(store);
const { metrics } = storeToRefs(metricsStore);

const filters = reactive({ metric: "", from: "", to: "" });
const deleting = ref(null);          // the entry waiting for "Delete?"

const kinds = computed(() => Object.fromEntries(metrics.value.map((metric) => [metric.name, metric.kind])));

onMounted(() => {
  metricsStore.load();
  store.load(filters);
});
watch(filters, () => store.load(filters));

function label(entry) {
  return `${entry.metric} on ${niceDate(entry.date)}`;
}

async function confirmDelete() {
  await store.remove(deleting.value.id);
  deleting.value = null;
}
</script>

<template>
  <section class="entries-page">
    <h2>Entries</h2>

    <div class="filters">
      <label>Metric
        <select id="entry-metric" v-model="filters.metric">
          <option value="">All metrics</option>
          <option v-for="metric in metrics" :key="metric.name" :value="metric.name">{{ metric.name }}</option>
        </select>
      </label>
      <label>From <input id="entry-from" v-model="filters.from" type="date"></label>
      <label>To <input id="entry-to" v-model="filters.to" type="date"></label>
      <a class="export" href="/api/export.csv" download>Download everything (CSV)</a>
    </div>

    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <p v-else-if="loaded && entries.length === 0" class="message">Nothing logged here yet.</p>

    <table v-if="entries.length" class="entries">
      <caption>Entries, newest first</caption>
      <thead>
        <tr>
          <th scope="col">Date</th>
          <th scope="col">Metric</th>
          <th scope="col">Value</th>
          <th scope="col"><span class="visually-hidden">Actions</span></th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="entry in entries" :key="entry.id" class="entry">
          <td class="entry-date">{{ niceDate(entry.date) }}</td>
          <td class="entry-metric">{{ entry.metric }}</td>
          <td class="entry-value">{{ shownValue(kinds[entry.metric] ?? "number", entry.value) }}</td>
          <td>
            <button type="button" class="delete-entry" :aria-label="`Delete ${label(entry)}`"
                    @click="deleting = entry">Delete</button>
          </td>
        </tr>
      </tbody>
    </table>

    <ModalWindow v-if="deleting" title="Delete this entry?" @close="deleting = null">
      <p>{{ label(deleting) }}: {{ shownValue(kinds[deleting.metric] ?? "number", deleting.value) }}</p>
      <template #footer>
        <button class="cancel" @click="deleting = null">Keep it</button>
        <button class="confirm-delete" @click="confirmDelete">Delete</button>
      </template>
    </ModalWindow>
  </section>
</template>

<style scoped>
.filters { display: flex; flex-wrap: wrap; align-items: center; gap: 0.75rem 1rem; margin-bottom: 1rem; }
.entries { width: 100%; border-collapse: collapse; }
.entries caption { text-align: left; color: var(--muted); padding-bottom: 0.5rem; }
.entries th, .entries td { text-align: left; padding: 0.4rem 0.5rem; border-bottom: 1px solid var(--line); }
.entry-value { font-weight: bold; }
</style>
