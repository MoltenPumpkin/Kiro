<script setup>
import { useStoredSetting } from "../composables/useStoredSetting.js";

const DEFAULTS = { theme: "system", layout: "cards", fontSize: 16, showNumbers: false };

const theme = useStoredSetting("locker.theme", DEFAULTS.theme,
  (value) => ["light", "dark", "system"].includes(value));
const layout = useStoredSetting("locker.layout", DEFAULTS.layout,
  (value) => ["cards", "cells"].includes(value));
const fontSize = useStoredSetting("locker.fontSize", DEFAULTS.fontSize,
  (value) => Number.isInteger(value) && value >= 12 && value <= 24);
const showNumbers = useStoredSetting("locker.showNumbers", DEFAULTS.showNumbers,
  (value) => typeof value === "boolean");

function reset() {
  theme.value = DEFAULTS.theme;
  layout.value = DEFAULTS.layout;
  fontSize.value = DEFAULTS.fontSize;
  showNumbers.value = DEFAULTS.showNumbers;
}
</script>

<template>
  <section class="settings">
    <fieldset>
      <legend>Theme</legend>
      <label><input v-model="theme" type="radio" name="theme" value="light" class="theme-light-choice"> Light</label>
      <label><input v-model="theme" type="radio" name="theme" value="dark" class="theme-dark-choice"> Dark</label>
      <label><input v-model="theme" type="radio" name="theme" value="system" class="theme-system-choice"> Same as my device</label>
    </fieldset>
    <label>Today page layout
      <select id="layout" v-model="layout">
        <option value="cards">Cards</option>
        <option value="cells">Cells</option>
      </select>
    </label>
    <label>Text size <input id="font-size" v-model.number="fontSize" type="number" min="12" max="24"></label>
    <label><input id="show-numbers" v-model="showNumbers" type="checkbox"> Show numbers on the calendar</label>
    <button class="reset" @click="reset">Reset to defaults</button>

    <div class="preview" :class="[`theme-${theme}`, `layout-${layout}`]" :style="{ fontSize: `${fontSize}px` }">
      <p class="summary">Theme {{ theme }}, {{ layout }}, {{ fontSize }}px, numbers {{ showNumbers ? "on" : "off" }}.</p>
    </div>
  </section>
</template>
