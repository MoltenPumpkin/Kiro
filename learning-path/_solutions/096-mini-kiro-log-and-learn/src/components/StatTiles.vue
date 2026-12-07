<script setup>
import { computed } from "vue";

import { yearStats } from "../stats.js";

const props = defineProps({
  days: { type: Object, default: () => ({}) },      // "YYYY-MM-DD" -> value
});

const tiles = computed(() => {
  const stats = yearStats(props.days);
  return [
    { label: "Total", value: stats.total },
    { label: "Days logged", value: stats.daysLogged },
    { label: "Best streak", value: `${stats.bestStreak} ${stats.bestStreak === 1 ? "day" : "days"}` },
    { label: "Average", value: stats.average },
  ];
});
</script>

<template>
  <div class="tiles">
    <div v-for="tile in tiles" :key="tile.label" class="tile">
      <span class="tile-value">{{ tile.value }}</span>
      <span class="tile-label">{{ tile.label }}</span>
    </div>
  </div>
</template>

<style scoped>
.tiles { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.75rem; margin-bottom: 1rem; }
.tile { background: var(--panel); border-radius: var(--radius); padding: 0.75rem 1rem; }
.tile-value { display: block; font-size: 1.5rem; font-weight: bold; }
.tile-label { color: var(--muted); }
@media (max-width: 640px) {
  .tiles { grid-template-columns: repeat(2, 1fr); }
}
</style>
