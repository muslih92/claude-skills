#!/usr/bin/env python3
"""Collect every SKILL.md folder from the Anthropic submodules (and optional
extra folders) into skills/, then regenerate SKILLS.md.

Usage:
    git submodule update --remote --merge
    python3 scripts/sync-skills.py [EXTRA_SKILLS_DIR ...]
Extra dirs (e.g. your own skills) are copied to skills/muslih/.
"""
import re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "anthropics"
OUT = ROOT / "skills"
SKIP_PARTS = {"node_modules", ".git", "template"}


def frontmatter(p: Path):
    text = p.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    name, desc = p.parent.name, ""
    if m:
        fm = m.group(1)
        n = re.search(r"^name:\s*(.+)$", fm, re.M)
        d = re.search(r"^description:\s*(.+(?:\n[ \t]+.+)*)", fm, re.M)
        if n:
            name = n.group(1).strip().strip("'\"")
        if d:
            desc = " ".join(d.group(1).split()).strip("'\"|> ")
    return name, desc


def slug_for(skill_dir: Path, repo: str) -> str:
    rel = skill_dir.relative_to(SRC / repo).parts
    # plugins/<plugin>/skills/<skill>  ->  <plugin>--<skill>
    if "skills" in rel:
        i = len(rel) - 1 - rel[::-1].index("skills")
        before = [x for x in rel[:i] if x not in {"plugins", "external_plugins", ".claude"}]
        prefix = before[-1] if before else ""
        name = "-".join(rel[i + 1:])  # keeps nested skills (e.g. video-sdk-web) unique
        return f"{prefix}--{name}" if prefix and prefix != repo and prefix != name else name
    return "--".join(rel)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    rows = []
    for repo_dir in sorted(SRC.iterdir()):
        if not repo_dir.is_dir():
            continue
        repo = repo_dir.name
        for sk in sorted(repo_dir.rglob("SKILL.md")):
            if SKIP_PARTS & set(sk.parts):
                continue
            dest = OUT / "anthropic" / repo / slug_for(sk.parent, repo)
            shutil.copytree(sk.parent, dest, symlinks=False, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns("node_modules", ".git"))
            n, d = frontmatter(sk)
            rows.append(("anthropic/" + repo, n, d, dest.relative_to(ROOT)))
    for extra in sys.argv[1:]:
        for sk in sorted(Path(extra).glob("*/SKILL.md")):
            dest = OUT / "muslih" / sk.parent.name
            shutil.copytree(sk.parent, dest, dirs_exist_ok=True)
            n, d = frontmatter(sk)
            rows.append(("muslih", n, d, dest.relative_to(ROOT)))

    groups = {}
    for g, n, d, p in rows:
        groups.setdefault(g, []).append((n, d, p))
    lines = ["# فهرس المهارات", "",
             f"إجمالي المهارات: **{len(rows)}** — يُولَّد تلقائياً بواسطة `scripts/sync-skills.py`.", ""]
    for g in sorted(groups, key=lambda x: (x != "muslih", x)):
        lines += [f"## {g} ({len(groups[g])})", "", "| المهارة | الوصف |", "|---|---|"]
        for n, d, p in sorted(groups[g], key=lambda x: str(x[2])):
            d = d.replace("|", "\\|")
            d = d if len(d) <= 220 else d[:217] + "…"
            lines.append(f"| [{n}]({p}/SKILL.md) | {d} |")
        lines.append("")
    (ROOT / "SKILLS.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(rows)} skills collected")


if __name__ == "__main__":
    main()
