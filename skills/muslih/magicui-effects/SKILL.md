---
name: "magicui-effects"
description: "Use when adding animated, eye-catching React components (hero sections, landing pages, marquees, shimmer buttons, globes, number tickers) via Magic UI."
---

# Magic UI

Source: github.com/magicuidesign/magicui — 150+ free animated components (React + TypeScript + Tailwind + Motion). Copy-paste via shadcn CLI; code lives in the project, editable.

## Setup
- Requires a shadcn-initialized project (React/Next.js/Vite, Tailwind v4): `npx shadcn@latest init`.
- Add a component: `npx shadcn@latest add @magicui/<name>` (e.g. `@magicui/marquee`). Files land in `components/ui/`.
- Dependency installed automatically: `motion` (import from `motion/react`).

## Catalog by use
- Text: text-animate, typing-animation, word-rotate, morphing-text, hyper-text, sparkles-text, aurora-text, animated-gradient-text, animated-shiny-text, line-shadow-text, spinning-text, text-reveal, number-ticker, highlighter, kinetic-text, comic-text, video-text, text-3d-flip.
- Buttons: shimmer-button, rainbow-button, shiny-button, pulsating-button, ripple-button, interactive-hover-button, animated-subscribe-button, animated-theme-toggler.
- Backgrounds: dot-pattern, grid-pattern, animated-grid-pattern, interactive-grid-pattern, flickering-grid, retro-grid, ripple, particles, meteors, light-rays, warp-background, striped-pattern, hexagon-pattern, noise-texture, dither-field.
- Cards/borders: magic-card, neon-gradient-card, border-beam, shine-border, glare-hover, bento-grid, backlight.
- Layout/motion: marquee, blur-fade, animated-list, orbiting-circles, animated-beam, dock, scroll-progress, scroll-based-velocity, progressive-blur, lens.
- Showcase: globe, dotted-map, icon-cloud, safari, iphone, android, terminal, file-tree, code-comparison, hero-video-dialog, tweet-card, avatar-circles, animated-circular-progress-bar.
- Fun: confetti, cool-mode, smooth-cursor, pointer.

## Rules
- Use sparingly: 1 hero effect + 2–3 accents per page. Effects must support content, not compete with it.
- Respect `prefers-reduced-motion` (wrap with `useReducedMotion` from motion/react or Tailwind `motion-reduce:`).
- RTL: check marquee direction (`reverse`), animated-beam endpoints, and mirrored arrows; use logical classes (ms/me/ps/pe).
- Heavy items (globe, particles, icon-cloud, warp) → lazy-load / dynamic import, client-only (`"use client"` in Next.js).
- Not for Blade/Laravel-only views (needs React). For Laravel, use with Inertia+React or pick CSS-only alternatives (daisyUI/Tailwind animations).
- Good fit: landing pages for Al-Riyada products, marketing sites, hero/stats sections. Avoid in dense ops dashboards.
- Pair with ui-ux-pro-max and 21st skills for overall design.