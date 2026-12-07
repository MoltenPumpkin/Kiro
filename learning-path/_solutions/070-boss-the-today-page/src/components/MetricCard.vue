<script setup>
// One metric's card. Shows `value` and emits what the user did:
//   log(mode, value)   with mode "add" or "set", as POST /api/log takes them.
import { ref, watch } from "vue";

const props = defineProps({
  metric: { type: Object, required: true },     // { name, kind, aggregate }
  value: { type: Number, default: null },       // the day's value, or null
});
const emit = defineEmits(["log"]);

const draft = ref("");
const problem = ref("");

watch(() => props.value, (value) => {
  draft.value = value === null ? "" : String(value);
}, { immediate: true });

function saveNumber() {
  const text = draft.value.trim();
  if (text === "") {
    problem.value = "";
    emit("log", "set", null);
    return;
  }
  const number = Number(text);
  if (!Number.isFinite(number)) {
    problem.value = "Type a number.";
    return;
  }
  problem.value = "";
  emit("log", "set", number);
}
</script>

<template>
  <article class="card" :class="[metric.kind, { done: metric.kind === 'boolean' && value }]">
    <h3 class="name">{{ metric.name }}</h3>
    <button v-if="metric.kind === 'boolean'" class="mark" @click="emit('log', 'set', value ? null : 1)">
      {{ value ? "Done" : "Mark done" }}
    </button>
    <div v-else-if="metric.kind === 'count'" class="counter">
      <button class="minus" aria-label="One less" :disabled="!value" @click="emit('log', 'add', -1)">−</button>
      <span class="value">{{ value ?? 0 }}</span>
      <button class="plus" aria-label="One more" @click="emit('log', 'add', 1)">+</button>
    </div>
    <div v-else class="number-box">
      <input v-model="draft" class="number-input" inputmode="decimal" :aria-label="metric.name"
             @keydown.enter="saveNumber">
      <button class="save" @click="saveNumber">Save</button>
      <p v-if="problem" class="card-error">{{ problem }}</p>
    </div>
  </article>
</template>

<style scoped>
.card {
  background: var(--panel);
  border-radius: var(--radius);
  padding: 0.75rem 1rem;
  min-width: 12rem;
}
.card.done { outline: 2px solid #0aac23; }
.name { margin: 0 0 0.5rem; }
.counter { display: flex; align-items: center; gap: 0.75rem; }
.value { font-size: 1.5rem; font-weight: bold; min-width: 2ch; text-align: center; }
.number-input { width: 7rem; }
.card-error { color: #ff6b6b; margin: 0.25rem 0 0; }
</style>
