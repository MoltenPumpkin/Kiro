<script setup>
import { ref } from "vue";

import YearQuilt from "./components/YearQuilt.vue";

const year = ref(2026);
const weekStart = ref(0);
</script>

<template>
  <h1>Grandma's quilt plan</h1>
  <p>
    <label>Year <input v-model.number="year" type="number" min="1000" max="9999"></label>
    <label>Weeks start on
      <select v-model.number="weekStart">
        <option :value="0">Sunday</option>
        <option :value="1">Monday</option>
      </select>
    </label>
  </p>
  <YearQuilt :year="year" :week-start="weekStart" />
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; background: #fbf6ee; color: #3d2c1e; }
</style>
