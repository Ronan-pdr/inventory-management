<template>
  <div>
    <header class="header">
      <div class="brand">HelpDeskly <small>Admin</small></div>
      <nav class="links">
        <router-link to="/">Home</router-link>
        <router-link to="/tickets">Tickets</router-link>
        <router-link to="/customers">Customers</router-link>
        <router-link to="/agents">Agents</router-link>
        <router-link to="/kb">Knowledge Base</router-link>
        <router-link to="/analytics">Analytics</router-link>
        <router-link to="/settings">Settings</router-link>
      </nav>
      <input v-model="query" class="search" placeholder="Search tickets..." @keyup.enter="search" />
      <button class="bell" @click="unread = 0">Alerts ({{ unread }})</button>
      <div class="avatar" :title="user.name">{{ initials }}</div>
    </header>
    <div class="content">
      <router-view />
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const query = ref('')
const unread = ref(3)
const user = { name: 'Taylor Morgan' }
const initials = computed(() => user.name.split(' ').map((p) => p[0]).join(''))

function search() {
  router.push({ path: '/tickets', query: { q: query.value } })
}
</script>

<style scoped>
.header { display: flex; align-items: center; gap: 14px; background: #4c1d95; color: white; padding: 10px 22px; }
.brand { font-weight: bold; font-size: 19px; margin-right: 18px; }
.brand small { font-weight: normal; opacity: .7; font-size: 12px; }
.links { display: flex; gap: 3px; }
.links a { color: #ddd6fe; text-decoration: none; padding: 7px 11px; border-radius: 4px; font-size: 14px; }
.links a.router-link-active { background: #6d28d9; color: white; }
.search { margin-left: auto; padding: 6px 10px; border-radius: 4px; border: none; width: 200px; }
.bell { background: transparent; color: white; border: 1px solid #a78bfa; padding: 5px 9px; border-radius: 4px; cursor: pointer; }
.avatar { width: 34px; height: 34px; border-radius: 50%; background: #a78bfa; display: grid; place-items: center; font-weight: bold; }
.content { padding: 25px 30px; }
</style>
