---
name: "muapi-brand-kit"
description: "Generate a cohesive brand visual kit: two logo concepts, color moodboard, pattern, palette and typography pairings via muapi.ai."
---

# Brand Kit

Source: github.com/SamurAIGPT/muapi-skills (skills/library/visual/brand-kit). Requires the `muapi` CLI and `MUAPI_API_KEY` (`muapi auth configure`). Fallback for models without a CLI alias: `curl -X POST https://api.muapi.ai/api/v1/<endpoint> -H "x-api-key: $MUAPI_API_KEY" -H 'content-type: application/json' -d '{...}'` then `muapi predict wait <request_id>`.

## Inputs

- brand_name (required), industry (required)
- personality (default: modern, trustworthy, approachable)
- color_preference (optional)

Gather missing inputs from the user; substitute them into the prompts below.

## Phase A — Visual exploration (run in parallel)

1. Logo A: `muapi image generate`, model gpt-image-2-text-to-image, 1:1. "Minimalist logo for '{brand_name}', {industry} brand, {personality}. Clean vector-style, white background, professional. {color_preference}"
2. Logo B: model nano-banana-2, 1:1. "Modern logo mark + wordmark for '{brand_name}', {industry}, {personality}. Bold, distinctive, scalable icon design, white background. {color_preference}"
3. Moodboard: model nano-banana-pro, 16:9. "Brand moodboard for a {personality} {industry} brand called '{brand_name}'. 5 color swatches, 4 lifestyle photo tiles, typography samples. Flat lay, white background. {color_preference}"
4. Pattern: model nano-banana-2, 1:1. "Seamless brand pattern for {brand_name}, {industry}, {personality}. Subtle, tileable, modern. {color_preference}"

## Phase B — Deliverables

Return: the four assets; a 5-color palette with hex and roles (Primary, Secondary, Accent, Neutral Light, Neutral Dark); two Google Font pairings fitting the personality; usage guidance and color do/don'ts.

## Notes

- If the user has reference images, analyze their style first.
- Suggest logo A for digital-first brands, logo B for physical/retail.