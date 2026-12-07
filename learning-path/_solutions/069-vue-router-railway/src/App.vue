<template>
  <header>
    <h1>Kiro Railway</h1>
    <nav>
      <RouterLink to="/">Home</RouterLink>
      <RouterLink to="/north">North</RouterLink>
      <RouterLink to="/south/1">South</RouterLink>
      <RouterLink to="/east">East</RouterLink>
    </nav>
  </header>
  <main>
    <RouterView />
  </main>
</template>

<style>
body { margin: 2rem; font-family: system-ui, sans-serif; background: #fdfaf3; }
nav { display: flex; gap: 1rem; }
nav a { color: #1d3557; }
nav a.router-link-active { font-weight: bold; text-decoration: none; }
.lost { color: #b00020; }
</style>
