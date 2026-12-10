#!/usr/bin/env python3
"""deep-plan skaneri: loyihani to'liq ko'zdan kechiradi (faqat standart kutubxona).

Ishlatish:  scan.py [loyiha_papkasi]   -> markdown faktlarni chiqaradi
Gate orqali: gate.py scan              -> .deep-plan/SKANER.md ni yangilaydi
Maxfiy qiymatlar hech qachon chiqarilmaydi, faqat fayl va qator raqami.
"""
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "env", "__pycache__", "dist", "build", ".next",
             ".nuxt", "target", ".idea", ".vscode", ".deep-plan", ".mypy_cache", ".pytest_cache",
             ".gradle", "Pods", ".dart_tool", "coverage", ".cache", "vendor", ".claude"}
SRC_EXT = {".py", ".js", ".ts", ".tsx", ".jsx", ".java", ".kt", ".go", ".rs", ".rb", ".php", ".c", ".cpp",
           ".h", ".cs", ".swift", ".dart", ".html", ".css", ".scss", ".vue", ".svelte", ".sh", ".sql", ".lua"}
MANIFESTS = ["package.json", "requirements.txt", "pyproject.toml", "Pipfile", "setup.py", "Cargo.toml", "go.mod",
             "pom.xml", "build.gradle", "composer.json", "pubspec.yaml", "Gemfile", "Dockerfile",
             "docker-compose.yml", "docker-compose.yaml", "Makefile", ".env", ".env.example", ".gitignore",
             "README.md", "tsconfig.json", "vite.config.js", "vite.config.ts"]
ENTRY = {"main.py", "app.py", "bot.py", "manage.py", "server.py", "index.js", "index.ts", "server.js",
         "app.js", "main.js", "main.go", "main.rs", "index.html", "main.dart", "Main.java"}
SECRETS = [
    ("AWS kalit", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Maxfiy kalit (PRIVATE KEY)", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("GitHub token", re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}")),
    ("API kalit (sk-...)", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}")),
    ("Telegram bot tokeni", re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b")),
    ("Kodga yozilgan parol/kalit", re.compile(
        r"(?i)\b(password|passwd|secret|api[_-]?key|token)\b\s*[:=]\s*[\"'][^\"'\s]{8,}[\"']")),
]
RISKY = [
    ("eval/exec", re.compile(r"\b(eval|exec)\s*\(")),
    ("shell=True / os.system", re.compile(r"shell\s*=\s*True|os\.system\s*\(")),
    ("innerHTML / dangerouslySetInnerHTML", re.compile(r"\.innerHTML\s*=|dangerouslySetInnerHTML")),
    ("SQL satrni birlashtirish", re.compile(r"(?i)(select|insert|update|delete)\b[^\n;]{0,80}(\+|%s|f[\"'])\s*")),
    ("jim except (xatoni yutadi)", re.compile(r"except\s*(Exception)?\s*:\s*(pass|\.\.\.)?\s*$")),
    ("verify=False (SSL o'chirilgan)", re.compile(r"verify\s*=\s*False")),
]
MARK = re.compile(r"\b(TODO|FIXME|HACK|XXX)\b")
TEST_PAT = re.compile(r"(^test_.*\.py$|_test\.(py|go)$|\.(test|spec)\.(js|ts|tsx|jsx)$)")
MAX_FILES = 20000
MAX_BYTES = 1_000_000


def walk(root):
    n = 0
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for f in fns:
            n += 1
            if n > MAX_FILES:
                return
            yield Path(dp) / f


def has_source(root):
    return any(p.suffix.lower() in SRC_EXT for p in walk(root))


def read_text(p):
    try:
        if p.stat().st_size > MAX_BYTES:
            return None
        b = p.read_bytes()
        if b"\0" in b[:2048]:
            return None
        return b.decode("utf-8", "ignore")
    except OSError:
        return None


def git(root, *args):
    try:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=5)
        return r.stdout.strip() if r.returncode == 0 else None
    except Exception:
        return None


def collect(root):
    root = Path(root).resolve()
    exts, loc, big, manifests, entries, tests = Counter(), Counter(), [], [], [], []
    marks, secrets, risky = Counter(), [], Counter()
    risky_at, total, env_files = {}, 0, []
    for p in walk(root):
        total += 1
        rel = str(p.relative_to(root))
        name, ext = p.name, p.suffix.lower()
        if name in MANIFESTS or name.startswith(".env"):
            manifests.append(rel)
        if name.startswith(".env") and name != ".env.example":
            env_files.append(rel)
        if name in ENTRY:
            entries.append(rel)
        if TEST_PAT.search(name) or "/tests/" in "/" + rel.replace("\\", "/") or "/__tests__/" in rel:
            tests.append(rel)
        if ext not in SRC_EXT and not name.startswith(".env") and name not in MANIFESTS:
            continue
        text = read_text(p)
        if text is None:
            continue
        lines = text.splitlines()
        if ext in SRC_EXT:
            exts[ext] += 1
            loc[ext] += len(lines)
            big.append((len(lines), rel))
        for i, ln in enumerate(lines, 1):
            if ext in SRC_EXT and MARK.search(ln):
                marks[rel] += 1
            for label, rx in SECRETS:
                if rx.search(ln) and not name.endswith(".example") and "example" not in ln.lower():
                    secrets.append((label, rel, i))
            if ext in SRC_EXT:
                for label, rx in RISKY:
                    if rx.search(ln):
                        risky[label] += 1
                        risky_at.setdefault(label, []).append(f"{rel}:{i}")
    gi = root / ".gitignore"
    ignored_env = gi.exists() and re.search(r"^\.env", gi.read_text(errors="ignore"), re.M) is not None
    return dict(root=str(root), total=total, exts=exts, loc=loc, big=sorted(big, reverse=True)[:5],
                manifests=sorted(set(manifests)), entries=entries, tests=tests, marks=marks,
                secrets=secrets, risky=risky, risky_at=risky_at, env_files=env_files, ignored_env=ignored_env,
                ci=(root / ".github" / "workflows").is_dir(), is_git=(root / ".git").exists(),
                git_status=git(root, "status", "--short"), git_last=git(root, "log", "-1", "--format=%h %s"))


def render(f):
    o = []
    a = o.append
    a(f"- Fayllar (skaner qilingan): {f['total']}")
    if f["exts"]:
        a("- Tillar (fayl soni / qator): " + ", ".join(f"{e} {c}/{f['loc'][e]}" for e, c in f["exts"].most_common(6)))
    a("- Manifest va sozlama fayllari: " + (", ".join(f["manifests"]) or "yo'q"))
    a("- Kirish nuqtalari (taxminiy): " + (", ".join(f["entries"][:6]) or "aniqlanmadi"))
    if f["big"]:
        a("- Eng katta fayllar: " + ", ".join(f"{r} ({n})" for n, r in f["big"]))
    a(f"- Test fayllari: {len(f['tests'])}" + ("  <- TEST YO'Q, bu xavf" if not f["tests"] else ""))
    a("- CI (.github/workflows): " + ("bor" if f["ci"] else "yo'q"))
    if f["is_git"]:
        a("- Git: oxirgi commit: " + (f["git_last"] or "?") + "; o'zgartirilgan fayllar: "
          + str(len((f["git_status"] or "").splitlines())))
    else:
        a("- Git: yo'q (o'zgarishni kuzatib bo'lmaydi, birinchi navbatda git init tavsiya etiladi)")
    tm = sum(f["marks"].values())
    a(f"- TODO/FIXME/HACK/XXX belgilari: {tm}" + (" (" + ", ".join(f"{r}:{c}" for r, c in f["marks"].most_common(3)) + ")" if tm else ""))
    if f["env_files"]:
        a("- .env fayllari: " + ", ".join(f["env_files"]) + ("" if f["ignored_env"] else "  <- .gitignore da .env YO'Q"))
    if f["secrets"]:
        a(f"- MAXFIY QIYMAT GUMONI: {len(f['secrets'])} ta (qiymat ko'rsatilmaydi):")
        for lb, rel, ln in f["secrets"][:10]:
            a(f"  - {lb}: {rel}:{ln}")
    else:
        a("- Maxfiy qiymat gumoni: topilmadi (bu kafolat emas)")
    if f["risky"]:
        a("- Xavfli naqshlar (qo'lda tekshirish kerak):")
        for lb, c in f["risky"].most_common():
            a(f"  - {lb}: {c} ta, masalan {', '.join(f['risky_at'][lb][:3])}")
    return "\n".join(o)


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    print(render(collect(root)))


if __name__ == "__main__":
    main()
