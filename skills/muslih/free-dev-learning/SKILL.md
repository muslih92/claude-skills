---
name: free-dev-learning
description: Use when the user or his team wants free, legal programming books, courses or hands-on build-it-yourself tutorials (incl. Arabic resources) from free-programming-books and build-your-own-x, or a learning plan.
---

# Free & legal developer learning

Sources:
- github.com/EbookFoundation/free-programming-books (CC-BY-4.0) — free books, courses, podcasts/screencasts, cheatsheets, interactive tutorials, playgrounds, problem sets, in 40+ languages.
- github.com/codecrafters-io/build-your-own-x — tutorials to recreate technologies from scratch ("What I cannot create, I do not understand").

## How to fetch (live, don't recall from memory)
Use WebFetch on raw files (branch `main`) and filter by topic:
- Arabic books: `https://raw.githubusercontent.com/EbookFoundation/free-programming-books/main/books/free-programming-books-ar.md` (Arduino, AI, DB, Git, HTML/CSS, intro to programming, JavaScript/Vue, Linux, OS, Python, Raspberry Pi, Security, SQL/PostgreSQL…)
- English books by language: `books/free-programming-books-langs.md`; by subject: `books/free-programming-books-subjects.md`
- Courses: `courses/free-courses-ar.md`, `courses/free-courses-en.md`
- Other: `more/free-programming-cheatsheets.md`, `more/free-programming-interactive-tutorials-en.md`, `more/free-programming-playgrounds.md`, `more/problem-sets-competitive-programming.md`, `casts/` (podcasts & screencasts)
- Build your own X: `https://raw.githubusercontent.com/codecrafters-io/build-your-own-x/master/README.md`
Only give links that appear in the fetched lists; mark format (PDF/HTML/video) and language. If a fetch fails, say so and link the repo.

## Build-your-own-X categories
3D Renderer, AI Model, Augmented Reality, BitTorrent Client, Blockchain/Cryptocurrency, Bot, Command-Line Tool, Database, Distributed Systems, Docker, Emulator/VM, Front-end Framework, Game, Git, Memory Allocator, Network Stack, Neural Network, Operating System, Physics Engine, Processor, Programming Language, Regex Engine, Search Engine, Shell, Template Engine, Text Editor, Visual Recognition, Voxel Engine, Web Browser, Web Server, Uncategorized. Each entry: language + tutorial title + link (article or video).

## Output patterns
- **Quick list**: 3–7 best resources for the asked topic, Arabic first when user writes Arabic and Arabic exists, then English.
- **Learning plan** (for the team at Al-Riyada or new devs): weeks × topic × resource × deliverable (a small project), ending with one build-your-own-X project (e.g. Web Server in PHP/Python, Shell, Git, Bot). Map to the stack the team uses (Laravel/PHP, React/Tailwind, Flutter, Python).
- **Deliverable**: if the plan is to keep/share, make it a doc or sheet per output rules; otherwise answer in chat.

## Legal
Everything listed is free and legal to read; respect each resource's own license when copying content. Don't link pirated books.
