<script setup>
import { computed, nextTick, ref } from "vue";

const props = defineProps({
  // The board to start with: rows of 1 (on) and 0 (off).
  start: {
    type: Array,
    default: () => [
      [0, 1, 0, 0, 0],
      [1, 1, 1, 0, 0],
      [0, 1, 0, 0, 1],
      [0, 0, 0, 1, 1],
      [0, 0, 0, 0, 1],
    ],
  },
});

const copy = () => props.start.map((row) => row.map(Boolean));
const lights = ref(copy());
const moves = ref(0);
const won = computed(() => lights.value.every((row) => row.every((on) => !on)));

const buttons = ref([]);      // every light's <button>, row by row
const again = ref(null);      // the New game button

function press(r, c) {
  if (won.value) return;
  for (const [dr, dc] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]) {
    const row = lights.value[r + dr];
    if (row && c + dc >= 0 && c + dc < row.length) {
      row[c + dc] = !row[c + dc];
    }
  }
  moves.value += 1;
  if (won.value) {
    nextTick(() => again.value?.focus());
  }
}

function reset() {
  lights.value = copy();
  moves.value = 0;
}

/** Arrow keys move focus between lights, stopping at the edges. */
function onKey(event, r, c) {
  const width = lights.value[r].length;
  const targets = {
    ArrowRight: c + 1 < width ? [r, c + 1] : null,
    ArrowLeft: c > 0 ? [r, c - 1] : null,
    ArrowDown: r + 1 < lights.value.length ? [r + 1, c] : null,
    ArrowUp: r > 0 ? [r - 1, c] : null,
  };
  if (!(event.key in targets)) return;
  event.preventDefault();
  const target = targets[event.key];
  if (target) buttons.value[target[0] * width + target[1]]?.focus();
}
</script>

<template>
  <div class="board" role="group" aria-label="Lights">
    <div v-for="(row, r) in lights" :key="r" class="row">
      <button v-for="(on, c) in row" :key="c" ref="buttons" class="light" :class="{ on }"
              :aria-label="`Light ${r + 1}, ${c + 1}`" :aria-pressed="on ? 'true' : 'false'"
              @click="press(r, c)" @keydown="onKey($event, r, c)"></button>
    </div>
  </div>
  <p class="moves" aria-live="polite">Moves: {{ moves }}</p>
  <p v-if="won" class="won" role="status">All dark. You win!</p>
  <button ref="again" class="again" @click="reset">New game</button>
</template>

<style scoped>
.board { display: grid; gap: 6px; width: max-content; }
.row { display: flex; gap: 6px; }
.light {
  width: 3rem;
  height: 3rem;
  border: none;
  border-radius: 10px;
  background: #2a2f3a;
  cursor: pointer;
}
.light.on { background: #ffd166; box-shadow: 0 0 12px #ffd166; }
.light:focus-visible, .again:focus-visible {
  outline: 3px solid #fff;
  outline-offset: 3px;
}
.again {
  padding: 0.4rem 1rem;
  border: none;
  border-radius: 8px;
  background: #3a86ff;
  color: inherit;
  font: inherit;
  cursor: pointer;
}
</style>
