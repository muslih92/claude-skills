---
name: "muapi-design-guide"
description: "Create a brand design guide: color palette card, typography sheet, UI kit preview and real-world mockups via muapi.ai."
---

# Brand Design Guide

Source: github.com/SamurAIGPT/muapi-skills (skills/library/visual/design-guide). Requires the `muapi` CLI and `MUAPI_API_KEY` (`muapi auth configure`); for models without a CLI alias use the raw endpoint `https://api.muapi.ai/api/v1/<endpoint>` with header `x-api-key` and poll via `muapi predict wait <request_id>`.

Inputs: brand_name (required), industry (required), style_direction (default modern, minimal, premium), primary_color (optional), existing_logo (optional image URL).

Run the phases in parallel, keeping {style_direction} consistent:

1. Color palette card: `muapi image generate`, model bytedance-seedream-v4.5, 16:9. "Clean design guide color palette card for {brand_name} — {style_direction} style brand for {industry}. 5 swatches: primary, secondary, accent, background, text, each labeled with hex code. Editorial typography, white background, flat design." Include the primary color if given.
2. Typography sheet: same model, 16:9. "Brand typography pairing sheet for {brand_name} — {style_direction}. Heading (large, bold), subheading, body, caption fonts with names, sizes, usage rules. Clean white background."
3. UI kit: model gpt4o-text-to-image, 4:3. "{brand_name} brand design system UI kit — {style_direction} for {industry}: primary and secondary buttons, input field, card, badge/tag, icon set. Consistent brand colors and fonts, light mode, Figma-style component documentation."
4. Application mockup: model nano-banana-pro, 4:3. "{brand_name} brand identity on business card, letterhead and mobile app icon, consistent identity, professional presentation." If an existing logo is given, use `muapi image edit` (nano-banana-pro-edit) with it as reference.

Then present all four as one guide with a written summary: font stack, hex codes, spacing rules, do/don't guidelines; offer a social template or logo next. If no primary color is given, derive one from the industry and style.