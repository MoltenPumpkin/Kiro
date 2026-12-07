<script setup>
import DanceFloor from "./components/DanceFloor.vue";

const dancers = [
  { name: "Ana", color: "#e84393", score: 7, energy: 3 },
  { name: "Bo", color: "#0984e3", score: 9, energy: 0 },
  { name: "Cy", color: "#00b894", score: 4, energy: 5 },
  { name: "Di", color: "#fdcb6e", score: 9, energy: 2 },
];
</script>

<template>
  <h1>Dance floor</h1>
  <DanceFloor :dancers="dancers" />
</template>

<style>
body {
  margin: 2rem;
  font-family: system-ui, sans-serif;
  background: #1e1b2e;
  color: #fff;
}
</style>
