<script setup>
import { ref } from "vue";

import ModalWindow from "./ModalWindow.vue";

const props = defineProps({
  // The results, in order (then from the start again): three symbols each.
  spins: {
    type: Array,
    default: () => [
      ["cherry", "bell", "seven"],
      ["cherry", "cherry", "bell"],
      ["bell", "seven", "cherry"],
      ["seven", "seven", "seven"],
    ],
  },
  coins: { type: Number, default: 10 },
});

const reels = ref(["?", "?", "?"]);
const coins = ref(props.coins);
const won = ref(0);
const open = ref(null);          // which popup is open: "rules", "win", "jackpot" or null
let next = 0;

function spin() {
  if (coins.value < 1) return;
  open.value = null;
  coins.value -= 1;
  reels.value = props.spins[next % props.spins.length];
  next += 1;
  const different = new Set(reels.value).size;
  if (different === 1) {
    won.value = 50;
    open.value = "jackpot";
  } else if (different === 2) {
    won.value = 5;
    open.value = "win";
  } else {
    won.value = 0;
  }
  coins.value += won.value;
}
</script>

<template>
  <section class="machine">
    <div class="reels">
      <span v-for="(symbol, index) in reels" :key="index" class="reel">{{ symbol }}</span>
    </div>
    <p class="coins">{{ coins }} coins</p>
    <button class="spin" :disabled="coins < 1" @click="spin">Spin (1 coin)</button>
    <button class="rules" @click="open = 'rules'">Rules</button>
  </section>

  <ModalWindow v-if="open === 'rules'" title="How to play" @close="open = null">
    <p>Each spin costs 1 coin. Two the same wins 5 coins; three the same wins 50.</p>
    <template #footer>
      <button class="ok" @click="open = null">Got it</button>
    </template>
  </ModalWindow>

  <ModalWindow v-if="open === 'win'" title="You won!" @close="open = null">
    <p class="prize">Two of a kind: +{{ won }} coins.</p>
    <template #footer>
      <button class="again" @click="spin">Spin again</button>
      <button class="ok" @click="open = null">Collect</button>
    </template>
  </ModalWindow>

  <ModalWindow v-if="open === 'jackpot'" title="JACKPOT!" @close="open = null">
    <p class="prize">Three of a kind: +{{ won }} coins.</p>
    <template #footer>
      <button class="ok" @click="open = null">Collect</button>
    </template>
  </ModalWindow>
</template>

<style scoped>
.reels { display: flex; gap: 0.5rem; font-size: 2rem; }
.reel { background: #fff; color: #2b193d; border-radius: 8px; padding: 0.5rem 1rem; min-width: 5rem; text-align: center; }
.coins { font-size: 1.25rem; }
</style>
