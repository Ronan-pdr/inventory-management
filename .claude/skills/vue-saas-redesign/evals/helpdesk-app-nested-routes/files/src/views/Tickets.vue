<template>
  <div>
    <div class="top">
      <h2>Tickets</h2>
      <button class="btn">New ticket</button>
    </div>
    <p v-if="$route.query.q" class="filter">Filtered by "{{ $route.query.q }}"</p>
    <div class="panel">
      <table>
        <thead>
          <tr><th>ID</th><th>Subject</th><th>Customer</th><th>Status</th><th>Priority</th><th>Agent</th><th>Channel</th><th>Created</th><th>Updated</th><th>SLA</th></tr>
        </thead>
        <tbody>
          <tr v-for="t in rows" :key="t.id">
            <td>#{{ t.id }}</td><td>{{ t.subject }}</td><td>{{ t.customer }}</td>
            <td><span class="badge" :class="t.status">{{ t.status }}</span></td>
            <td>{{ t.priority }}</td><td>{{ t.agent }}</td><td>{{ t.channel }}</td>
            <td>{{ t.created }}</td><td>{{ t.updated }}</td><td>{{ t.sla }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { tickets } from '../data'

const route = useRoute()
const rows = computed(() => {
  const q = String(route.query.q || '').toLowerCase()
  return q ? tickets.filter((t) => t.subject.toLowerCase().includes(q)) : tickets
})
</script>

<style scoped>
.top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 11px; }
.filter { color: #6d28d9; font-size: 13px; }
table { border-collapse: collapse; white-space: nowrap; }
th { text-align: left; background: #ede9fe; padding: 9px 14px; font-size: 13px; }
td { padding: 11px 14px; border-top: 1px solid #eee; font-size: 14px; }
</style>
