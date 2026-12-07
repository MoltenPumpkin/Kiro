<script setup>
// The dancers come from the parent: an array of { name, color, score, energy }.
const props = defineProps({
  dancers: { type: Array, default: () => [] },
});
</script>

<template>
  <div class="floor">
    <div v-for="dancer in dancers" :key="dancer.name" class="tile"
         :style="{ background: dancer.color }">
      <span class="name">{{ dancer.name }}</span>
      <span class="score">{{ dancer.score }}</span>
    </div>
  </div>
  <p v-if="dancers.length === 0" class="empty">The floor is empty.</p>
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
</style>
