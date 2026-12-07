<script setup>
import { EAST_STOPS } from "../stations.js";
</script>

<template>
  <h2>East Line</h2>
  <ol class="stops">
    <li v-for="stop in EAST_STOPS" :key="stop">
      <RouterLink class="stop-link" :to="`/east/${stop}`">{{ stop }}</RouterLink>
    </li>
  </ol>
</template>
