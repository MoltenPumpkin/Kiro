<script setup>
defineProps({
  color: { type: String, required: true },
  studs: {
    type: Number,
    default: 2,
    validator: (value) => Number.isInteger(value) && value >= 1 && value <= 8,
  },
});
</script>

<template>
  <span class="badge" :style="{ background: color }">
    <i v-for="n in studs" :key="n" class="stud"></i>
  </span>
</template>

<style scoped>
.badge {
  display: inline-flex;
  gap: 4px;
  padding: 6px;
  border-radius: 4px;
}
.stud {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: rgb(255 255 255 / 0.35);
}
</style>
