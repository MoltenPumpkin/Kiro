<script setup>
import PetForm from "./components/PetForm.vue";
</script>

<template>
  <main>
    <h1>Happy Paws adoption</h1>
    <PetForm />
  </main>
</template>

<style>
body {
  margin: 2rem;
  font-family: system-ui, sans-serif;
  background: #fff8ef;
  color: #3d2c1e;
}
label { display: block; margin: 0.5rem 0; }
.preview { border: 2px dashed #d4a373; border-radius: 12px; padding: 1rem; max-width: 18rem; }
.badge { background: #2a9d8f; color: white; border-radius: 99px; padding: 0 0.5rem; }
.error { color: #b00020; }
</style>
