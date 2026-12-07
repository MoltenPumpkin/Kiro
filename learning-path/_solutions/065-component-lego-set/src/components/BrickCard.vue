<script setup>
import BrickBadge from "./BrickBadge.vue";

defineProps({
  brick: { type: Object, required: true },
  compact: { type: Boolean, default: false },
});
</script>

<template>
  <article class="card" :class="{ out: brick.count === 0 }">
    <BrickBadge :color="brick.color" :studs="brick.studs" />
    <h3 v-if="!compact" class="name">{{ brick.name }}</h3>
    <p class="count">{{ brick.count === 0 ? "Out of stock" : `x${brick.count}` }}</p>
  </article>
</template>

<style scoped>
.card {
  background: white;
  border-radius: 8px;
  padding: 0.75rem;
  min-width: 8rem;
}
.out {
  opacity: 0.6;
}
</style>
