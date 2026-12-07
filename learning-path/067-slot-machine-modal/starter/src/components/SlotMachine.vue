<script setup>
import { onMounted, onUnmounted, ref } from "vue";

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

function onKey(event) {
  if (event.key === "Escape") open.value = null;
}
onMounted(() => document.addEventListener("keydown", onKey));
onUnmounted(() => document.removeEventListener("keydown", onKey));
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

  <div v-if="open === 'rules'" class="modal_backdrop" @click.self="open = null">
    <section class="modal" role="dialog" aria-label="How to play">
      <header class="modal_header">
        <h2>How to play</h2>
        <button class="close" aria-label="Close" @click="open = null">&times;</button>
      </header>
      <div class="modal_body">
        <p>Each spin costs 1 coin. Two the same wins 5 coins; three the same wins 50.</p>
      </div>
      <footer class="modal_footer">
        <button class="ok" @click="open = null">Got it</button>
      </footer>
    </section>
  </div>

  <div v-if="open === 'win'" class="modal_backdrop" @click.self="open = null">
    <section class="modal" role="dialog" aria-label="You won!">
      <header class="modal_header">
        <h2>You won!</h2>
        <button class="close" aria-label="Close" @click="open = null">&times;</button>
      </header>
      <div class="modal_body">
        <p class="prize">Two of a kind: +{{ won }} coins.</p>
      </div>
      <footer class="modal_footer">
        <button class="again" @click="spin">Spin again</button>
        <button class="ok" @click="open = null">Collect</button>
      </footer>
    </section>
  </div>

  <div v-if="open === 'jackpot'" class="modal_backdrop" @click.self="open = null">
    <section class="modal" role="dialog" aria-label="JACKPOT!">
      <header class="modal_header">
        <h2>JACKPOT!</h2>
        <button class="close" aria-label="Close" @click="open = null">&times;</button>
      </header>
      <div class="modal_body">
        <p class="prize">Three of a kind: +{{ won }} coins.</p>
      </div>
      <footer class="modal_footer">
        <button class="ok" @click="open = null">Collect</button>
      </footer>
    </section>
  </div>
</template>

<style scoped>
.reels { display: flex; gap: 0.5rem; font-size: 2rem; }
.reel { background: #fff; color: #2b193d; border-radius: 8px; padding: 0.5rem 1rem; min-width: 5rem; text-align: center; }
.coins { font-size: 1.25rem; }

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
