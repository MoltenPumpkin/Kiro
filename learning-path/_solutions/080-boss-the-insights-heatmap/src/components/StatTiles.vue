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
