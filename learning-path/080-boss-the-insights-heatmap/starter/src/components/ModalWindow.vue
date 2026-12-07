<script setup>
// A popup window:  <ModalWindow title="..." @close="..."> body <template #footer>buttons</template> </ModalWindow>
// Closes (emits "close") on the x button, the Escape key, or a click on the
// dimmed background. Teleported to the end of <body>.
import { onMounted, onUnmounted } from "vue";

defineProps({
  title: { type: String, default: "" },
});
const emit = defineEmits(["close"]);

function onKey(event) {
  if (event.key === "Escape") emit("close");
}
onMounted(() => document.addEventListener("keydown", onKey));
onUnmounted(() => document.removeEventListener("keydown", onKey));
</script>

<template>
  <Teleport to="body">
    <div class="modal_backdrop" @click.self="emit('close')">
      <section class="modal" role="dialog" :aria-label="title">
        <header class="modal_header">
          <h2>{{ title }}</h2>
          <button class="close" aria-label="Close" @click="emit('close')">&times;</button>
        </header>
        <div class="modal_body"><slot /></div>
        <footer v-if="$slots.footer" class="modal_footer"><slot name="footer" /></footer>
      </section>
    </div>
  </Teleport>
</template>

<style scoped>
.modal_backdrop {
  position: fixed;
  inset: 0;
  display: grid;
  place-items: center;
  background: rgb(0 0 0 / 0.6);
}
.modal {
  background: #fff;
  color: #222;
  border-radius: 12px;
  padding: 1rem 1.25rem;
  min-width: 18rem;
}
.modal_header { display: flex; justify-content: space-between; align-items: center; }
.modal_header h2 { margin: 0; }
.close { background: none; font-size: 1.5rem; }
.modal_footer { display: flex; justify-content: flex-end; gap: 0.5rem; }
</style>
