---
name: "ui-ux-pro-max"
description: "UI/UX design intelligence for web, mobile, desktop: use when designing, building, reviewing or fixing interfaces, layout, color, typography, accessibility, motion, charts, RTL."
---

# UI/UX Pro Max - Design Intelligence

Adapted from github.com/nextlevelbuilder/ui-ux-pro-max-skill (MIT). This version carries the rule priorities and workflow; the upstream repo's searchable databases (styles, palettes, font pairings, stacks) are not bundled here.

## Rule priorities (decide in this order)

1. Accessibility (CRITICAL): contrast 4.5:1, alt text, keyboard navigation, aria-labels. Never remove focus rings; no icon-only buttons without labels.
2. Touch & interaction (CRITICAL): targets at least 44x44px, 8px+ spacing, loading feedback. No hover-only interactions; no 0ms state changes.
3. Performance (HIGH): WebP/AVIF, lazy loading, reserve space (CLS < 0.1).
4. Style selection (HIGH): match the product type, stay consistent, SVG icons (never emoji as icons), don't mix flat and skeuomorphic randomly.
5. Layout & responsive (HIGH): mobile-first breakpoints, viewport meta, no horizontal scroll, no fixed-px containers, never disable zoom.
6. Typography & color (MEDIUM): 16px base, line-height 1.5, semantic color tokens (no raw hex in components), no gray-on-gray, body text never under 12px.
7. Animation (MEDIUM): motion conveys meaning, context-aware durations, exits faster than enters, animate transform/opacity not width/height, honor prefers-reduced-motion.
8. Forms & feedback (MEDIUM): visible labels (not placeholder-only), errors next to the field, helper text, progressive disclosure.
9. Navigation (HIGH): predictable back, bottom nav max 5 items, deep linking, no overloaded nav.
10. Charts & data (LOW): legends, tooltips, accessible colors, never rely on color alone.

## Workflow

1. Analyze: product type, audience/context, style keywords, and the stack (detect from package.json, pubspec.yaml, composer.json, etc.; never assume one — ask if unclear).
2. For a new page/project, define a design system first: pattern, style, color palette (semantic tokens), font pairing, spacing scale, effects, anti-patterns to avoid. Persist it as a MASTER doc with per-page overrides when the project needs continuity.
3. Optional dials (1-10): variance (minimal to bold), motion (subtle to choreographed), density (spacious to dashboard-dense).
4. Apply stack-specific guidance for the detected framework.
5. RTL (Arabic, Hebrew, Persian, Urdu): mirror layout, icons with direction, carousels, motion paths and charts; check each component, and flag styles that encode reading direction.
6. If a recommendation isn't backed by a verified source, label it as general guidance, not a database match.

## Pre-delivery checklist (app UI)

- Icons are consistent SVG, no emoji; labels on icon-only controls.
- Every interactive element has hover/focus/active/disabled and loading states.
- Light and dark mode both pass contrast; safe areas respected on mobile.
- Touch targets 44px+, keyboard path works, focus visible.
- Reduced-motion respected; no layout shift on load.
- Real content states designed: empty, error, loading.