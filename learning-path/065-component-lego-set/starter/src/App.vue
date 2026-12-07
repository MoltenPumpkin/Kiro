<script setup>
import BrickCard from "./components/BrickCard.vue";

const bricks = [
  { name: "Red 2x4", color: "#d62828", studs: 8, count: 12 },
  { name: "Blue 1x2", color: "#277da1", studs: 2, count: 3 },
  { name: "Yellow 1x1", color: "#f9c74f", studs: 1, count: 0 },
];
</script>

<template>
  <h1>My bricks</h1>
  <div class="shelf">
    <BrickCard v-for="brick in bricks" :key="brick.name" :brick="brick" />
  </div>
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; background: #f1f3f5; }
.shelf { display: flex; flex-wrap: wrap; gap: 1rem; }
</style>
