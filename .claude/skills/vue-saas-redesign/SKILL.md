---
name: vue-saas-redesign
description: Redesign a Vue 3 application's UI into a modern SaaS-style layout - a vertical left sidebar instead of a top navigation bar (collapsible to an icon rail, inline SVG icons, grouped sections, off-canvas drawer on mobile), a slim top bar, a design-token spacing scale applied consistently across views, and a polished, professional look. Use this skill whenever someone wants to modernize, restyle, refresh, or "make professional" a Vue 3 / Vite app, move nav links from a header into a sidebar, build an admin- or dashboard-style app shell, or fix inconsistent spacing and styling across Vue views, even if they don't say "SaaS" or "sidebar" explicitly.
---

# Vue 3 SaaS redesign

Turn an existing Vue 3 app into a clean SaaS-style interface, like Linear, Stripe or Vercel dashboards: a left sidebar for primary navigation, a slim top bar for page context and utilities, and views that share one spacing scale and one set of surface styles.

This is a **re-skin, not a rewrite**. Routes, data fetching, component APIs, i18n keys and business logic stay exactly as they are. People can then review the change as "the shell and the styles changed" and trust that nothing else did. Anything that would change behavior belongs in the final report as a suggestion, not in the diff.

## Workflow

### 1. Discover the app before changing anything

Read, don't guess. Find:

- **Stack**: `package.json` for the Vue version, `vue-router`, and any styling layer (Tailwind, UnoCSS, Vuetify, Element Plus, PrimeVue, Sass). If the app already uses a CSS framework or component library, build the sidebar with it instead of adding parallel hand-written CSS. Don't add new dependencies unless there's no reasonable alternative. A sidebar needs nothing beyond Vue and the router.
- **The shell**: usually `App.vue`, or a `layouts/` component. Find the current header and nav, and list everything in it: logo or brand text, nav links, search, language switcher, profile menu, notifications. Each of these needs a new home.
- **Routes**: the router config, so the sidebar covers every top-level route. Note routes that exist but aren't in the current nav, and nav links whose labels don't match the route.
- **Conventions**: Options API vs `<script setup>`, JS vs TS, scoped vs global styles, how labels are translated (`t('nav.x')`, `$t`). New code should look like it was written by the same team.
- **Existing visual identity**: brand colors, fonts, and any design-system notes in README or CLAUDE.md. The redesign should feel like a more polished version of *this* product, not a generic template.
- **Project rules**: instructions like "delegate .vue edits to agent X", "no emojis in UI", or a mandated palette take precedence over this skill. If edits must go through a specific agent, give it this skill's path and your plan from step 2.

### 2. Plan the shell (briefly, then build)

Write a short plan and include it in your final report:

- **Nav groups**: cluster routes by what people do. Operations: dashboard, inventory, orders. Finance: spending, invoices. Insights: reports, forecasts. Settings and account sit at the bottom. With five or fewer routes, skip group headings. Headings on two-item groups add noise without helping anyone find anything. Keep the existing order within a group unless it's clearly arbitrary.
- **Icons**: pick one per item from `references/icons.md`, choosing by meaning. A forecast is `trending-up`, a report is `bar-chart`. Inline SVG keeps the bundle free of icon-font dependencies and matches the text color automatically.
- **Where header items go**: brand goes to the top of the sidebar. Primary nav goes to the sidebar. Global utilities (search, language, notifications, profile) go to the right side of the top bar, or the profile can go to the sidebar footer. Secondary toolbars such as filter bars stay directly above the content, inside the main column, because they apply to the page, not the app.
- **Sidebar tone**: if the old header was dark, a dark sidebar keeps brand continuity. If it was light, use a light sidebar with a hairline border. Pick one and note why.

### 3. Build the shell

Use `references/layout.md`. It has a working sidebar component, a state composable, the shell layout and the design tokens. Adapt it to the project's conventions from step 1 rather than pasting it as-is. It's written in `<script setup>` JS, so convert it to the Options API or TS if that's what the app uses.

What has to be true when you're done:

- **Desktop (768px and up)**: the sidebar is sticky at full viewport height and scrolls on its own if the nav is long. A toggle collapses it to an icon rail. Collapsed items show their label as a tooltip (`title`) and keep an `aria-label`. The collapsed state survives reload through `localStorage`, wrapped in try/catch because storage can throw in private mode.
- **Mobile (below 768px)**: the sidebar is off-canvas. A hamburger in the top bar opens it with a backdrop. It closes on backdrop click, Escape and route change, and the body doesn't scroll behind it. The collapse toggle is hidden here, because an icon rail on a phone helps no one.
- **Main column**: the main grid column has `min-width: 0`. Without it, a wide table or chart stretches the grid and causes horizontal scroll, which is the most common bug in sidebar layouts.
- **Active state**: style `router-link-active`, so nested child routes highlight their parent item. `router-link` adds `aria-current="page"` by itself. The root route `/` must not stay highlighted on every page. If `/` is a parent route record in this app, give that one link `exact-active-class`.
- **Top bar**: about 56px tall. It holds the hamburger on mobile, the current page title derived from the active nav item, and the utilities moved out of the old header.
- **Accessibility**: `<nav aria-label="...">`, a real `<button>` with `aria-expanded` for each toggle, visible `:focus-visible` rings, and transitions disabled under `prefers-reduced-motion`.

### 4. Make spacing and surfaces consistent

The shell alone looks like a new frame around old content. The polish comes from the views agreeing with each other. Do this as a sweep with a narrow scope:

1. Put the tokens from `references/layout.md` (spacing scale, radii, shadows, type scale, colors) on `:root` in the global stylesheet. Derive the color tokens from the app's existing palette.
2. Add a few shared primitives globally, only where the app has a matching pattern: page container padding, page header (title, optional subtitle, actions), card surface, card grid gap, and table header and cell styles. Reuse the app's existing class names where they exist (`.card`, `.stat-card`), so the views pick up the change without template edits.
3. Go through each view and component style block and replace values that are off the scale (`13px`, `18px`, `1.3rem`, one-off shadows and radii) with tokens. Change spacing, radius, shadow, border, font-size and color properties only. Leave templates, scripts and layout logic alone unless a wrapper class is the only way to apply the page container.

Restraint is what makes it look professional. One accent color, neutral surfaces, 1px borders or soft shadows (not both heavy), a type scale with about five sizes, and generous but regular whitespace. Don't add gradients, glows or decorative icons that weren't asked for.

### 5. Verify in a real browser

A Vue app can build cleanly and still render a broken layout, so check it running:

1. Run the build (`npm run build`, or whatever `package.json` defines). It must pass.
2. Start the dev server and the API if the views need one. If the default port is busy, use another one (`npx vite --port <n>`).
3. With whatever browser tool is available (Playwright MCP, Claude in Chrome, or a Playwright script), visit every route and check:
   - At 1440px: the sidebar is expanded, the active item is correct, and there are no console errors.
   - At 1440px: the sidebar collapses, and stays collapsed after a reload.
   - At 390px: the drawer is closed by default, opens from the hamburger, and closes when you navigate.
   - At every size: no horizontal page scroll (`document.documentElement.scrollWidth <= window.innerWidth`).
4. Save screenshots of at least the main page in each of the three states. Reviewers judge a redesign by looking at it.

If no browser tool is available, say so plainly in the report and list what was only verified by the build.

### 6. Report

End with a short report:

- The nav plan (groups, icons, where each header item went) and the sidebar tone, with the reason for it
- Files added and files changed, one line each
- Screenshot paths
- Anything you noticed but deliberately didn't change, such as broken links, routes missing from nav, or behavior bugs

## Reference files

- `references/layout.md`: design tokens, the `AppSidebar` component, the `useSidebar` composable, shell template and CSS, and the top bar. Read it before step 3.
- `references/icons.md`: an inline SVG icon set (24x24, stroke-based) and an `AppIcon` component. Read it when mapping nav items to icons.
