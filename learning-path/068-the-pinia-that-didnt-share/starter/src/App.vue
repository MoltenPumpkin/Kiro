<script setup>
import GoalMeter from "./components/GoalMeter.vue";
import StepBadge from "./components/StepBadge.vue";
import StepCounter from "./components/StepCounter.vue";
</script>

<template>
  <header class="top">
    <h1>Step tracker</h1>
    <StepBadge />
  </header>
  <main>
    <StepCounter />
    <GoalMeter />
  </main>
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; }
.top { display: flex; justify-content: space-between; align-items: center; }
.badge { background: #4361ee; color: white; border-radius: 99px; padding: 0.25rem 0.75rem; }
.meter { background: #e9ecef; border-radius: 99px; height: 1rem; overflow: hidden; max-width: 30rem; }
.meter-bar { background: #2a9d8f; height: 100%; }
.goal-error { color: #b00020; }
</style>
