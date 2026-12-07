<script setup>
import { useCountdown } from "../composables/useCountdown.js";

const { label, status, running, launch, abort } = useCountdown(10);
</script>

<template>
  <section class="countdown">
    <p class="count">{{ label }}</p>
    <p class="status">{{ status }}</p>
    <button class="launch" :disabled="running" @click="launch">Launch</button>
    <button class="abort" @click="abort">Abort</button>
  </section>
</template>

<style scoped>
.count {
  font-size: 6rem;
  font-weight: 800;
  margin: 1rem 0 0;
}
.status {
  color: #9aa3c7;
}
.launch {
  background: #2ecc71;
}
.abort {
  background: #e74c3c;
  color: white;
}
</style>
