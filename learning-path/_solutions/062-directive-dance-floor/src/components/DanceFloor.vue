<script setup>
// The dancers come from the parent: an array of { name, color, score, energy }.
const props = defineProps({
  dancers: { type: Array, default: () => [] },
});

/** The dancer with the highest score (the first, if tied), or null if all are 0. */
function topDancer() {
  let top = null;
  for (const dancer of props.dancers) {
    if (dancer.score > (top?.score ?? 0)) top = dancer;
  }
  return top;
}
</script>

<template>
  <div class="floor">
    <div v-for="dancer in dancers" :key="dancer.name" class="tile"
         :class="{ spotlight: dancer === topDancer(), resting: dancer.energy === 0 }"
         :style="{ background: dancer.color }">
      <span v-if="dancer === topDancer()" class="star">★</span>
      <span class="name">{{ dancer.name }}</span>
      <span class="score">{{ dancer.score }}</span>
    </div>
  </div>
  <p v-if="dancers.length === 0" class="empty">The floor is empty.</p>
  <template v-else>
    <p v-if="topDancer()" class="leader">Top dancer: {{ topDancer().name }} ({{ topDancer().score }})</p>
    <p v-else class="leader">Nobody's dancing yet.</p>
  </template>
</template>

<style scoped>
.floor {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(6rem, 1fr));
  gap: 0.5rem;
}
.tile {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 1rem 0.5rem;
  border-radius: 10px;
  color: #111;
  font-weight: bold;
}
.score {
  font-size: 1.5rem;
}
.spotlight {
  box-shadow: 0 0 0 4px #fff, 0 0 24px 8px #fff8;
}
.star {
  font-size: 1.25rem;
}
.resting {
  opacity: 0.4;
}
</style>
