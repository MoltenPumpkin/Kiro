<script setup>
import ContrastChecker from "./components/ContrastChecker.vue";
import PaletteReport from "./components/PaletteReport.vue";

const pairs = [
  { name: "Body text", fg: "#1d2433", bg: "#ffffff" },
  { name: "Muted text", fg: "#9aa0ad", bg: "#ffffff" },
  { name: "Button", fg: "#ffffff", bg: "#338ced" },
  { name: "Warning", fg: "#d28e05", bg: "#fff8e6" },
  { name: "Dark card", fg: "#e8e9ee", bg: "#20232b" },
];
</script>

<template>
  <h1>Contrast detective</h1>
  <ContrastChecker />
  <h2>Palette report</h2>
  <PaletteReport :pairs="pairs" />
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; }
.sample { padding: 1rem; border-radius: 8px; font-size: 1.25rem; }
.fail { color: #b00020; }
</style>
