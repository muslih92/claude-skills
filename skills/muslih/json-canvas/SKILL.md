---
name: "json-canvas"
description: "Use when creating or editing JSON Canvas (.canvas) files for Obsidian: mind maps, flowcharts, project boards with nodes, edges, groups and colors (JSON Canvas spec 1.0)."
---

# JSON Canvas (spec 1.0)

Sources: github.com/obsidianmd/jsoncanvas (spec, jsoncanvas.org), github.com/obsidianmd/obsidian-skills (json-canvas).

## Structure
```json
{ "nodes": [], "edges": [] }
```
Both arrays optional. Node array order = z-index (first = bottom).

## Workflows
- **New canvas**: base structure → unique 16-char lowercase hex IDs → nodes with `id,type,x,y,width,height` → edges with `fromNode/toNode` → validate.
- **Add node**: parse file → new non-colliding ID → position avoiding overlap (50–100px gap) → append → optional edges → validate.
- **Edit**: parse JSON, find by `id`, modify, write back, re-validate.
- Always generate with a JSON serializer (Python `json.dumps(..., ensure_ascii=False, indent=2)`), never string concatenation. Write `.canvas` files directly (not via `obsidian create content=`).

## Nodes
Generic: `id` (req), `type` (req: text|file|link|group), `x`,`y`,`width`,`height` (req, integers px), `color` (opt).
- **text**: `text` (Markdown). Use real `\n` in JSON strings (not literal `\\n`); escape inner quotes `\"`.
- **file**: `file` (path in vault), `subpath` (opt, starts with `#`, heading or block).
- **link**: `url`.
- **group**: `label`, `background` (image path), `backgroundStyle` (cover|ratio|repeat). Children must sit inside group bounds (20–50px padding).

## Edges
`id` (req), `fromNode` (req), `fromSide` (top|right|bottom|left), `fromEnd` (none default|arrow), `toNode` (req), `toSide`, `toEnd` (arrow default|none), `color`, `label`.

## Colors
Preset `"1"` red, `"2"` orange, `"3"` yellow, `"4"` green, `"5"` cyan, `"6"` purple, or hex `"#FF0000"`.

## Layout
- Infinite canvas, negative coords OK; x right, y down; position = top-left.
- Grid multiples of 10/20; spacing 50–100px.
- Sizes: small text 200–300×80–150; medium 300–450×150–300; large 400–600×300–500; file 300–500×200–400; link 250–400×100–200.
- Arabic text: widen ~1.2–1.5× and keep lines short; Obsidian renders node Markdown with the vault's RTL setting.
- Flowcharts: top→bottom with `fromSide: bottom`, `toSide: top`; mind maps: center node, branches left/right.

## Example (flow)
```json
{
  "nodes": [
    {"id":"a1b2c3d4e5f60718","type":"group","x":-40,"y":-60,"width":440,"height":520,"label":"Pump start sequence","color":"5"},
    {"id":"0f1e2d3c4b5a6978","type":"text","x":0,"y":0,"width":360,"height":100,"text":"## Start request\nFrom control room"},
    {"id":"9a8b7c6d5e4f3021","type":"text","x":0,"y":180,"width":360,"height":100,"text":"Check permissives","color":"3"},
    {"id":"1122334455667788","type":"file","x":0,"y":340,"width":360,"height":80,"file":"Procedures/Start-up.md","subpath":"#Steps"}
  ],
  "edges": [
    {"id":"e1e2e3e4e5e6e7e8","fromNode":"0f1e2d3c4b5a6978","fromSide":"bottom","toNode":"9a8b7c6d5e4f3021","toSide":"top"},
    {"id":"f1f2f3f4f5f6f7f8","fromNode":"9a8b7c6d5e4f3021","fromSide":"bottom","toNode":"1122334455667788","toSide":"top","label":"OK"}
  ]
}
```

## Validation checklist (run in code after every write)
1. All ids unique across nodes AND edges.
2. Every `fromNode`/`toNode` exists.
3. Required field per type (text/file/url).
4. `type` ∈ text|file|link|group; sides ∈ top|right|bottom|left; ends ∈ none|arrow.
5. Colors "1"–"6" or valid hex.
6. Quotes escaped; JSON parses.

```python
import json,sys
c=json.load(open(sys.argv[1],encoding='utf-8'))
n={x['id'] for x in c.get('nodes',[])}; ids=[x['id'] for x in c.get('nodes',[])+c.get('edges',[])]
assert len(ids)==len(set(ids)),'duplicate ids'
for e in c.get('edges',[]): assert e['fromNode'] in n and e['toNode'] in n, e['id']
print('valid')
```