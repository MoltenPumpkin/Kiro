<script setup>
// TODO (task 3): make this work with v-model, using defineModel().
const props = defineProps({
  modelValue: { type: Number, default: 1 },
});

function step(by) {
  // TODO
}
</script>

<template>
  <div class="picker">
    <button class="prev" aria-label="Previous sector" @click="step(-1)">&lsaquo;</button>
    <span class="sector">{{ modelValue }}</span>
    <button class="next" aria-label="Next sector" @click="step(1)">&rsaquo;</button>
  </div>
</template>
