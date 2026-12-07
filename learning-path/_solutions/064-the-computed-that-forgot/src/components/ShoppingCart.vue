<script setup>
import { computed, ref, watch } from "vue";

// The items to start with, from the parent: [{ name, price, qty }].
const props = defineProps({
  start: { type: Array, default: () => [] },
});

const GIFT = { name: "Free sticker", price: 0, qty: 1, gift: true };
const GIFT_FROM = 20;

const items = ref(props.start.map((item) => ({ ...item })));

const count = computed(() => items.value.reduce((sum, item) => sum + item.qty, 0));
const total = computed(() => items.value.reduce((sum, item) => sum + item.price * item.qty, 0));

// One free sticker while the total is $20 or more. Only change `items` when
// it needs changing, or this watcher would trigger itself forever.
watch(items, () => {
  const hasGift = items.value.some((item) => item.gift);
  if (total.value >= GIFT_FROM && !hasGift) {
    items.value.push({ ...GIFT });
  } else if (total.value < GIFT_FROM && hasGift) {
    items.value = items.value.filter((item) => !item.gift);
  }
}, { deep: true, immediate: true });

function more(item) {
  item.qty = item.qty + 1;
}

function remove(item) {
  items.value = items.value.filter((other) => other !== item);
}

function money(amount) {
  return `$${amount.toFixed(2)}`;
}
</script>

<template>
  <section class="cart">
    <p v-if="items.length === 0" class="empty">Your cart is empty.</p>
    <ul v-else>
      <li v-for="item in items" :key="item.name + (item.gift ? '-gift' : '')"
          class="item" :class="{ gift: item.gift }">
        <span class="name">{{ item.name }}</span>
        <template v-if="!item.gift">
          <input v-model.number="item.qty" class="qty" type="number" min="1">
          <button class="more" @click="more(item)">+</button>
          <button class="remove" @click="remove(item)">Remove</button>
        </template>
      </li>
    </ul>
    <p class="count">{{ count }} {{ count === 1 ? "item" : "items" }}</p>
    <p class="total">Total: {{ money(total) }}</p>
  </section>
</template>
