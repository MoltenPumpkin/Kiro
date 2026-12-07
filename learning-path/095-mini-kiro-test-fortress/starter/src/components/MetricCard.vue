<script setup>
// One metric on the Today page, with the control its kind needs:
// +1 for a count, a number box for a number, a toggle for yes / no.
import { ref } from "vue";

import { shownValue } from "../format.js";

const props = defineProps({
  metric: { type: Object, required: true },
  saving: { type: Boolean, default: false },
});
const emit = defineEmits(["log"]);   // ("log", mode, value)

const typed = ref("");
const hint = ref("");

function saveNumber() {
  const text = String(typed.value).trim();
  if (text === "" || Number.isNaN(Number(text))) {
    hint.value = "Type a number first";
    return;
  }
  hint.value = "";
  emit("log", "set", Number(text));
  typed.value = "";
}
</script>

<template>
  <li class="metric-card" :class="{ saving }" :style="{ borderColor: metric.color }" :aria-busy="saving">
    <span class="metric-name">{{ metric.name }}</span>
    <span class="metric-value">{{ shownValue(metric.kind, metric.value) }}</span>

    <button v-if="metric.kind === 'count'" type="button" class="plus"
            :aria-label="`Add 1 to ${metric.name}`" @click="emit('log', 'add', 1)">+1</button>

    <form v-else-if="metric.kind === 'number'" class="number-form" @submit.prevent="saveNumber">
      <input v-model="typed" class="number-input" type="text" inputmode="decimal"
             :aria-label="`${metric.name} value`">
      <button type="submit" class="save">Save</button>
      <p v-if="hint" class="hint">{{ hint }}</p>
    </form>

    <button v-else type="button" class="toggle" :aria-pressed="metric.value === 1 ? 'true' : 'false'"
            @click="emit('log', 'set', metric.value === 1 ? 0 : 1)">
      {{ metric.value === 1 ? "Done" : "Not yet" }}
    </button>
  </li>
</template>

<style scoped>
.metric-card {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem 1rem;
  background: var(--panel);
  border-left: 6px solid;
  border-radius: var(--radius);
}
.metric-card.saving { opacity: 0.7; }
.metric-value { margin-left: auto; font-weight: bold; font-size: 1.25rem; }
.number-form { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.number-input { width: 6rem; }
.hint { flex-basis: 100%; margin: 0; color: var(--danger); }
</style>
