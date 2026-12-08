<template>
  <div>
    <h2>Customers</h2>
    <div class="grid">
      <div class="panel" v-for="c in customers" :key="c.name">
        <h4>{{ c.name }}</h4>
        <p>{{ c.plan }} plan · {{ c.seats }} seats</p>
        <p>{{ c.openTickets }} open tickets · CSAT {{ c.csat }}%</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { customers } from '../data'
</script>

<style scoped>
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 1.1rem; }
h4 { margin: 0 0 .6rem; font-size: 17px; }
p { margin: .3rem 0; color: #555; font-size: 14px; }
</style>
