<script setup>
// Buttons to add steps.
import { useStepsStore } from "../stores/steps.js";

const store = useStepsStore();
</script>

<template>
  <section class="counter-box">
    <p class="counter">{{ store.steps }} steps today</p>
    <button class="add-1000" @click="store.add(1000)">+1000</button>
    <button class="add-5000" @click="store.add(5000)">+5000</button>
    <button class="reset" @click="store.reset()">Reset</button>
  </section>
</template>
