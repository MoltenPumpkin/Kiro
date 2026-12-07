<script setup>
import { useRoute, useRouter } from "vue-router";

import { PLATFORMS } from "../stations.js";

const route = useRoute();
const router = useRouter();

function nextPlatform() {
  const now = Number(route.params.platform);
  const next = now >= PLATFORMS.length ? 1 : now + 1;
  router.push(`/south/${next}`);
}
</script>

<template>
  <h2>South Station</h2>
  <p class="platform">Platform {{ route.params.platform }}</p>
  <button class="next-platform" @click="nextPlatform">Next platform</button>
</template>
