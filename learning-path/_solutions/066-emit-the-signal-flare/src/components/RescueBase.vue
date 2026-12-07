<script setup>
import { ref } from "vue";

import ScoutCard from "./ScoutCard.vue";
import SectorPicker from "./SectorPicker.vue";

defineProps({
  scouts: {
    type: Array,
    default: () => [
      { name: "Ana", sector: 3 },
      { name: "Bo", sector: 5 },
      { name: "Cy", sector: 8 },
    ],
  },
});
const emit = defineEmits(["all-clear"]);

const up = ref([]);        // the names of the scouts whose flare is up
const log = ref([]);       // what happened, oldest first
const sector = ref(1);     // the sector being searched

function onFlare(signal) {
  up.value.push(signal.name);
  log.value.push(`${signal.name} fired a flare in sector ${signal.sector}`);
}

function onCancel(name) {
  up.value = up.value.filter((other) => other !== name);
  log.value.push(`${name} cancelled the flare`);
  if (up.value.length === 0) {
    emit("all-clear");
  }
}

function alertText() {
  const n = up.value.length;
  if (n === 0) return "No flares up";
  return n === 1 ? "1 flare up" : `${n} flares up`;
}
</script>

<template>
  <section class="base">
    <p class="alert">{{ alertText() }}</p>
    <div class="scouts">
      <ScoutCard v-for="scout in scouts" :key="scout.name" :scout="scout"
                 :active="up.includes(scout.name)" @flare="onFlare" @cancel="onCancel" />
    </div>
    <h2>Search</h2>
    <SectorPicker v-model="sector" />
    <p class="sector-now">Searching sector {{ sector }}</p>
    <ol class="log">
      <li v-for="(line, index) in log" :key="index">{{ line }}</li>
    </ol>
  </section>
</template>
