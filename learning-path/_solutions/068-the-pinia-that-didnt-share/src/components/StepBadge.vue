<script setup>
// The little badge in the corner: today's steps and how far to the goal.
import { storeToRefs } from "pinia";

import { useStepsStore } from "../stores/steps.js";

const { steps, percent } = storeToRefs(useStepsStore());
</script>

<template>
  <span class="badge">{{ steps }} steps · {{ percent }}%</span>
</template>
