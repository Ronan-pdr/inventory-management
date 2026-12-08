<template>
  <div>
    <h2>Welcome back</h2>
    <div class="stats">
      <div class="panel stat" v-for="s in stats" :key="s.label">
        <div class="label">{{ s.label }}</div>
        <div class="value">{{ s.value }}</div>
      </div>
    </div>
    <div class="panel">
      <h3 style="margin-top:0">Recent tickets</h3>
      <ul class="recent">
        <li v-for="t in tickets.slice(0, 5)" :key="t.id">#{{ t.id }} {{ t.subject }} <span class="badge" :class="t.status">{{ t.status }}</span></li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { tickets } from '../data'
const stats = [
  { label: 'Open tickets', value: tickets.filter((t) => t.status === 'Open').length },
  { label: 'Escalated', value: tickets.filter((t) => t.status === 'Escalated').length },
  { label: 'Avg first response', value: '42m' },
  { label: 'CSAT', value: '94%' }
]
</script>

<style scoped>
.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 15px; }
.stat { padding: 14px 20px; }
.label { color: #777; font-size: 13px; }
.value { font-size: 30px; font-weight: bold; margin-top: 6px; }
.recent { padding-left: 18px; line-height: 2.1; }
</style>
