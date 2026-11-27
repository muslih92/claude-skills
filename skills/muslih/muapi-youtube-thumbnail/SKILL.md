---
name: "muapi-youtube-thumbnail"
description: "Design a high-CTR YouTube thumbnail image with overlay-text and placement guidance via muapi.ai."
---

# YouTube Thumbnail

Source: github.com/SamurAIGPT/muapi-skills (skills/library/visual/youtube-thumbnail). Requires the `muapi` CLI and `MUAPI_API_KEY`.

Inputs: title (required), channel_style (default bold, high contrast, bright colors, clean design, YouTube tech aesthetic), subject_description (optional).

## Phase A — Plan

Pick the formula: emotion-first (surprised/curious face plus bold text), 3–5 word high-contrast text overlay, saturated colors that pop in a grid.

## Phase B — Generate

Build the prompt: the subject (or an object/scene dramatizing the topic), mood from channel_style, rule-of-thirds composition with empty space for text, tags "{channel_style}, youtube thumbnail composition, ultra detailed, vibrant, high contrast, 16:9". Call `muapi image generate` with model gpt-image-2-text-to-image, aspect_ratio 16:9. If the user has a face/channel image, use `muapi image edit` to incorporate it.

## Phase C — Text guidance

Return suggested 3–5 bold overlay words that complement the title, where to place them, and a font style (e.g. Impact-style all-caps with black outline).

Notes: never put much text in the prompt — image models render text unreliably; add text in post (Canva/Photoshop). Offer A/B variants only if asked.