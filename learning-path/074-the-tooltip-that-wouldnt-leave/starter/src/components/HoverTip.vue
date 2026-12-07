<script setup>
// One tooltip for the whole page: any element with data-tip="text" shows the
// text while the mouse is over it or it has keyboard focus. A "|" makes a
// second line: data-tip="Water|3 glasses".
import { onMounted, onUnmounted, ref } from "vue";

import { logShown } from "../tipLog.js";

const lines = ref([]);
const visible = ref(false);
let owner = null;              // the element the tooltip belongs to, or null

function show(event) {
  const target = event.target;
  if (!target.dataset?.tip) {
    if (event.type === "mouseover") hide();
    return;
  }
  if (target === owner) return;
  owner = target;
  lines.value = target.dataset.tip.split("|");
  visible.value = true;
  logShown(target.dataset.tip);
}

function hide() {
  owner = null;
  visible.value = false;
}

onMounted(() => {
  document.addEventListener("mouseover", show);
  document.addEventListener("focusin", show);
  document.addEventListener("mouseleave", hide);
  document.addEventListener("focusout", hide);
});

onUnmounted(() => {
  document.removeEventListener("mouseover", (event) => show(event));
  document.removeEventListener("focusin", (event) => show(event));
  document.removeEventListener("mouseleave", hide);
  document.removeEventListener("focusout", hide);
});
</script>

<template>
  <div v-if="visible" class="tooltip" role="tooltip">
    <span v-for="(line, index) in lines" :key="index" class="tip-line">{{ line }}</span>
  </div>
</template>
