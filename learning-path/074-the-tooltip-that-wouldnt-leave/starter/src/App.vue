<script setup>
import { ref } from "vue";

import HoverTip from "./components/HoverTip.vue";
import { shown } from "./tipLog.js";

const tips = ref(true);
</script>

<template>
  <h1>Tooltip playground</h1>
  <label><input id="tips" v-model="tips" type="checkbox"> Tooltips on</label>
  <div class="targets">
    <button class="t1" data-tip="Water|3 glasses">Water</button>
    <button class="t2" data-tip="Run|5 km"><b>Run</b> today</button>
    <button class="t3">No tip here</button>
    <button class="t4" data-tip="">An empty tip</button>
  </div>
  <HoverTip v-if="tips" />
  <p class="shown-count">Tooltips shown: {{ shown.length }}</p>
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; }
.targets { display: flex; gap: 1rem; margin: 1rem 0; }
.tooltip { position: fixed; top: 1rem; right: 1rem; background: #222; color: #fff; padding: 0.4rem 0.6rem; border-radius: 6px; }
.tip-line { display: block; }
</style>
