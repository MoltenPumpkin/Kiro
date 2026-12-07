<script setup>
import SettingsPanel from "./components/SettingsPanel.vue";
</script>

<template>
  <h1>Settings</h1>
  <SettingsPanel />
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; }
fieldset { border: 1px solid #ccc; border-radius: 8px; margin: 0.5rem 0; }
.preview { border-radius: 8px; padding: 1rem; margin-top: 1rem; }
.theme-light { background: #fff; color: #222; border: 1px solid #ddd; }
.theme-dark { background: #15171c; color: #e8e9ee; }
.theme-system { background: #eef1f6; color: #222; }
</style>
