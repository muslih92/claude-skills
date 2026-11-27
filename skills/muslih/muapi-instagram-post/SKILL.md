---
name: "muapi-instagram-post"
description: "Create an on-brand Instagram post: hero image plus caption and hashtags via muapi.ai."
---

# Instagram Post

Source: github.com/SamurAIGPT/muapi-skills (skills/library/social/instagram-post). Requires the `muapi` CLI and `MUAPI_API_KEY`.

Inputs: brief (required), brand_style (default modern, vibrant, clean typography, lifestyle photography aesthetic), format (1:1 feed square, 4:5 portrait, 9:16 Reels; default 1:1).

## Phase A — Hero image

Write an atmosphere-rich prompt from the brief and style: lighting direction, color palette, mood, subject placement, lens feel; clean, punchy, single focal point; append "{brand_style}, social media photography, highly detailed". Call `muapi image generate` with model nano-banana-2 and aspect_ratio = format. If the user supplied a product/subject image, use `muapi image edit` instead for consistency.

## Phase B — Caption & hashtags

Return a 2–4 line caption (hook first, then brand message, then CTA) and a separate block of 15–20 hashtags mixing niche, mid-tier and broad.

Notes: the image must communicate the brief within 2 seconds. For 9:16 covers suggest on-screen text placement. Generate one variant only unless asked for more.