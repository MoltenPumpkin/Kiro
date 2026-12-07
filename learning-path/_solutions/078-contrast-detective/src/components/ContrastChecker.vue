<script setup>
import { computed, ref } from "vue";

import { contrastRatio, parseColor, rating } from "../contrast.js";

const fg = ref("#1d2433");
const bg = ref("#ffffff");

const result = computed(() => {
  for (const text of [fg.value, bg.value]) {
    try {
      parseColor(text);
    } catch {
      return { problem: `Not a colour: ${text}` };
    }
  }
  const ratio = contrastRatio(fg.value, bg.value);
  return { ratio, rating: rating(ratio) };
});
</script>

<template>
  <section class="checker">
    <label>Text colour <input id="fg" v-model.trim="fg" autocomplete="off"></label>
    <label>Background <input id="bg" v-model.trim="bg" autocomplete="off"></label>
    <p v-if="result.problem" class="error">{{ result.problem }}</p>
    <template v-else>
      <p class="sample" :style="{ color: fg, background: bg }">The quick brown fox logs a run.</p>
      <p><span class="ratio">{{ result.ratio }}:1</span> <strong class="rating">{{ result.rating }}</strong></p>
    </template>
  </section>
</template>
