import { createRouter, createWebHistory } from 'vue-router'
import Home from './views/Home.vue'
import Tickets from './views/Tickets.vue'
import Customers from './views/Customers.vue'
import Agents from './views/Agents.vue'
import KnowledgeBase from './views/KnowledgeBase.vue'
import Analytics from './views/Analytics.vue'
import Settings from './views/Settings.vue'
import SettingsProfile from './views/settings/Profile.vue'
import SettingsBilling from './views/settings/Billing.vue'

export const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: Home },
    { path: '/tickets', component: Tickets },
    { path: '/customers', component: Customers },
    { path: '/agents', component: Agents },
    { path: '/kb', component: KnowledgeBase },
    { path: '/analytics', component: Analytics },
    {
      path: '/settings',
      component: Settings,
      children: [
        { path: '', redirect: '/settings/profile' },
        { path: 'profile', component: SettingsProfile },
        { path: 'billing', component: SettingsBilling }
      ]
    }
  ]
})
