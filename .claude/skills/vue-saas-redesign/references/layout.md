# Layout reference

A working baseline for the SaaS shell. It's written as `<script setup>` + plain CSS. Adapt names, API style and the styling layer to the project, and keep the behavior.

Contents:
1. Design tokens
2. `useSidebar` composable
3. `AppSidebar.vue`
4. Shell in `App.vue` (top bar included)
5. Shell CSS
6. Shared view primitives

---

## 1. Design tokens

Put these on `:root` in the global stylesheet. The numbers are the point: a 4px-based spacing scale and about five font sizes. Replace the colors with ones derived from the app's existing palette. Keep one accent.

```css
:root {
  /* Spacing: 4px base. Use only these. */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;

  /* Radius */
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 12px;

  /* Elevation: soft, low-contrast */
  --shadow-sm: 0 1px 2px rgb(15 23 42 / 0.05);
  --shadow-md: 0 1px 3px rgb(15 23 42 / 0.08), 0 4px 12px rgb(15 23 42 / 0.05);
  --shadow-lg: 0 10px 30px rgb(15 23 42 / 0.12);

  /* Type */
  --font-sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --text-xs: 12px;
  --text-sm: 13px;
  --text-base: 14px;
  --text-lg: 16px;
  --text-xl: 20px;
  --text-2xl: 24px;

  /* Color: neutrals (slate) + one accent. Swap for the brand. */
  --color-bg: #f8fafc;
  --color-surface: #ffffff;
  --color-surface-muted: #f1f5f9;
  --color-border: #e2e8f0;
  --color-text: #0f172a;
  --color-text-muted: #64748b;
  --color-primary: #2563eb;
  --color-primary-soft: #eff6ff;
  --color-focus: #2563eb;

  /* Status colors stay as the app already defines them; alias them here if useful */

  /* Shell */
  --sidebar-width-expanded: 248px;
  --sidebar-width-collapsed: 68px;
  --topbar-height: 56px;

  /* Sidebar, light variant */
  --sidebar-bg: #ffffff;
  --sidebar-border: var(--color-border);
  --sidebar-text: #334155;
  --sidebar-text-muted: #94a3b8;
  --sidebar-hover-bg: #f1f5f9;
  --sidebar-active-bg: var(--color-primary-soft);
  --sidebar-active-text: var(--color-primary);
}

/* Dark sidebar variant: use when the old header was dark */
/*
:root {
  --sidebar-bg: #0f172a;
  --sidebar-border: #1e293b;
  --sidebar-text: #cbd5e1;
  --sidebar-text-muted: #64748b;
  --sidebar-hover-bg: #1e293b;
  --sidebar-active-bg: #1e293b;
  --sidebar-active-text: #ffffff;
}
*/
```

---

## 2. `useSidebar` composable

The state lives at module scope, so the sidebar, top bar and shell all share one instance. Storage access is wrapped because `localStorage` throws in some privacy modes. If the app uses SSR, read storage in `onMounted` instead of at import time.

```js
// src/composables/useSidebar.js
import { ref, watch } from 'vue'

const STORAGE_KEY = 'sidebar-collapsed'

function readCollapsed() {
  try {
    return localStorage.getItem(STORAGE_KEY) === '1'
  } catch {
    return false
  }
}

const collapsed = ref(readCollapsed())
const mobileOpen = ref(false)

watch(collapsed, (value) => {
  try {
    localStorage.setItem(STORAGE_KEY, value ? '1' : '0')
  } catch {
    // Storage unavailable; the preference just won't persist
  }
})

watch(mobileOpen, (open) => {
  document.body.style.overflow = open ? 'hidden' : ''
})

export function useSidebar() {
  return {
    collapsed,
    mobileOpen,
    toggleCollapsed: () => { collapsed.value = !collapsed.value },
    openMobile: () => { mobileOpen.value = true },
    closeMobile: () => { mobileOpen.value = false }
  }
}
```

---

## 3. `AppSidebar.vue`

`groups` is the nav plan from step 2. Labels come from the app's i18n if it has one. Use the same `t()` calls the old header used.

```vue
<template>
  <aside
    id="app-sidebar"
    class="sidebar"
    :class="{ 'is-collapsed': collapsed, 'is-open': mobileOpen }"
  >
    <div class="sidebar__brand">
      <span class="sidebar__logo" aria-hidden="true">{{ brandName.charAt(0) }}</span>
      <div class="sidebar__brand-text">
        <span class="sidebar__name">{{ brandName }}</span>
        <span v-if="brandSubtitle" class="sidebar__subtitle">{{ brandSubtitle }}</span>
      </div>
      <button
        class="sidebar__close"
        type="button"
        aria-label="Close navigation"
        @click="closeMobile"
      >
        <AppIcon name="x" />
      </button>
    </div>

    <nav class="sidebar__nav" aria-label="Main navigation">
      <div v-for="group in groups" :key="group.id" class="sidebar__group">
        <p v-if="group.label" class="sidebar__group-label">{{ group.label }}</p>
        <ul class="sidebar__list">
          <li v-for="item in group.items" :key="item.to">
            <router-link
              :to="item.to"
              class="sidebar__link"
              :title="collapsed ? item.label : undefined"
              :aria-label="collapsed ? item.label : undefined"
            >
              <AppIcon :name="item.icon" class="sidebar__icon" />
              <span class="sidebar__label">{{ item.label }}</span>
            </router-link>
          </li>
        </ul>
      </div>
    </nav>

    <div class="sidebar__footer">
      <slot name="footer" />
      <button
        class="sidebar__collapse"
        type="button"
        :aria-expanded="!collapsed"
        aria-controls="app-sidebar"
        :aria-label="collapsed ? 'Expand sidebar' : 'Collapse sidebar'"
        :title="collapsed ? 'Expand sidebar' : 'Collapse sidebar'"
        @click="toggleCollapsed"
      >
        <AppIcon :name="collapsed ? 'chevron-right' : 'chevron-left'" />
        <span class="sidebar__label">Collapse</span>
      </button>
    </div>
  </aside>
  <div v-if="mobileOpen" class="sidebar-backdrop" @click="closeMobile" />
</template>

<script setup>
import AppIcon from './AppIcon.vue'
import { useSidebar } from '../composables/useSidebar'

defineProps({
  brandName: { type: String, required: true },
  brandSubtitle: { type: String, default: '' },
  // [{ id, label?, items: [{ to, label, icon }] }]
  groups: { type: Array, required: true }
})

const { collapsed, mobileOpen, toggleCollapsed, closeMobile } = useSidebar()
</script>

<style scoped>
.sidebar {
  position: sticky;
  top: 0;
  height: 100vh;
  width: var(--sidebar-width-expanded);
  display: flex;
  flex-direction: column;
  background: var(--sidebar-bg);
  border-right: 1px solid var(--sidebar-border);
  color: var(--sidebar-text);
  transition: width 0.2s ease;
  overflow: hidden;
}
.sidebar.is-collapsed { width: var(--sidebar-width-collapsed); }

.sidebar__brand {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  height: var(--topbar-height);
  padding: 0 var(--space-4);
  border-bottom: 1px solid var(--sidebar-border);
  flex-shrink: 0;
}
.sidebar__logo {
  width: 32px;
  height: 32px;
  flex-shrink: 0;
  display: grid;
  place-items: center;
  border-radius: var(--radius-md);
  background: var(--color-primary);
  color: #fff;
  font-weight: 700;
  font-size: var(--text-base);
}
.sidebar__brand-text { display: flex; flex-direction: column; min-width: 0; }
.sidebar__name {
  font-weight: 600;
  font-size: var(--text-base);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.sidebar__subtitle {
  font-size: var(--text-xs);
  color: var(--sidebar-text-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.sidebar__nav {
  flex: 1;
  overflow-y: auto;
  padding: var(--space-4) var(--space-3);
}
.sidebar__group + .sidebar__group { margin-top: var(--space-6); }
.sidebar__group-label {
  margin: 0 0 var(--space-2);
  padding: 0 var(--space-3);
  font-size: var(--text-xs);
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--sidebar-text-muted);
  white-space: nowrap;
}
.sidebar__list { list-style: none; margin: 0; padding: 0; display: grid; gap: 2px; }

.sidebar__link,
.sidebar__collapse {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  height: 36px;
  padding: 0 var(--space-3);
  border-radius: var(--radius-md);
  color: inherit;
  font-size: var(--text-base);
  font-weight: 500;
  text-decoration: none;
  white-space: nowrap;
  transition: background 0.15s ease, color 0.15s ease;
}
.sidebar__link:hover,
.sidebar__collapse:hover { background: var(--sidebar-hover-bg); }
/* router-link-active also covers nested children (/settings/billing lights up
   /settings). In Vue Router 4 it follows matched route records, not path
   prefixes, so a top-level "/" link stays inactive on other pages. If "/" is
   a parent record of everything, add exact-active-class to that one link. */
.sidebar__link.router-link-active {
  background: var(--sidebar-active-bg);
  color: var(--sidebar-active-text);
}
.sidebar__link:focus-visible,
.sidebar__collapse:focus-visible,
.sidebar__close:focus-visible {
  outline: 2px solid var(--color-focus);
  outline-offset: 2px;
}
.sidebar__icon { width: 20px; height: 20px; flex-shrink: 0; }

.sidebar__footer {
  padding: var(--space-3);
  border-top: 1px solid var(--sidebar-border);
  flex-shrink: 0;
}
.sidebar__collapse {
  width: 100%;
  border: 0;
  background: none;
  cursor: pointer;
  color: var(--sidebar-text-muted);
}

/* Collapsed rail: hide text, center icons */
.sidebar.is-collapsed .sidebar__label,
.sidebar.is-collapsed .sidebar__brand-text,
.sidebar.is-collapsed .sidebar__group-label { display: none; }
.sidebar.is-collapsed .sidebar__link,
.sidebar.is-collapsed .sidebar__collapse { justify-content: center; padding: 0; }
.sidebar.is-collapsed .sidebar__brand { justify-content: center; padding: 0; }
.sidebar.is-collapsed .sidebar__group + .sidebar__group {
  margin-top: var(--space-3);
  padding-top: var(--space-3);
  border-top: 1px solid var(--sidebar-border);
}

.sidebar__close {
  display: none;
  margin-left: auto;
  border: 0;
  background: none;
  color: var(--sidebar-text-muted);
  cursor: pointer;
  padding: var(--space-1);
  border-radius: var(--radius-sm);
}

/* Mobile: off-canvas drawer; collapse has no meaning here */
@media (max-width: 767px) {
  .sidebar,
  .sidebar.is-collapsed {
    position: fixed;
    inset: 0 auto 0 0;
    z-index: 50;
    width: min(var(--sidebar-width-expanded), 85vw);
    transform: translateX(-100%);
    transition: transform 0.2s ease;
    box-shadow: var(--shadow-lg);
  }
  .sidebar.is-open { transform: none; }
  .sidebar.is-collapsed .sidebar__label,
  .sidebar.is-collapsed .sidebar__brand-text,
  .sidebar.is-collapsed .sidebar__group-label { display: revert; }
  .sidebar.is-collapsed .sidebar__link { justify-content: flex-start; padding: 0 var(--space-3); }
  .sidebar.is-collapsed .sidebar__brand { justify-content: flex-start; padding: 0 var(--space-4); }
  .sidebar__close { display: inline-flex; }
  .sidebar__collapse { display: none; }
  .sidebar-backdrop {
    position: fixed;
    inset: 0;
    z-index: 40;
    background: rgb(15 23 42 / 0.4);
  }
}
@media (min-width: 768px) {
  .sidebar-backdrop { display: none; }
}

@media (prefers-reduced-motion: reduce) {
  .sidebar, .sidebar__link, .sidebar__collapse { transition: none; }
}
</style>
```

The `display: revert` for collapsed labels on mobile matters. Without it, a user who collapsed the sidebar on desktop gets an icon-only drawer on their phone.

---

## 4. Shell in `App.vue`

The old header's contents get moved here. Keep the existing components (language switcher, profile menu, filter bar, modals) and their props and events unchanged. Only their position changes.

```vue
<template>
  <div class="app-shell">
    <AppSidebar
      :brand-name="t('nav.companyName')"
      :brand-subtitle="t('nav.subtitle')"
      :groups="navGroups"
    />

    <div class="app-main">
      <header class="topbar">
        <button
          class="topbar__menu"
          type="button"
          aria-label="Open navigation"
          aria-controls="app-sidebar"
          :aria-expanded="mobileOpen"
          @click="openMobile"
        >
          <AppIcon name="menu" />
        </button>
        <h1 class="topbar__title">{{ pageTitle }}</h1>
        <div class="topbar__actions">
          <!-- utilities moved from the old header, unchanged -->
          <LanguageSwitcher />
          <ProfileMenu />
        </div>
      </header>

      <!-- page-scoped toolbars (filter bars etc.) stay above content -->
      <FilterBar />

      <main class="page">
        <router-view />
      </main>
    </div>
  </div>
  <!-- global modals stay where they were -->
</template>

<script setup>
import { computed, watch, onMounted, onBeforeUnmount } from 'vue'
import { useRoute } from 'vue-router'
import { useSidebar } from './composables/useSidebar'

const route = useRoute()
const { t } = useI18n() // or whatever the app uses for labels
const { mobileOpen, openMobile, closeMobile } = useSidebar()

const navGroups = computed(() => [
  {
    id: 'operations',
    label: 'Operations',
    items: [
      { to: '/', label: t('nav.overview'), icon: 'dashboard' },
      { to: '/inventory', label: t('nav.inventory'), icon: 'package' }
    ]
  }
  // ...
])

// The page title comes from the nav, so it needs no route meta
const pageTitle = computed(() => {
  const items = navGroups.value.flatMap((g) => g.items)
  return items.find((i) => i.to === route.path)?.label ?? ''
})

// The drawer closes on navigation and on Escape
watch(() => route.fullPath, closeMobile)
const onKey = (e) => { if (e.key === 'Escape') closeMobile() }
onMounted(() => window.addEventListener('keydown', onKey))
onBeforeUnmount(() => window.removeEventListener('keydown', onKey))
</script>
```

If the views already render their own `<h1>`, consider showing the page title in the top bar at a smaller size, or leave it out, so the title doesn't appear twice.

---

## 5. Shell CSS (global)

```css
*, *::before, *::after { box-sizing: border-box; }

body {
  margin: 0;
  font-family: var(--font-sans);
  font-size: var(--text-base);
  line-height: 1.5;
  color: var(--color-text);
  background: var(--color-bg);
  -webkit-font-smoothing: antialiased;
}

.app-shell {
  display: flex;
  min-height: 100vh;
}

/* min-width: 0 stops wide tables and charts from widening the page */
.app-main {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
}

.topbar {
  position: sticky;
  top: 0;
  z-index: 30;
  height: var(--topbar-height);
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: 0 var(--space-6);
  background: color-mix(in srgb, var(--color-surface) 85%, transparent);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--color-border);
}
.topbar__title {
  margin: 0;
  font-size: var(--text-lg);
  font-weight: 600;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.topbar__actions {
  margin-left: auto;
  display: flex;
  align-items: center;
  gap: var(--space-2);
}
.topbar__menu {
  display: none;
  width: 36px;
  height: 36px;
  place-items: center;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  background: var(--color-surface);
  color: var(--color-text);
  cursor: pointer;
}
.topbar__menu svg { width: 20px; height: 20px; }

.page {
  flex: 1;
  width: 100%;
  max-width: 1440px;
  margin: 0 auto;
  padding: var(--space-8);
}

@media (max-width: 767px) {
  .topbar { padding: 0 var(--space-4); }
  .topbar__menu { display: inline-grid; }
  .page { padding: var(--space-4); }
}

:focus-visible { outline: 2px solid var(--color-focus); outline-offset: 2px; }
```

---

## 6. Shared view primitives

Only add the primitives that match patterns the views already use, and reuse the existing class names. If views use `.card`, style `.card`, and don't introduce `.surface` alongside it.

```css
/* Page header inside views */
.page-header {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: var(--space-4);
  margin-bottom: var(--space-6);
}
.page-header h2 { margin: 0; font-size: var(--text-xl); font-weight: 600; }
.page-header p { margin: var(--space-1) 0 0; color: var(--color-text-muted); }

/* Card surface */
.card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  padding: var(--space-6);
}

/* Grids of cards and stats */
.stats-grid, .card-grid { display: grid; gap: var(--space-6); }

/* Tables */
table { width: 100%; border-collapse: collapse; font-size: var(--text-base); }
th {
  text-align: left;
  font-size: var(--text-xs);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--color-text-muted);
  background: var(--color-surface-muted);
  padding: var(--space-3) var(--space-4);
  border-bottom: 1px solid var(--color-border);
}
td { padding: var(--space-3) var(--space-4); border-bottom: 1px solid var(--color-border); }
tbody tr:hover { background: var(--color-surface-muted); }

/* A container for wide tables, so they scroll instead of the page */
.table-container { overflow-x: auto; }
```

When sweeping scoped styles in views, map off-scale values to the nearest token. For example, `margin-bottom: 1.25rem` becomes `var(--space-5)`, `padding: 18px` becomes `var(--space-4)` or `var(--space-5)` depending on what sits next to it, and `border-radius: 10px` becomes `var(--radius-lg)`. Neighbouring elements should land on the same step.
