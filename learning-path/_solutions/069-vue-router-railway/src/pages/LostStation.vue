<script setup>
import { useRoute } from "vue-router";

const route = useRoute();
</script>

<template>
  <h2>Lost?</h2>
  <p class="lost">There's no station at {{ route.fullPath }}.</p>
  <RouterLink class="home" to="/">Take me home</RouterLink>
</template>
