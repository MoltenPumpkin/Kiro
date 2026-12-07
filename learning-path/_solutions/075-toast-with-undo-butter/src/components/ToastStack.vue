<script setup>
import { useToast } from "../composables/useToast.js";

const { toasts, dismiss, undo } = useToast();
</script>

<template>
  <div class="toasts" role="status" aria-live="polite">
    <div v-for="toast in toasts" :key="toast.id" class="toast" :class="{ error: toast.error }">
      <span class="toast-text">{{ toast.message }}</span>
      <button v-if="toast.undo" class="undo" @click="undo(toast.id)">Undo</button>
      <button class="close" aria-label="Dismiss" @click="dismiss(toast.id)">&times;</button>
    </div>
  </div>
</template>
