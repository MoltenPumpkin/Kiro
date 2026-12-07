<template>
  <header class="top">
    <h1>mini-Kiro</h1>
    <nav aria-label="Pages">
      <RouterLink to="/">Today</RouterLink>
      <RouterLink to="/insights">Insights</RouterLink>
      <RouterLink to="/entries">Entries</RouterLink>
      <RouterLink to="/metrics">Metrics</RouterLink>
    </nav>
  </header>
  <main>
    <RouterView />
  </main>
</template>
