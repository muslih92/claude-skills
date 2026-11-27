---
name: "muapi-ui-design"
description: "Generate high-fidelity UI/UX mockups for mobile and web using Atomic Design principles via muapi.ai."
---

# UI/UX Design Mockup

Source: github.com/SamurAIGPT/muapi-skills (skills/library/visual/ui-design, bundled script omitted). Requires the `muapi` CLI and `MUAPI_API_KEY`; generate with `muapi image generate`.

## Intent mapping

| Intent | Style | Layout | Focus |
|---|---|---|---|
| Enterprise SaaS | Modern/clean | Dashboard/grid | Data density |
| Consumer app | Glassmorphism | F-pattern / cards | Visual flair |
| E-commerce | Minimalist | Z-pattern / product grid | Conversion |
| Portfolio | Brutalist | Asymmetric | Identity |
| Utility/tool | Neomorphism | Control panel | Tactile feedback |

Tokens: geometric sans (Inter/Roboto) for tech, serif (Playfair) for luxury; 8pt spacing grid; WCAG 2.1 accessible palettes; shadow depth vs flat layers.

## Prompt optimization (agent must do before generating)

Expand the user's brief into a design specification:

1. Atomic structure: name specific atoms (glassmorphic buttons, inputs with 4px radius, icon sidebar).
2. Hierarchy: F-pattern for content-heavy, Z-pattern for landing pages, grid for dashboards.
3. Tokens: Inter sans-serif, 8pt spacing, high-contrast colors.
4. Enforce flat design or glassmorphism to avoid "photograph of a screen" results.

## Protocol

1. Collect feature list, target audience, platform (mobile/web), theme (light/dark), style.
2. Build the UX brief and generate the mockup (use Flux for legible headers; placeholder text for body copy).

## Guardrails

- Pure UI only: no hands, physical phones or desks.
- No low-contrast text on bright backgrounds.
- Keep atoms consistent within one page.

For building the real UI in code, combine with ui-ux-pro-max and the 21st skills.