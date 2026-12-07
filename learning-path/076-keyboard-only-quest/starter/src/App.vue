<script setup>
import LightsGame from "./components/LightsGame.vue";
</script>

<template>
  <h1>Lights Out</h1>
  <p>Press a light to flip it and its neighbours. Turn them all off!</p>
  <LightsGame />
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; background: #10131a; color: #eef; }
</style>
