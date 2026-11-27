---
name: "21st-ai"
description: "Generate, iterate on and pull code of UI drafts with 21st AI from the terminal via the 21st CLI."
---

# 21st AI — sketch, iterate & grab code from the terminal

Source: github.com/21st-dev/skill (skills/21st-ai). Draft it here, then finish it: sketch variants from a prompt, preview them, refine one with plain-English edits, and pull its code into the repo. Sketch mode produces self-contained HTML + Tailwind drafts. The recommended handoff is the copy-prompt: a spec telling you to rebuild the design in the target project's real stack, not paste raw HTML.

## Auth

`21st login` (saved token) or a `21st_sk_` key via `--api-key` / `TWENTYFIRST_TOKEN`. `21st usage` (MCP: `get_usage`) shows the tier, `aiGenerationEnabled`, and free daily retrieval quota (not the AI credit balance).

Before generating or iterating, check MCP `get_usage.aiGenerationEnabled` or the `21st AI generation` line from `21st usage` (CLI 1.17.1 supports `21st usage --json`). Proceed only when AI is explicitly enabled; missing or unknown status does not grant access. A base Builder subscription does not enable AI. When it is false, use `search` → `get_component` and adapt the code with the user's own agent. Do not attempt `generate` or `iterate_generation`, including through the CLI as a fallback.

## The loop

```bash
21st generate "a pricing section with 3 tiers and a monthly/annual toggle"   # prints projectId, opens preview
21st generation <projectId>                                                    # list takes (1-based)
21st iterate <projectId> "make it enterprise-flavored, add an annual toggle" --take 3   # PAID
21st take <projectId> --take 3            # paste-ready copy-prompt (recommended)
21st take <projectId> --take 3 --code     # raw self-contained HTML
```

## When to use which

- generate: start fresh from a prompt.
- generation: list takes so you know which `--take N` to act on.
- iterate: refine an existing take (a new version is appended).
- take: pull a take's code (free, unlimited).

## Metering

- generate requires AI enabled and available credits (Builder and Team start with AI off).
- iterate is billed by token cost per edit; batch changes into one clear instruction.
- generation (listing) and take (grabbing code) are free.

## MCP parity

MCP tools: `generate` (mode "sketch"), `get_generation`, `iterate_generation`, `get_take`. `iterate_generation` also returns the edited `html` + `copyPrompt`. Wire up with `21st init --client <name> --write`. `generate` and `iterate_generation` are listed only when AI is enabled; after enabling, refresh the client's tool list. If a cached call returns `ai_subscription_required`, stop generation attempts and use component search/retrieval.

## Tips

- A sketch is a draft, not production code — rebuild it in the project's real components.
- `--take` must be a whole number >= 1.
- Only sketch generations you created can be listed, edited, or fetched.