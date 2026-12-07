<script setup>
const props = defineProps({
  scout: { type: Object, required: true },        // { name, sector }
  active: { type: Boolean, default: false },      // is this scout's flare up?
});
const emit = defineEmits(["flare", "cancel"]);

function fire() {
  emit("flare", { name: props.scout.name, sector: props.scout.sector });
}
</script>

<template>
  <article class="scout" :class="{ active }">
    <h3 class="name">{{ scout.name }}</h3>
    <p class="where">Sector {{ scout.sector }}</p>
    <button class="fire" :disabled="active" @click="fire">Fire flare</button>
    <button v-if="active" class="cancel" @click="emit('cancel', scout.name)">Cancel flare</button>
  </article>
</template>
