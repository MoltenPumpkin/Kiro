<script setup>
import { computed, ref } from "vue";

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

function press(r, c) {
  if (won.value) return;
  for (const [dr, dc] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]) {
    const row = lights.value[r + dr];
    if (row && c + dc >= 0 && c + dc < row.length) {
      row[c + dc] = !row[c + dc];
    }
  }
  moves.value += 1;
}

function reset() {
  lights.value = copy();
  moves.value = 0;
}
</script>

<template>
  <div class="board">
    <div v-for="(row, r) in lights" :key="r" class="row">
      <div v-for="(on, c) in row" :key="c" class="light" :class="{ on }" @click="press(r, c)"></div>
    </div>
  </div>
  <p class="moves">Moves: {{ moves }}</p>
  <p v-if="won" class="won">All dark. You win!</p>
  <div class="again" @click="reset">New game</div>
</template>

<style scoped>
.board { display: grid; gap: 6px; width: max-content; }
.row { display: flex; gap: 6px; }
.light {
  width: 3rem;
  height: 3rem;
  border-radius: 10px;
  background: #2a2f3a;
  cursor: pointer;
}
.light.on { background: #ffd166; box-shadow: 0 0 12px #ffd166; }
.again {
  display: inline-block;
  padding: 0.4rem 1rem;
  border-radius: 8px;
  background: #3a86ff;
  cursor: pointer;
}
</style>
