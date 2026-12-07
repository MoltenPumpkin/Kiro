<script setup>
// The meter towards the goal, and a box to change the goal.
import { ref } from "vue";

import { useStepsStore } from "../stores/stepCounter.js";

const store = useStepsStore();
const newGoal = ref(store.goal);
const problem = ref("");

function setGoal() {
  problem.value = store.setGoal(newGoal.value) ? "" : "A goal is a whole number of at least 1000 steps.";
}
</script>

<template>
  <section class="goal-box">
    <div class="meter"><div class="meter-bar" :style="{ width: `${store.percent}%` }"></div></div>
    <p class="meter-text">{{ store.percent }}% of {{ store.goal }}</p>
    <p class="remaining">{{ store.remaining === 0 ? "Goal reached!" : `${store.remaining} to go` }}</p>
    <label>Goal <input id="goal" v-model.number="newGoal" type="number"></label>
    <button class="set-goal" @click="setGoal">Set goal</button>
    <p v-if="problem" class="goal-error">{{ problem }}</p>
  </section>
</template>
