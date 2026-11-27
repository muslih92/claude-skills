---
name: "tailwind-daisyui"
description: "Use when styling any web UI with Tailwind CSS v4 and/or daisyUI v5 classes, themes, RTL Arabic layouts, or quick HTML prototypes."
---

# Tailwind CSS v4 + daisyUI v5

Sources: github.com/tailwindlabs/tailwindcss (v4.3.x), github.com/saadeghi/daisyui (v5.8.x).

## Tailwind v4 essentials (NOT v3 syntax)
- No `tailwind.config.js` by default. Config lives in CSS:
```css
@import "tailwindcss";
@theme {
  --color-brand: oklch(0.55 0.15 250);
  --font-sans: "WTT", "IBM Plex Sans Arabic", sans-serif;
}
```
- Install: `npm i tailwindcss @tailwindcss/vite` (Vite) or `@tailwindcss/postcss` (Next/PostCSS) or `@tailwindcss/cli`.
- Laravel (Vite): add `tailwindcss()` plugin in `vite.config.js`, `@import "tailwindcss";` + `@source "../views";` in `resources/css/app.css`.
- Prototype without build: `<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>`.
- Custom utilities: `@utility name { ... }`; variants: `@custom-variant dark (&:where(.dark, .dark *));`.
- Renamed in v4: `shadow-sm`→`shadow-xs`, `shadow`→`shadow-sm`, `rounded`→`rounded-sm`, `outline-none`→`outline-hidden`, `ring`→`ring-3`; `bg-opacity-*` gone → use `bg-black/50`.

## RTL / Arabic
- Set `<html dir="rtl" lang="ar">`.
- Use logical utilities: `ms-* me-* ps-* pe-* start-* end-* text-start text-end border-s border-e rounded-s rounded-e`. Avoid `ml/mr/pl/pr/left/right`.
- Directional overrides: `rtl:rotate-180` for arrows/chevrons, `ltr:`/`rtl:` variants.
- Numbers/codes inside Arabic text: wrap in `<span dir="ltr">`.

## daisyUI v5
- Install: `npm i -D daisyui@latest`, then in CSS:
```css
@import "tailwindcss";
@plugin "daisyui" { themes: light --default, dark --prefersdark; }
```
- CDN prototype: `https://cdn.jsdelivr.net/npm/daisyui@5` + Tailwind browser@4.
- Pure CSS class names; ships no JS. The framework (Blade/Alpine/React/Livewire) owns state.
- Components (61 families): btn, card, modal, drawer, navbar, menu, dropdown, tabs, table, stat, alert, toast, badge, steps, timeline, progress, radial-progress, input, select, textarea, checkbox, toggle, radio, range, fieldset, validator, filter, calendar, chat, dock, skeleton, loading, status, countdown, rating, carousel, collapse, diff, kbd, mask, swap, tooltip, indicator, stack, mockup-*, hero, footer, etc.
- Pattern: base + color + style + size, e.g. `btn btn-primary btn-soft btn-sm`, `badge badge-error badge-outline`.
- Semantic colors only: primary, secondary, accent, neutral, base-100/200/300, info, success, warning, error (+ `-content`). Never hardcode hex for themed parts.
- Custom theme:
```css
@plugin "daisyui/theme" {
  name: "wtco"; default: true; color-scheme: light;
  --color-primary: oklch(0.45 0.12 240);
  --radius-box: 0.75rem;
}
```
- Switch theme: `data-theme="dark"` on `<html>`.
- Modals: prefer `<dialog class="modal">` with `showModal()`.
- v4→v5 changes: `form-control`/`label-text` replaced by `fieldset`/`label`; `bottom-navigation`→`dock`; `card-bordered`→`card-border`; `input-bordered` is default now.

## Workflow
1. Detect Tailwind version from package.json; if v3, don't use v4 syntax (or offer upgrade: `npx @tailwindcss/upgrade`).
2. Prefer daisyUI classes for standard components, Tailwind utilities for layout/spacing.
3. Check contrast in both light and dark themes, and RTL mirroring, before delivering.
4. Combine with ui-ux-pro-max for design decisions.