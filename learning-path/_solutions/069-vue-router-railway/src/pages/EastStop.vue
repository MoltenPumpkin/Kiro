<script setup>
import { useRoute } from "vue-router";

import { EAST_STOPS } from "../stations.js";

const route = useRoute();
</script>

<template>
  <h2 v-if="EAST_STOPS.includes(route.params.stop)">Welcome to {{ route.params.stop }}</h2>
  <p v-else class="lost">No stop called {{ route.params.stop }} on the East line.</p>
  <RouterLink class="back" to="/east">Back to the East Line</RouterLink>
</template>
