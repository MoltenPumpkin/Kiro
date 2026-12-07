<script setup>
import { reactive, ref } from "vue";

const START = { name: "", species: "dog", age: "", vaccinated: false };

const pet = reactive({ ...START });
const adopted = ref([]);

function ageText() {
  if (pet.age === "") return "Age unknown";
  return pet.age === 1 ? "1 year old" : `${pet.age} years old`;
}

function canAdopt() {
  return pet.name !== "" && !(pet.age < 0);
}

function totalText() {
  const n = adopted.value.length;
  if (n === 0) return "No pets adopted yet.";
  return n === 1 ? "1 pet adopted" : `${n} pets adopted`;
}

function adopt() {
  if (!canAdopt()) return;
  adopted.value.push(`${pet.name} the ${pet.species}`);
  Object.assign(pet, START);
}
</script>

<template>
  <form @submit.prevent="adopt">
    <label>Name <input id="name" v-model.trim="pet.name" autocomplete="off"></label>
    <label>Species
      <select id="species" v-model="pet.species">
        <option value="dog">dog</option>
        <option value="cat">cat</option>
        <option value="rabbit">rabbit</option>
      </select>
    </label>
    <label>Age <input id="age" v-model.number="pet.age" type="number"></label>
    <label><input id="vaccinated" v-model="pet.vaccinated" type="checkbox"> Vaccinated</label>
    <p v-if="pet.age < 0" class="error">Age can't be negative.</p>
    <button id="adopt" :disabled="!canAdopt()">Adopt</button>
  </form>

  <section class="preview">
    <h2 class="preview-name">{{ pet.name || "Your pet" }}</h2>
    <p>
      <span class="preview-species">{{ pet.species }}</span>,
      <span class="preview-age">{{ ageText() }}</span>
    </p>
    <span v-if="pet.vaccinated" class="badge">Vaccinated</span>
  </section>

  <p class="total">{{ totalText() }}</p>
  <ul class="adopted">
    <li v-for="(line, index) in adopted" :key="index">{{ line }}</li>
  </ul>
</template>
