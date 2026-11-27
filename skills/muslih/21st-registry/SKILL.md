---
name: "21st-registry"
description: "Publish and manage components, themes, templates and your profile on the 21st.dev registry with the 21st CLI."
---

# Publish & manage on the 21st registry

Source: github.com/21st-dev/skill (skills/21st-registry). Publish components, themes and templates, and manage what you've published, through the `21st` CLI.

## Pre-flight (always)

1. Authenticate before publishing. Component publishing, inventory, checkout, metadata editing and unpublishing accept a `21st login` session or a `21st_sk_…` key. Theme/template commands require a real API key from https://21st.dev/settings/api-keys (`--api-key`, `TWENTYFIRST_TOKEN`, or `API_KEY_21ST`).
2. Use the unified `@21st-dev/cli` (bin `21st`).
3. Search before publishing (`21st search "<query>"`) to avoid duplicates.

## Find existing components and drafts

```bash
21st components
21st components --status draft --scope personal --json
21st open component:123
21st open draft:<uuid> --no-open
```

`21st components` lists every accessible personal/Team component and owned draft; narrow with `--status all|draft|published|private` or `--scope all|personal|team:<uuid>`. Keep the stable `component:<id>` or `draft:<uuid>` ref; never substitute a slug. `21st open draft:<uuid>` resumes a Studio draft; `21st open component:<id>` creates/resumes a CLI Review revision from retained code (live component unchanged until published). If the source is already changed locally: `21st publish ./Component.tsx --component component:123 --description "What changed"`. Only the original author can check out code; a Team manager can edit/unpublish metadata. If checkout fails, use the local-source command rather than weakening checks.

## Publish a component

The file path triggers auto-detection (name from export, slug from filename, tags from imports, demo auto-found or synthesised). For a new slug or owned revision the command validates dependencies, builds, creates a Studio draft, opens CLI Review and waits.

```bash
21st publish ./path/to/Component.tsx --to default --description "1-2 sentences: what it does and when to use it"
```

Access: default is `published`; `--private` for team-internal; `21st submit <slug>` afterwards for catalog featuring (publishing never submits silently).

Flags: `--description` (required, 10+ chars, never fabricate), `--name`, `--slug`, `--tags a,b`, `--demo <file>`, `--preview <img>`, `--no-open`, `--registry ui|hooks|blocks|icons`, `--to <library-slug>`, `--visibility published|private`. `--registry-dep` is not supported by CLI Review yet.

### Live controls (knobs panel)

Declare one module-level `settings` object and let the default export take props; the pipeline derives a live panel.

```tsx
const settings = { particleCount: 1000, speed: 0.4, showGrid: true, glowColor: "#7dd3fc", palette: ["#0ea5e9", "#f472b6"], headline: "Ship faster" }
export default function Demo(props: Partial<typeof settings>) {
  const s = { ...settings, ...props }
  return <Hero count={s.particleCount} speed={s.speed} />
}
```

Both halves are required. number → slider, boolean → switch, CSS color → color picker, color array (<=12) → palette, short string (<=120) → text field; nested objects/mixed arrays/long strings → nothing (flatten). Max 24 controls; keys must be plain identifiers (never `key`, `ref`, `constructor`, `prototype`, `__proto__`); values must be literals (no imported constants, computed expressions or spreads); Expo/native demos get no panel. Review labels/ranges in the CLI Review Controls block.

### Required agent review before final publish

1. Make component and demo self-contained; declare every npm import in the nearest `package.json`; no unresolved local/alias imports; confirm the build succeeds. The CLI sends one component file and one demo only (no `21st.json`).
2. Use portable Tailwind semantic tokens (`bg-primary`, `text-primary-foreground`, `bg-background`, `border-border`); in custom CSS use `var(--color-primary)` etc.
3. Never write `oklch(var(--primary))` / `hsl(var(--primary))`; for opacity use `bg-primary/20` or `color-mix()` with `var(--color-primary)`.
4. In CLI Review confirm the Demos (N) count, select every demo, exercise every state in light and dark themes, and work every Controls knob.
5. If the preview is blank, throws, has unresolved dependencies or wrong colors, fix the source and publish again. Don't hardcode the source project's brand color.
6. Wait for the generated Cover (hard gate); video is best-effort. Replace either manually if unrepresentative.

### Updating vs new

Inventory first; use `21st open component:<id>` or `21st publish <file> --component component:<id>`. If a slug collides, confirm with the user and suggest a different `--slug`.

### Hard rules

- Never fabricate a description or publish a file with API keys, secrets, or unsaved edits.
- Inventory first and use stable refs.
- Always search first, ship a useful demo, verify build/dependencies, complete the review, and wait for the cover.

## Publish a theme

CSS must define both `:root` and `.dark`; publishes as public.

```bash
21st publish-theme ./my-theme.css --name "Midnight" [--tags dark,minimal]
```

To generate the CSS from project tokens use `21st-design-sync`.

## Publish a template

Metadata listing (URLs); lands in `draft` for moderation.

```bash
21st publish-template "SaaS Starter" --site https://demo.example.com --preview https://example.com/thumb.png [--description "…"] [--price 49] [--buy-url https://…] [--video https://…] [--tags 1,2]
```

## Edit & delete

```bash
21st edit component:<id> --type component --visibility published|private [--description "…"] [--tags a,b]
21st edit <theme-id> --type theme [--visibility public|private] [--name "New Name"] [--tags a,b]
21st edit <template-id> --type template [--name N] [--description D] [--tags 1,2]
21st delete component:<id> --type component --yes   # unpublish (reversible)
21st delete <id> --type theme|template --yes         # theme: unpublish; template: PERMANENT
21st submit <slug> ; 21st withdraw <slug> ; 21st resubmit <slug> ; 21st remove-from-catalog <slug>
```

Delete always requires `--yes`. Template visibility is moderation-controlled. Theme/template management requires an API key.

## Profile page (bento board)

```bash
21st profile get [--json]
21st profile set --file board.json     # FULL REPLACE — read the current board first
21st profile set --clear
21st profile upload ./cover.png        # prints a url
```

`board.json` is an array of blocks, e.g. `{"type":"component","demoId":143}`, `{"type":"library","refId":"<id>"}`, `{"type":"social","url":"https://x.com/you"}`, `{"type":"note","text":"…"}`, `{"type":"hire","headline":"…","url":"…"}`, `{"type":"divider"}`, `{"type":"image","mediaUrl":"<url from profile upload>"}`. Types: component (your own demoId), social, note, hire/pro/support, library, image, divider. Optional `w`/`h` (1-3 wide / 1-2 tall). Order = array order.

## Teams & config

```bash
21st teams ; 21st team <teamId> ; 21st team-lists <teamId> ; 21st team-components <teamId> [--library <id>]
21st init --client cursor|claude|codex|vscode|devin [--write]
```