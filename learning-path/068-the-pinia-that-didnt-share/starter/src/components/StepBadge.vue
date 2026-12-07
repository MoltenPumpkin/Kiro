<script setup>
// The little badge in the corner: today's steps and how far to the goal.
import { useStepsStore } from "../stores/steps.js";

const { steps, percent } = useStepsStore();
</script>

<template>
  <span class="badge">{{ steps }} steps · {{ percent }}%</span>
</template>
