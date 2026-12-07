<script setup>
const links = [
  { label: "Today", icon: "☀" },
  { label: "Insights", icon: "▦" },
  { label: "Entries", icon: "☰" },
  { label: "Settings", icon: "⚙" },
];
const cards = ["Water", "Steps", "Sleep", "Reading", "Stretch", "Mood"];
</script>

<template>
  <div class="layout">
    <nav class="sidebar" aria-label="Pages">
      <a v-for="link in links" :key="link.label" class="nav-link" href="#" :aria-label="link.label">
        <span class="icon" aria-hidden="true">{{ link.icon }}</span>
        <span class="label">{{ link.label }}</span>
      </a>
    </nav>
    <main>
      <h1>Today</h1>
      <div class="cards">
        <article v-for="name in cards" :key="name" class="card">
          <h2>{{ name }}</h2>
          <p>Nothing logged yet.</p>
        </article>
      </div>
    </main>
  </div>
</template>
