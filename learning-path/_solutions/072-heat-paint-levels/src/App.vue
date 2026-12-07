<script setup>
import YearQuilt from "./components/YearQuilt.vue";

// A made-up year of glasses of water, for trying it out.
const days = {};
for (let day = 1; day <= 365; day += 1) {
  const date = new Date(2026, 0, day);
  const text = `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, "0")}-${String(date.getDate()).padStart(2, "0")}`;
  if (day % 5 !== 0) days[text] = (day * 7) % 9;
}
</script>

<template>
  <h1>Water, 2026</h1>
  <YearQuilt :year="2026" :days="days" color="#338ced" :goal="8" />
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; background: #fbf6ee; color: #3d2c1e; }
</style>
