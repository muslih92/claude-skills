---
name: "obsidian-notes-bases"
description: "Use when writing or editing Obsidian notes (.md) or Bases (.base): wikilinks, embeds, callouts, properties, tags, Bases filters/formulas/views, and Minimal theme cssclasses."
---

# Obsidian Notes, Bases & Minimal theme

Sources: github.com/obsidianmd/obsidian-skills (obsidian-markdown, obsidian-bases), github.com/obsidianmd/obsidian-help (official docs, help.obsidian.md), github.com/kepano/obsidian-minimal (v9.x).

## Part 1 — Obsidian Flavored Markdown
Workflow: frontmatter → content → wikilinks to related notes → embeds → callouts → verify in reading view.
Use `[[wikilinks]]` inside the vault (renames tracked), `[text](url)` only for external URLs.

### Links
```
[[Note]]  [[Note|Display]]  [[Note#Heading]]  [[Note#^block-id]]  [[#Heading here]]
```
- In tables escape alias pipe: `[[Note\|Alias]]`; leave a blank line before a table that follows a paragraph.
- Links resolve by file name, not `aliases`: write `[[Note|Alias]]`.
- Block ID: append ` ^my-id` to a paragraph; for lists/quotes put `^id` on its own line after the block.

### Embeds
```
![[Note]] ![[Note#Heading]] ![[Note#^id]] ![[img.png|300]] ![[img.png|640x480]]
![[doc.pdf#page=3]] ![[doc.pdf#height=400]] ![[audio.mp3]] ![[Base.base#View]]
![Alt|300](https://example.com/img.png)
```
Search embed: fenced block ```` ```query ```` with e.g. `tag:#project status:done`.

### Callouts
```
> [!warning] Custom title
> Body
> [!faq]- Collapsed   (+ = expanded)
> > [!note] nested
```
Types (aliases): note; abstract (summary, tldr); info; todo; tip (hint, important); success (check, done); question (help, faq); warning (caution, attention); failure (fail, missing); danger (error); bug; example; quote (cite).
Custom: `.callout[data-callout="x"]{--callout-color:255,0,0;--callout-icon:lucide-alert-circle;}`

### Properties (frontmatter)
```yaml
---
title: My Note
date: 2026-01-15
due: 2026-02-01T14:30:00
rating: 4.5
completed: false
tags: [project, nested/tag]
aliases: [Alt name]
cssclasses: [wide]
related: "[[Other Note]]"   # ALWAYS quote wikilinks in YAML
---
```
Types: Text, Number, Checkbox, Date, Date & Time, List, Tags.

### Tags & other syntax
- `#tag`, `#nested/tag`; letters (any language incl. Arabic), digits, `_ - /`; needs one non-digit; space ends tag.
- Comments `%%hidden%%`; highlight `==text==` (colored: `==🔴text==` with 🔴🟠🟡🟢🔵🟣, Obsidian 1.14.1+).
- Math `$..$` / `$$..$$`; Mermaid code blocks (`class Node internal-link;` to link notes); footnotes `[^1]` and `^[inline]`; tasks `- [ ]`.
- Arabic notes: Obsidian supports RTL (Settings → Editor → Right-to-left), or per note `cssclasses` with a snippet `.rtl { direction: rtl; }`.

## Part 2 — Bases (.base files, valid YAML)
Workflow: create file → `filters` scope → optional `formulas` → `views` with `order` → validate YAML and that every `formula.X` exists → open in Obsidian (Bases core plugin on).

```yaml
filters:                # string OR object with ONE key: and / or / not (nestable)
  and:
    - file.hasTag("task")
    - 'file.ext == "md"'
    - not: ['file.inFolder("Archive")']
formulas:
  days_until_due: 'if(due, (date(due) - today()).days, "")'
  overdue: 'if(due, date(due) < today() && status != "done", false)'
  priority_label: 'if(priority == 1, "🔴 High", if(priority == 2, "🟡 Medium", "🟢 Low"))'
properties:             # note props MUST be prefixed note. here
  note.status: {displayName: Status}
  formula.days_until_due: {displayName: "Days Until Due"}
summaries:
  avg3: 'values.mean().round(3)'
views:
  - type: table          # table | cards | list | kanban (1.14+) | map (Maps plugin)
    name: "Active"
    limit: 50
    filters: 'status != "done"'
    groupBy: {property: status, direction: ASC}
    sort:                 # uppercase ASC/DESC only, list of objects
      - {property: due, direction: ASC}
    order: [file.name, status, formula.priority_label, due, formula.days_until_due]
    summaries: {formula.days_until_due: Average}
  - type: kanban
    name: "Board"
    groupBy: {property: note.status, direction: ASC}   # required for kanban
    groupOrder: [Planned, In progress, Done, null]
    order: [file.name, due]
```
Kanban: dragging a card updates the property (or moves file when grouped by `file.folder`); formula/file-property groups are read-only.

### Properties
Note (`author` or `note.author`), file, formula (`formula.x`). `this` = base file; when embedded = embedding note; in sidebar = active file.
File props: name, basename, path, folder, ext, size, ctime, mtime, tags, links, backlinks (slow, prefer reversing with links), embeds, properties, file.

### Operators & functions
`== != > < >= <= && || !`
- Global: date(), duration(), now(), today(), if(c,a,b?), min(), max(), number(), link(path,display?), list(), file(path), image(), icon(lucide), html(), escapeHTML().
- Any: isTruthy(), isType(), toString().
- Date fields year/month/day/hour/minute/second/millisecond; date(), format("YYYY-MM-DD") (Moment), time(), relative().
- **Duration** (date − date): use `.days/.hours/.minutes/.seconds/.milliseconds` BEFORE round/floor. `(now() - file.ctime).days.round(0)` ✔; dividing a duration ✘.
- Date math: `today() + "7d"`, `date + "1M"`, units y/M/w/d/h/m/s.
- String: length, contains/containsAll/containsAny, startsWith, endsWith, isEmpty, lower, title, trim, replace, repeat, reverse, slice, split.
- Number: abs, ceil, floor, round(d), toFixed(p), isEmpty.
- List: length, contains*, filter(value,index), map, reduce(acc), flat, join, reverse, slice, sort, unique, isEmpty.
- File: asLink, hasLink, hasTag(...), hasProperty, inFolder. Link: asFile, linksTo. Object: isEmpty, keys, values. RegExp: `/^\d{4}-\d{2}-\d{2}$/.matches(file.basename)`.
- Summaries: Average, Min, Max, Sum, Range, Median, Stddev, Earliest, Latest, Checked, Unchecked, Empty, Filled, Unique.

### Embedding
`![[Tasks.base]]`, `![[Tasks.base#Board]]`, or inline fenced ```` ```base ```` block (there `this` = containing note, e.g. `this.file.links`).

### Pitfalls
- Formulas with double quotes → wrap in single quotes. Quote strings containing `: { } [ ] , & * # ? | - < > = % @ ! \``.
- Guard optional props with `if()`.
- `displayName: ""` doesn't hide header.
- Undefined `formula.X` fails silently.

## Part 3 — Minimal theme (kepano) helper classes
Needs Minimal theme; customize with plugins Minimal Theme Settings + Style Settings (color schemes: Atom, Ayu, Catppuccin, Dracula, Everforest, Gruvbox, Nord, Rosé Pine, Solarized, Things, etc.). Apply via `cssclasses`:
- Width: `wide`, `max`; per block `table-wide|max|100`, `img-wide|max|100`, `iframe-wide|max|100`, `map-*`.
- Tables: `table-nowrap`, `table-wrap`, `table-center`, `table-numbers`, `table-tabular`, `table-small`, `table-tiny`, `table-lines`, `row-lines`, `col-lines`, `row-alt`, `col-alt`, `row-hover`.
- Images: `img-grid` (consecutive images → columns), `img-blend`.
- Cards (Dataview/Bases tables as cards): `cards`, `cards-cover`, `cards-16-9`, `cards-1-1`, `cards-2-1`, `cards-2-3`, `cards-align-bottom`, `cards-cols-1`…`8`; `list-cards` for lists.
- Embeds: `embed-strict`, `embed-underline`.
Custom colors via CSS snippet in `.obsidian/snippets/` overriding Minimal's CSS variables (see Style Settings docs).

## Example note
```markdown
---
title: PS1 Weekly Review
date: 2026-11-25
tags: [jrwts, ps1/review]
status: in-progress
cssclasses: [wide, row-alt]
---
# PS1 Weekly Review
> [!warning] Open item
> Follow up on [[Pump Maintenance Log#^p3-vibration]].

![[Tasks.base#Board]]
```