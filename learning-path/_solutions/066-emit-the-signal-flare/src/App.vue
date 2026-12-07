<script setup>
import { ref } from "vue";

import RescueBase from "./components/RescueBase.vue";

const quiet = ref(false);
</script>

<template>
  <h1>Mountain rescue base</h1>
  <RescueBase @all-clear="quiet = true" />
  <p v-if="quiet" class="clear">All clear. Put the kettle on.</p>
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; background: #eef4ed; }
.scouts { display: flex; gap: 1rem; }
.scout { background: white; border-radius: 10px; padding: 0.75rem 1rem; }
.scout.active { outline: 3px solid #e63946; }
.alert { font-weight: bold; color: #e63946; }
</style>
