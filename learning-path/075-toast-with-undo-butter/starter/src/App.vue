<script setup>
import { ref } from "vue";

import ToastStack from "./components/ToastStack.vue";
import { useToast } from "./composables/useToast.js";

const props = defineProps({
  cookies: { type: Number, default: 5 },
});

const jar = ref(props.cookies);
const { show } = useToast();

function eat() {
  if (jar.value === 0) {
    show("The jar is empty!", { error: true });
    return;
  }
  jar.value -= 1;
  show("Ate a cookie", { undo: () => { jar.value += 1; } });
}

function bake() {
  const before = jar.value;
  jar.value += 6;
  show("Baked six cookies", { undo: () => { jar.value = before; } });
}

function wash() {
  show("Washed up");
}
</script>

<template>
  <h1>Cookie jar</h1>
  <p class="jar">{{ jar }} {{ jar === 1 ? "cookie" : "cookies" }} in the jar</p>
  <button class="eat" @click="eat">Eat a cookie</button>
  <button class="bake" @click="bake">Bake</button>
  <button class="wash" @click="wash">Wash up</button>
  <ToastStack />
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; background: #fff7e6; }
.toasts { position: fixed; bottom: 1rem; left: 50%; translate: -50% 0; display: grid; gap: 0.5rem; }
.toast { background: #333; color: #fff; padding: 0.5rem 1rem; border-radius: 8px; display: flex; gap: 0.75rem; align-items: center; }
.toast.error { background: #b00020; }
</style>
