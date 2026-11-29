---
name: ollama-local-llm
description: Use when running or integrating local/open LLMs with Ollama: install, pull/run models, REST API, OpenAI/Anthropic-compatible endpoints, Modelfiles, embeddings, or pointing Claude Code at Ollama.
---

# Ollama — local LLMs

Source: github.com/ollama/ollama (MIT), docs in repo `docs/` and docs.ollama.com. Model library: ollama.com/library.
Runs on the user's machine/server (device bash, Desktop Commander, or SSH) — not in this cloud workspace.

## Install
```bash
curl -fsSL https://ollama.com/install.sh | sh        # Linux
brew install ollama   # or download app: macOS / Windows (ollama.com/download)
docker run -d --gpus=all -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
```
Server listens on `http://localhost:11434`. Expose on LAN: `OLLAMA_HOST=0.0.0.0:11434` (then firewall it; never expose to the internet without auth/reverse proxy).

## CLI
```bash
ollama pull gemma4 ; ollama run gemma4 "اشرح لي المضخات الطردية"
ollama run gemma4 "What's in this image? ./photo.png"   # vision models
ollama run embeddinggemma "Hello world"
ollama ls ; ollama ps ; ollama stop gemma4 ; ollama rm gemma4
ollama create mymodel -f Modelfile ; ollama serve
ollama signin            # use cloud models (":cloud" tags) via the local server
ollama launch claude --model qwen3.5     # start Claude Code wired to an Ollama model
```
Always check the current model names on ollama.com/library before recommending one; pick size by RAM/VRAM (~1 GB per 1B params at Q4, plus context).

## REST API (native)
```bash
curl http://localhost:11434/api/chat -d '{"model":"gemma4","messages":[{"role":"user","content":"Hi"}],"stream":false}'
curl http://localhost:11434/api/generate -d '{"model":"gemma4","prompt":"Why is the sky blue?","stream":false}'
curl http://localhost:11434/api/embed -d '{"model":"embeddinggemma","input":["text one","text two"]}'
```
Other: `/api/tags` (list), `/api/show`, `/api/pull`, `/api/delete`, `/api/ps`, `/api/create`. Options: `"options":{"temperature":0.2,"num_ctx":8192}`, `"keep_alive":"10m"`, `"format":{JSON schema}` for structured output, `"tools":[...]` for tool calling, `"think":true` on reasoning models.

## Compatible endpoints
- OpenAI: base_url `http://localhost:11434/v1`, api_key `ollama` (chat/completions, embeddings, models).
- Anthropic Messages API (subset: messages, streaming, tools):
```bash
export ANTHROPIC_BASE_URL=http://localhost:11434
export ANTHROPIC_AUTH_TOKEN=ollama   # required but ignored
```
Cloud direct: `https://ollama.com/v1/messages` with `Authorization: Bearer $OLLAMA_API_KEY` (user sets key; never ask for it in chat).

## Python / JS
```python
# pip install ollama
import ollama
r = ollama.chat(model='gemma4', messages=[{'role':'user','content':'مرحبا'}])
print(r.message.content)
```
```js
// npm i ollama
import ollama from 'ollama'
const r = await ollama.chat({ model: 'gemma4', messages: [{ role: 'user', content: 'Hi' }] })
```
Laravel/PHP: call `/api/chat` with Http::post, or the OpenAI-compatible endpoint with any OpenAI client.

## Modelfile
```
FROM gemma4
PARAMETER temperature 0.3
PARAMETER num_ctx 8192
SYSTEM """أنت مساعد تشغيل محطات ضخ. أجب بالعربية باختصار."""
```
Import GGUF: `FROM ./model.gguf`.

## When to use
Private/offline data (internal ops docs, customer data), cheap bulk tasks, embeddings for RAG, prototypes. For high-stakes reasoning prefer a frontier model. Note Arabic quality varies by model — test with real samples.

## Troubleshooting
Slow → model too big / CPU only (`ollama ps` shows processor). OOM → smaller quant or lower `num_ctx`. Connection refused → `ollama serve` not running or wrong OLLAMA_HOST.
