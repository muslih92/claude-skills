---
name: "21st-cli-use"
description: "Search, install and pull code from the 21st.dev catalog with the 21st CLI: components, themes, templates, logos."
---

# 21st CLI — find, install & generate from the terminal

Source: github.com/21st-dev/skill (skills/21st-cli-use). The `21st` CLI (`npx @21st-dev/cli`, bin `21st`) is the command-line surface for the 21st.dev catalog. Search first, install what fits, and only hand-write UI when nothing matches. To publish your own components/themes/templates use the `21st-registry` skill; to publish a project's design as a theme use `21st-design-sync`.

## Auth (do this once)

1. **Login session** — `npx @21st-dev/cli login` opens the browser and saves a token to `~/.config/21st/auth.json`.
2. **API key** — `21st_sk_…` from https://21st.dev/mcp (or https://21st.dev/settings/api-keys). Pass via `--api-key <key>` or the `TWENTYFIRST_TOKEN` / `API_KEY_21ST` env var. Best for CI.

`21st whoami` shows the signed-in account; `21st usage` shows retrieval tier/quota and the `21st AI generation` status (not an AI credit balance). For structured status use MCP `get_usage.aiGenerationEnabled` or CLI 1.17.1+ `21st usage --json`. Missing or unknown status does not grant AI access. `21st logout` clears the saved login.

## Metering

Metadata (search, previews, a theme's CSS) is free. Retrieving component code (`21st get`, install) has a free daily quota; Builder includes unlimited retrieval. Hosted 21st AI requires separate AI access and consumes AI credits; base Builder has AI off. Check `21st usage` before choosing generation: when AI is not explicitly enabled, search and retrieve code, then adapt it with your own coding agent. Do not retry a generation denied with `ai_subscription_required` until AI access is enabled.

## Find

```bash
21st search "pricing table" --limit 10
21st search button --type c        # c | theme | template
21st search dark --type theme
# Filters: --tag <slug> --color <bucket> --sort <s> --free|--paid --author <username> --mine --liked  --json
```

Always search before hand-writing a component.

## Logos

```bash
21st logo discord
21st logo "next js" --limit 5 --json
```

Free, no login; uses the open svgl.app library.

## Pull code

```bash
21st get 143 [--json]          # component code + demo by id from search
21st theme <id> [--json]       # a theme's CSS
```

## Install

```bash
21st add <user>/<slug>         # e.g. 21st add shadcn/button
21st add @<team>/<slug>        # from a team library
# --print dumps the shadcn command instead of running it
```

`21st add` writes to `components/ui/<slug>.tsx` and installs npm deps. Public/unlisted items also work with `npx shadcn@latest add "https://21st.dev/r/<user>/<slug>"`.

## Generate

When nothing fits and `21st usage` explicitly reports AI generation enabled, use `21st generate "<prompt>"` and continue with the `21st-ai` skill. With AI off, adapt catalog code locally instead.

## Bookmarks, teams & MCP config

```bash
21st bookmarks [--type component|theme|template]
21st bookmark <id> --type <kind> [--remove]
21st lists ; 21st list <listId>
21st teams ; 21st team <teamId> ; 21st team-components <teamId> [--library <id>]
21st init --client cursor|claude|codex|vscode|devin [--write]
21st install-skill
```