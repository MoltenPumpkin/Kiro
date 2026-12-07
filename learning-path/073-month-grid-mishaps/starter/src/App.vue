<script setup>
import { ref } from "vue";

import MonthGrid from "./components/MonthGrid.vue";

const weekStart = ref(0);
const days = { "2026-12-01": 2, "2026-12-03": 5, "2026-12-05": 0, "2026-12-07": 3.5, "2026-12-24": 12 };
</script>

<template>
  <h1>Sweets eaten</h1>
  <label>Weeks start on
    <select v-model.number="weekStart">
      <option :value="0">Sunday</option>
      <option :value="1">Monday</option>
    </select>
  </label>
  <MonthGrid :year="2026" :month="12" :days="days" :week-start="weekStart" />
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; }
</style>
