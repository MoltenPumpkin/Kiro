<script setup>
// Use as <SectorPicker v-model="sector" />: sectors 1 to 9.
const sector = defineModel({ type: Number, default: 1 });

function step(by) {
  const next = sector.value + by;
  if (next >= 1 && next <= 9) {
    sector.value = next;
  }
}
</script>

<template>
  <div class="picker">
    <button class="prev" aria-label="Previous sector" @click="step(-1)">&lsaquo;</button>
    <span class="sector">{{ sector }}</span>
    <button class="next" aria-label="Next sector" @click="step(1)">&rsaquo;</button>
  </div>
</template>
