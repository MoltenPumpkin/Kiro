<script setup>
import { computed } from "vue";

import { contrastRatio, rating } from "../contrast.js";

const props = defineProps({
  pairs: { type: Array, default: () => [] },     // [{ name, fg, bg }]
});

const lines = computed(() => props.pairs.map((pair) => {
  const ratio = contrastRatio(pair.fg, pair.bg);
  const level = rating(ratio);
  return { ...pair, ratio, level, pass: level === "AA" || level === "AAA" };
}));

const summary = computed(() => {
  const failing = lines.value.filter((line) => !line.pass).length;
  const n = lines.value.length;
  return failing === 0 ? `All ${n} pairs are readable.` : `${failing} of ${n} pairs are hard to read.`;
});
</script>

<template>
  <section class="report">
    <ul>
      <li v-for="line in lines" :key="line.name" :class="line.pass ? 'pass' : 'fail'">
        {{ line.name }}: {{ line.ratio }}:1 {{ line.level }}
      </li>
    </ul>
    <p class="summary">{{ summary }}</p>
  </section>
</template>
