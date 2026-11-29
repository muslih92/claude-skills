#!/usr/bin/env python3
"""Collect SKILL.md folders from the submodules into skills/ and rebuild the indexes.

Usage:
    git submodule update --init --remote --merge          # or init only the repos you need
    python3 scripts/sync-skills.py [EXTRA_SKILLS_DIR ...]

What it does
- anthropics/<repo>          -> copied to skills/anthropic/<repo>/<skill>
- COPY_REPOS (community)     -> copied to skills/external/<repo>/<skill>
- INDEX_ONLY_REPOS           -> too large to copy; listed with GitHub links in SKILLS-EXTERNAL.md
- EXTRA_SKILLS_DIR args      -> copied into skills/muslih/<skill> (added/updated, never deleted)
- skills/community/          -> hand-curated, never touched by this script

Safety: a submodule that is not checked out (empty folder) is skipped and its
previous copy/index section is kept, so running the script on a partial clone
never deletes anything.
"""
import configparser, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "skills"
SKIP_PARTS = {"node_modules", ".git", "template", "templates"}

COPY_REPOS = ["community/superpowers", "community/SuperClaude_Framework", "community/ui-ux-pro-max-skill"]
INDEX_ONLY_REPOS = ["community/claude-code-templates", "community/ruflo"]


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


def short(d: str, n=220):
    d = d.replace("|", "\\|")
    return d if len(d) <= n else d[: n - 3] + "…"


def slug_for(skill_dir: Path, repo_dir: Path) -> str:
    rel = skill_dir.relative_to(repo_dir).parts
    # plugins/<plugin>/skills/<skill>  ->  <plugin>--<skill>
    if "skills" in rel:
        i = len(rel) - 1 - rel[::-1].index("skills")
        before = [x for x in rel[:i] if x not in {"plugins", "external_plugins", ".claude", ".agents", "src"}]
        prefix = before[-1] if before else ""
        name = "-".join(rel[i + 1:])
        return f"{prefix}--{name}" if prefix and prefix != repo_dir.name and prefix != name else name
    return "--".join(rel)


def checked_out(repo_dir: Path) -> bool:
    return repo_dir.is_dir() and any(repo_dir.iterdir())


def skill_files(repo_dir: Path):
    for sk in sorted(repo_dir.rglob("SKILL.md")):
        if not (SKIP_PARTS & set(sk.relative_to(repo_dir).parts)):
            yield sk


def copy_repo(repo_dir: Path, dest_root: Path):
    """Replace dest_root with the repo's current skills. Skips repos that aren't checked out."""
    if not checked_out(repo_dir):
        print(f"  skip (not checked out, kept old copy): {repo_dir.relative_to(ROOT)}")
        return
    if dest_root.exists():
        shutil.rmtree(dest_root)
    count, names = 0, set()
    for sk in skill_files(repo_dir):
        dest = dest_root / slug_for(sk.parent, repo_dir)
        name = frontmatter(sk)[0]
        if dest.exists() or name in names:  # same skill shipped in several places — keep the first
            continue
        names.add(name)
        shutil.copytree(sk.parent, dest, symlinks=False,
                        ignore=shutil.ignore_patterns("node_modules", ".git", "__pycache__", "*.pyc"))
        count += 1
    if count:
        for lic in ("LICENSE", "LICENSE.md", "LICENSE.txt"):
            if (repo_dir / lic).exists():
                shutil.copy2(repo_dir / lic, dest_root / lic)
                break
        sha = subprocess.check_output(["git", "-C", str(repo_dir), "rev-parse", "HEAD"], text=True).strip()
        url = submodule_urls().get(repo_dir.relative_to(ROOT).as_posix(), "")
        (dest_root / "SOURCE.md").write_text(f"Source: {url}\nCommit: {sha}\n", encoding="utf-8")
    print(f"  {repo_dir.relative_to(ROOT)}: {count} skills")


def submodule_urls():
    cp = configparser.ConfigParser()
    cp.read(ROOT / ".gitmodules", encoding="utf-8")
    return {cp[s]["path"]: cp[s]["url"].removesuffix(".git") for s in cp.sections()}


def external_index(urls):
    """Build SKILLS-EXTERNAL.md; keeps the previous section of any repo not checked out."""
    path = ROOT / "SKILLS-EXTERNAL.md"
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    sections, total = [], 0
    for rel in INDEX_ONLY_REPOS:
        repo_dir = ROOT / rel
        mark = f"<!-- repo:{rel} -->"
        if not checked_out(repo_dir):
            m = re.search(re.escape(mark) + r".*?(?=<!-- repo:|\Z)", old, re.S)
            if m:
                sections.append(m.group(0).rstrip() + "\n")
                total += len(re.findall(r"^\| \[", m.group(0), re.M))
            print(f"  skip (not checked out, kept old index): {rel}")
            continue
        sha = subprocess.check_output(["git", "-C", str(repo_dir), "rev-parse", "HEAD"], text=True).strip()
        base = f"{urls[rel]}/blob/{sha}"
        seen, rows = set(), []
        # shortest path first so duplicates keep the canonical copy
        for sk in sorted(skill_files(repo_dir), key=lambda p: (len(p.parts), str(p))):
            n, d = frontmatter(sk)
            if n in seen:
                continue
            seen.add(n)
            relp = sk.relative_to(repo_dir)
            parts = relp.parts
            cat = parts[parts.index("skills") + 1] if "skills" in parts[:-2] and len(parts) - parts.index("skills") > 3 else ""
            rows.append((cat, n, d, f"{base}/{relp.as_posix()}"))
        rows.sort()
        total += len(rows)
        lines = [mark, f"## {rel} ({len(rows)})", "", f"المصدر: {urls[rel]} — مثبّت على `{sha[:7]}`", "",
                 "| المهارة | التصنيف | الوصف |", "|---|---|---|"]
        lines += [f"| [{n}]({u}) | {c} | {short(d, 180)} |" for c, n, d, u in rows]
        sections.append("\n".join(lines) + "\n")
        print(f"  {rel}: {len(rows)} skills indexed")
    head = ["# فهرس المهارات الخارجية", "",
            f"إجمالي: **{total}** مهارة من مستودعات كبيرة جداً لا تُنسخ داخل `skills/` — الروابط تفتح الملف في مستودعه الأصلي.",
            "يُولَّد تلقائياً بواسطة `scripts/sync-skills.py`. لتثبيت مهارة: انسخ مجلدها من الـ submodule إلى `~/.claude/skills/`.", ""]
    path.write_text("\n".join(head) + "\n" + "\n".join(sections), encoding="utf-8")
    return total


def main_index(ext_total):
    groups = {}
    for sk in sorted(OUT.rglob("SKILL.md")):
        rel = sk.parent.relative_to(OUT).parts
        top = rel[0]
        if top in {"anthropic", "external"}:
            if len(rel) != 3:
                continue
            group = f"{top}/{rel[1]}"
        else:
            if len(rel) != 2:
                continue
            group = top
        n, d = frontmatter(sk)
        src = ""
        if top == "community" and (sk.parent / "SOURCE.md").exists():
            m = re.search(r"^Source:\s*https://github.com/(\S+)", (sk.parent / "SOURCE.md").read_text(encoding="utf-8"), re.M)
            src = m.group(1) if m else ""
        groups.setdefault(group, []).append((n, src, d, sk.parent.relative_to(ROOT).as_posix()))

    order = lambda g: ({"muslih": 0, "community": 1}.get(g, 2 if g.startswith("external") else 3), g)
    total = sum(len(v) for v in groups.values())
    lines = ["# فهرس المهارات", "",
             f"إجمالي المهارات داخل `skills/`: **{total}** — يُولَّد تلقائياً بواسطة `scripts/sync-skills.py`.", "",
             f"وهناك **{ext_total}** مهارة إضافية من claude-code-templates و ruflo في **[SKILLS-EXTERNAL.md](SKILLS-EXTERNAL.md)**.", ""]
    for g in sorted(groups, key=order):
        rows = sorted(groups[g], key=lambda x: x[3])
        lines += [f"## {g} ({len(rows)})", ""]
        if g == "community":
            lines += ["مهارات مجتمعية مختارة — كل مجلد فيه LICENSE و SOURCE.md.", "",
                      "| المهارة | المصدر | الوصف |", "|---|---|---|"]
            lines += [f"| [{n}]({p}/SKILL.md) | {s} | {short(d)} |" for n, s, d, p in rows]
        else:
            lines += ["| المهارة | الوصف |", "|---|---|"]
            lines += [f"| [{n}]({p}/SKILL.md) | {short(d)} |" for n, s, d, p in rows]
        lines.append("")
    (ROOT / "SKILLS.md").write_text("\n".join(lines), encoding="utf-8")
    return total


def main():
    OUT.mkdir(exist_ok=True)
    print("anthropics/")
    for repo_dir in sorted((ROOT / "anthropics").iterdir()):
        if repo_dir.is_dir():
            copy_repo(repo_dir, OUT / "anthropic" / repo_dir.name)
    print("community (copied)")
    for rel in COPY_REPOS:
        copy_repo(ROOT / rel, OUT / "external" / Path(rel).name)
    for extra in sys.argv[1:]:
        for sk in sorted(Path(extra).glob("*/SKILL.md")):
            shutil.copytree(sk.parent, OUT / "muslih" / sk.parent.name, dirs_exist_ok=True)
    print("community (index only)")
    ext = external_index(submodule_urls())
    total = main_index(ext)
    print(f"{total} skills in skills/, {ext} in SKILLS-EXTERNAL.md")


if __name__ == "__main__":
    main()
