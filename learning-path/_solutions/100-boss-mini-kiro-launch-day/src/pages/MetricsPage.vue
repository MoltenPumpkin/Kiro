<script setup>
// Metrics: add, rename, recolour, reorder and delete them.
import { storeToRefs } from "pinia";
import { onMounted, ref } from "vue";

import ModalWindow from "../components/ModalWindow.vue";
import { useMetricsStore } from "../stores/metrics.js";

const store = useMetricsStore();
const { metrics, loaded, error } = storeToRefs(store);

const KIND_NAMES = { count: "Count", number: "Number", boolean: "Yes / no" };
const draft = ref({ name: "", kind: "count", color: "#338ced" });
const editing = ref(null);          // the name being renamed
const newName = ref("");
const deleting = ref(null);         // the name waiting for "Delete?"

onMounted(() => store.load());

async function add() {
  if (await store.create({ ...draft.value, name: draft.value.name.trim() })) {
    draft.value = { name: "", kind: "count", color: "#338ced" };
  }
}

function startRename(metric) {
  editing.value = metric.name;
  newName.value = metric.name;
}

async function saveRename(metric) {
  if (newName.value.trim() === metric.name || await store.update(metric.name, { name: newName.value.trim() })) {
    editing.value = null;
  }
}

async function confirmDelete() {
  await store.remove(deleting.value);
  deleting.value = null;
}
</script>

<template>
  <section class="metrics-page">
    <h2>Metrics</h2>

    <form class="new-metric" @submit.prevent="add">
      <label>Name <input id="new-name" v-model="draft.name" required maxlength="30"></label>
      <label>Kind
        <select id="new-kind" v-model="draft.kind">
          <option v-for="(label, kind) in KIND_NAMES" :key="kind" :value="kind">{{ label }}</option>
        </select>
      </label>
      <label>Colour <input id="new-color" v-model="draft.color" type="color"></label>
      <button class="add" type="submit">Add metric</button>
    </form>

    <p v-if="error" class="error" role="alert">{{ error }}</p>
    <p v-else-if="loaded && metrics.length === 0" class="message">No metrics yet. Add your first one above.</p>

    <ul class="metric-items">
      <li v-for="(metric, index) in metrics" :key="metric.name" class="metric-item">
        <input class="color" type="color" :value="metric.color" :aria-label="`Colour of ${metric.name}`"
               @change="store.update(metric.name, { color: $event.target.value })">
        <template v-if="editing === metric.name">
          <input v-model="newName" class="rename-input" :aria-label="`New name for ${metric.name}`"
                 @keydown.enter="saveRename(metric)" @keydown.esc="editing = null">
          <button class="save" @click="saveRename(metric)">Save</button>
        </template>
        <template v-else>
          <span class="metric-name">{{ metric.name }}</span>
          <span class="metric-kind">{{ KIND_NAMES[metric.kind] }}</span>
          <button class="rename" :aria-label="`Rename ${metric.name}`" @click="startRename(metric)">Rename</button>
        </template>
        <button class="up" :aria-label="`Move ${metric.name} up`" :disabled="index === 0"
                @click="store.move(metric.name, -1)">&uarr;</button>
        <button class="down" :aria-label="`Move ${metric.name} down`" :disabled="index === metrics.length - 1"
                @click="store.move(metric.name, 1)">&darr;</button>
        <button class="delete" :aria-label="`Delete ${metric.name}`" @click="deleting = metric.name">Delete</button>
      </li>
    </ul>

    <ModalWindow v-if="deleting" :title="`Delete ${deleting}?`" @close="deleting = null">
      <p>This also deletes everything logged for {{ deleting }}. It can't be undone.</p>
      <template #footer>
        <button class="cancel" @click="deleting = null">Keep it</button>
        <button class="confirm-delete" @click="confirmDelete">Delete</button>
      </template>
    </ModalWindow>
  </section>
</template>

<style scoped>
.new-metric { display: flex; flex-wrap: wrap; align-items: end; gap: 0.75rem; margin-bottom: 1rem; }
.new-metric label { display: grid; gap: 0.25rem; }
.metric-items { list-style: none; padding: 0; display: grid; gap: 0.5rem; }
.metric-item {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 0.75rem;
  background: var(--panel);
  border-radius: var(--radius);
}
.metric-name { font-weight: bold; }
.metric-kind { color: var(--muted); margin-right: auto; }
.rename-input { margin-right: auto; }
.color { width: 44px; padding: 0.2rem; }
</style>
