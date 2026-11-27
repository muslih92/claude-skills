---
name: "webapp-testing"
description: "Use to test, debug, or screenshot local web apps with Python Playwright: verify UI behavior, capture console logs, check forms and flows (e.g. StationOps, Lovable apps)."
---

# Web Application Testing (from anthropics/skills)

Test local web apps by writing native Python Playwright scripts.

## Setup (once per environment)
```bash
pip install playwright --break-system-packages && python -m playwright install chromium
```
If `scripts/with_server.py` doesn't exist in the working dir, create it from the "Helper script" section below.

## Decision tree
```
Static HTML? → read the file for selectors → write Playwright script (file:// URL)
              (fails/incomplete → treat as dynamic)
Dynamic app → server running?
   No  → python scripts/with_server.py --server "<cmd>" --port <p> -- python test.py
   Yes → Reconnaissance-then-action:
         1. goto + wait_for_load_state('networkidle')
         2. screenshot / inspect DOM
         3. pick selectors from rendered state
         4. act with those selectors
```

## Running with servers
```bash
# single
python scripts/with_server.py --server "npm run dev" --port 5173 -- python test.py
# Laravel
python scripts/with_server.py --server "php artisan serve --port=8000" --port 8000 -- python test.py
# multiple (backend + frontend)
python scripts/with_server.py \
  --server "php artisan serve --port=8000" --port 8000 \
  --server "npm run dev" --port 5173 -- python test.py
```

## Script template
```python
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)   # always headless
    page = browser.new_page(viewport={'width': 1440, 'height': 900}, locale='ar-SA')
    logs = []
    page.on('console', lambda m: logs.append(f'[{m.type}] {m.text}'))
    page.goto('http://localhost:5173')
    page.wait_for_load_state('networkidle')      # CRITICAL before inspecting
    page.screenshot(path='/tmp/inspect.png', full_page=True)
    for i, b in enumerate(page.locator('button').all()):
        print(i, b.inner_text() if b.is_visible() else '[hidden]')
    for el in page.locator('input, textarea, select').all():
        print(el.get_attribute('name') or el.get_attribute('id'), el.get_attribute('type'))
    # actions: page.fill('#email','x@y.com'); page.click('button[type=submit]')
    browser.close()
print('\n'.join(logs))
```
Then Read the screenshot to verify visually.

## Best practices
- Never inspect DOM before `networkidle` on dynamic apps.
- Selectors: `text=`, `role=`, ids, stable CSS; prefer `page.get_by_role(...)`.
- Waits: `wait_for_selector()` over fixed timeouts.
- Arabic/RTL apps: check `dir=rtl` on html, mirrored layout in screenshots, test mobile viewport (390x844) too.
- Always close the browser; keep helper scripts as black boxes (run `--help` first).

## Helper script: scripts/with_server.py
```python
#!/usr/bin/env python3
"""Start server(s), wait until ports are ready, run a command, then clean up."""
import subprocess, socket, time, sys, argparse

def is_server_ready(port, timeout=30):
    start = time.time()
    while time.time() - start < timeout:
        try:
            with socket.create_connection(('localhost', port), timeout=1):
                return True
        except (socket.error, ConnectionRefusedError):
            time.sleep(0.5)
    return False

def main():
    ap = argparse.ArgumentParser(description='Run command with one or more servers')
    ap.add_argument('--server', action='append', dest='servers', required=True)
    ap.add_argument('--port', action='append', dest='ports', type=int, required=True)
    ap.add_argument('--timeout', type=int, default=30)
    ap.add_argument('command', nargs=argparse.REMAINDER)
    a = ap.parse_args()
    if a.command and a.command[0] == '--':
        a.command = a.command[1:]
    if not a.command:
        sys.exit('Error: No command specified')
    if len(a.servers) != len(a.ports):
        sys.exit('Error: --server and --port counts must match')
    procs = []
    try:
        for cmd, port in zip(a.servers, a.ports):
            print(f'Starting: {cmd}')
            procs.append(subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE))
            if not is_server_ready(port, a.timeout):
                raise RuntimeError(f'Server failed on port {port} within {a.timeout}s')
            print(f'Ready on {port}')
        sys.exit(subprocess.run(a.command).returncode)
    finally:
        for p in procs:
            try:
                p.terminate(); p.wait(timeout=5)
            except subprocess.TimeoutExpired:
                p.kill(); p.wait()
        print('All servers stopped')

if __name__ == '__main__':
    main()
```