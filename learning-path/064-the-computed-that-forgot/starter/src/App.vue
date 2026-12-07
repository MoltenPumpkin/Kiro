<script setup>
import ShoppingCart from "./components/ShoppingCart.vue";

const start = [
  { name: "Crisps", price: 1.5, qty: 2 },
  { name: "Lemonade", price: 2.25, qty: 1 },
];
</script>

<template>
  <main>
    <h1>Snack shop</h1>
    <ShoppingCart :start="start" />
  </main>
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; }
.item { display: flex; gap: 0.5rem; align-items: center; margin: 0.25rem 0; }
.qty { width: 4rem; }
.gift { color: #2a9d8f; }
</style>
