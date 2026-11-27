---
name: "obsidian-cli-tools"
description: "Use to operate Obsidian vaults from the terminal: Obsidian CLI (notes, search, tasks, plugin/theme dev), Obsidian Headless `ob` (Sync/Publish), Defuddle web-to-Markdown, Knap templates."
---

# Obsidian command-line tools

Sources: github.com/obsidianmd/obsidian-skills (obsidian-cli, obsidian-headless, defuddle, knap), official docs github.com/obsidianmd/obsidian-help → help.obsidian.md/cli, /headless.
For note syntax use the obsidian-notes-bases skill; for .canvas use json-canvas. If the user only has files (no app), edit them directly.

## 1. Obsidian CLI (`obsidian`, needs the desktop app open)
- Check: `obsidian help`. If missing, point to help.obsidian.md/cli to enable it. It ships with the installer — do NOT `npm i obsidian-cli` (unrelated). WSL: run `Obsidian.com`, not `.exe`.
- Exit status is 0 even on failure → read output before claiming success. Quote values; pass note text as literal data.
- Syntax: params `key=value`, flags bare. `open` (+`newtab`) to open; no `silent`. `overwrite` only when intended.
- `content=` converts every `\n`/`\t` (breaks `\theta`, `C:\notes`); for backslashes or >4 KB write the file directly.
- Names with dots: include extension (`name="Meeting 2026.11.06.md"`).
- Targeting: `file=<name>` (wikilink-style; non-md needs extension), `path=<from vault root>`; default = active file. `vault="Name"` must be FIRST param.
- Output options `--json --md --tsv --csv --copy` go AFTER the command.
```bash
obsidian read file="My Note"
obsidian create name="New Note" template="Template"
obsidian append file="My Note" content="New line"
obsidian rename path="folder/note.md" name="New name"
obsidian move path="folder/note.md" to="archive/"
obsidian delete path="folder/note.md"        # to trash; permanent only if asked
obsidian search query="term" limit=10
obsidian daily:read ; obsidian daily:append content="- [ ] Task"
obsidian property:set name="status" value="done" file="My Note"
obsidian tasks daily todo ; obsidian tasks todo total --json
obsidian tags sort=count counts ; obsidian backlinks file="My Note"
obsidian vault="Work" search query="TODO" --copy
```
Use `rename`/`move` (not `mv`/eval) so links update. Ask which vault if several and unclear.

### Plugin/theme dev loop
`obsidian dev:debug on` once, then: `plugin:reload id=my-plugin` → `dev:errors` → `dev:screenshot` / `dev:dom selector=".workspace-leaf" text` → `dev:console level=error`. Also `eval code="app.vault.getFiles().length"`, `dev:css selector=... prop=background-color`, `dev:mobile on`.

## 2. Obsidian Headless (`ob`) — Sync & Publish without the app (open beta)
- Needs Node.js 22+: `npm install -g obsidian-headless`; check `ob --help`. Sync/Publish subscriptions required. Most commands accept `--json`.
- Login: user runs `ob login` themselves (email/password/2FA). Never ask for or pass `--password`.
- Always pass `--path`; confirm vault/site from list/status output before remote changes.
- Don't run desktop Sync and Headless Sync on the same vault/device. Back up before first sync.
```bash
ob sync-list-remote ; ob sync-list-local
ob sync-setup --vault "Research" --path ~/vaults/research   # e2ee password: user enters
ob sync --path ~/vaults/research [--continuous]   # continuous → background/service
ob sync-status --path ... ; ob sync-unlink --path ...
ob sync-create-remote --name "Research" --encryption e2ee|standard
ob sync-config --path ... --mode bidirectional|pull-only|mirror-remote --conflict-strategy merge|conflict \
  --excluded-folders "Archive,Templates" --file-types image,audio,video,pdf,unsupported --configs app,appearance,core-plugin
```
(confirm before `pull-only`/`mirror-remote`; `""` clears a list).
Publish:
```bash
ob publish-list-sites ; ob publish-setup --site my-notes --path ...
ob publish --path ... --dry-run   # show changes first
ob publish --path ... --yes       # after approval; only notes with publish: true (--all only if asked)
ob publish-create-site --slug my-notes ; ob publish-config --includes/--excludes ; ob publish-site-options
```

## 3. Defuddle — clean Markdown from a web page
`npm install -g defuddle`; check `defuddle --help`.
```bash
defuddle parse <url> --md [-o content.md]
defuddle parse <url> -p title|description|domain
defuddle parse <url> --md --json      # html + markdown + metadata
```
Note: this workspace's shell usually can't reach arbitrary sites; run on the user's machine or use WebFetch instead. Never claim success on error.

## 4. Knap — render Markdown from templates + data
Node 20+: `npm install -g knap` or `npx knap`. Docs offline: `knap help syntax|filters|tags`, `knap help filter date`.
```bash
knap render template.md --data article.json -o note.md
knap render -t '# {{ title | trim }}' --data-json '{"title":"Hello"}'
knap render template.md --data article.json --set 'title=Custom'
knap validate template.md
knap batch template.md --data rows.csv --output-dir notes --filename '{{ title | safe_name }}.md' [--dry-run] [--overwrite]
defuddle parse <url> --md --json | knap render template.md --data - -o note.md
```
Template: `{{ var | filter }}`, `{% if %}...{% endif %}`, `{% for %}`; frontmatter via `{{ title | yaml_property:"title" }}`. Data must be a JSON object; CSV headers → variables (strings). Errors exit 1 to stderr.

## Safety
Confirm before deleting, overwriting, mirror/pull-only sync, or publishing; prefer dry runs.