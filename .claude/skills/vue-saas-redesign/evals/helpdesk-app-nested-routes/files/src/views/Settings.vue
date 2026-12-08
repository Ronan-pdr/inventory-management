<template>
  <div>
    <h2>Settings</h2>
    <div class="tabs">
      <router-link to="/settings/profile">Profile</router-link>
      <router-link to="/settings/billing">Billing</router-link>
    </div>
    <router-view />
  </div>
</template>

<style scoped>
.tabs { display: flex; gap: 20px; border-bottom: 1px solid #ddd; margin-bottom: 18px; }
.tabs a { padding: 8px 2px; color: #555; text-decoration: none; }
.tabs a.router-link-active { color: #6d28d9; border-bottom: 2px solid #6d28d9; }
</style>
