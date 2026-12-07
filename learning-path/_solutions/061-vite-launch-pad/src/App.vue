<script setup>
import RocketCountdown from "./components/RocketCountdown.vue";
</script>

<template>
  <main>
    <h1>Mission control</h1>
    <p class="mission">Mission: Kiro-1</p>
    <RocketCountdown />
  </main>
</template>

<style>
body {
  margin: 0;
  font-family: system-ui, sans-serif;
  background: #0b1026;
  color: #f2f4ff;
  text-align: center;
}
button {
  font: inherit;
  padding: 0.5rem 1.25rem;
  margin: 0 0.25rem;
  border-radius: 8px;
  border: none;
}
</style>
