---
name: "muapi-logo-creator"
description: "Engineer minimalist, scalable brand logos from geometric primitives and negative space, generated via muapi.ai."
---

# Logo Creator

Source: github.com/SamurAIGPT/muapi-skills (skills/library/visual/logo-creator, bundled scripts omitted). Requires the `muapi` CLI and `MUAPI_API_KEY` (run `muapi auth configure`); generate with `muapi image generate`.

## Core competencies

1. Geometric primitive construction (circles, squares, triangles).
2. Negative space for secondary meaning.
3. Symbolic abstraction of the brand concept.
4. Scalability from 16px favicon to billboard.

## Logo taxonomy

| Type | Style | Best for |
|---|---|---|
| Pictorial mark | Symbolic | Established brands |
| Abstract mark | Geometric | Tech/modern |
| Lettermark/monogram | Typographic | Long names |
| Emblem | Traditional | Institutions/cafés |
| Mascot | Character | Communities/gaming |

Directives: high-impact monochrome or dual-tone palette; geometric sans-serif pairing; flat design ONLY (no gradients, 3D, textures).

## Prompt optimization (agent must do before generating)

1. Primitive focus: reduce the concept to basic shapes.
2. Negative space: explicitly request a secondary meaning in the empty space.
3. Production constraints: solid colors, monochromatic, flat, no gradients or 3D.
4. Composition: isolated on white background, perfectly centered.

## Protocol

1. Get brand name, core values, industry (and optional concept, style, colors).
2. Write a Geometric Minimalist Brief from the above and generate (use a model that renders text well, e.g. Flux, for the brand name).
3. Return the mark and explain the shape/negative-space logic.

## Guardrails

- Solid white or black background only; no textures, desks or mockups (shirts, cards).
- Avoid thin lines or overlaps that vanish at small sizes.
- Max 3 core geometric elements.