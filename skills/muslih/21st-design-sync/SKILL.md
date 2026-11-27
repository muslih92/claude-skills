---
name: "21st-design-sync"
description: "Read the project's shadcn/Tailwind design tokens and publish them to 21st.dev as a shareable theme with 21st publish-theme."
---

# 21st Design Sync — publish your project's design as a theme

Source: github.com/21st-dev/skill (skills/21st-design-sync). Publishes the project's light + dark CSS variables to the public 21st.dev theme library via `21st publish-theme <file.css> --name "…"`.

## Pre-flight (always)

1. Auth needs a real API key: `publish-theme` accepts a `21st_sk_…` key only (not a login session). Get one at https://21st.dev/mcp or https://21st.dev/settings/api-keys; pass via `--api-key` or `TWENTYFIRST_TOKEN` / `API_KEY_21ST`. Don't try to mint one.
2. Use the CLI `@21st-dev/cli` (bin `21st`; `npx @21st-dev/cli` if not installed).
3. Publishing is public and outward-facing: a published theme is immediately public (no private option). Confirm with the user before publishing.

## Step 1 — Find the design tokens

Check `app/globals.css`, `src/app/globals.css`, `src/index.css`, `styles/globals.css`, `app/styles/globals.css` for a `:root { … }` block of CSS custom properties (`--background`, `--foreground`, `--card`, `--primary`, `--secondary`, `--muted`, `--accent`, `--destructive`, `--border`, `--input`, `--ring`, `--chart-*`, `--sidebar-*`, `--radius`) and a matching `.dark { … }` block. Keep values exactly as written (hsl, oklch, hex or raw channels). Tailwind v4: only the `:root` and `.dark` values are needed, not `@theme inline`.

## Step 2 — Assemble a valid theme CSS file

The endpoint requires both `:root` and `.dark` to be non-empty. Copy both into a standalone file (e.g. `project-theme.css`). If there's no `.dark`, generate a dark variant (invert lightness, preserve hue/chroma, same token names) before publishing. Keep shadcn-standard token names.

## Step 3 — Name & tag

Name (required, max 50 chars) from the product/brand (package.json, repo, site title); ask if ambiguous. Optional tags such as `dark,minimal,neutral,vibrant,saas`.

## Step 4 — Publish

```bash
21st publish-theme ./project-theme.css --name "Acme" --tags dark,minimal --api-key 21st_sk_…
```

Prints the live URL (`https://21st.dev/community/themes/<slug>`); share it with the user.

## Updating vs re-publishing

- Each `publish-theme` creates a NEW theme (no upsert).
- Change name/tags/visibility: `21st edit <theme-id> --type theme [--name "…"] [--tags a,b]`.
- Change colors: publish a fresh file, then `21st delete <theme-id> --type theme --yes` the old one (soft-unpublish).

## When NOT to use

- Syncing a component library to a Claude Design project → built-in `/design-sync`.
- Publishing a component → `21st-registry`.