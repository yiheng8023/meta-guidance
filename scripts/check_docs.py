"""Check the bilingual entry points and inline file links using Python 3."""

import posixpath
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = {"en": "", "zh-CN": ".zh-CN"}
AI = {"en": "guidance/ai/meta-guidance.md", "zh-CN": "guidance/ai/meta-guidance.zh-CN.md"}


def check(files):
    errors = []
    links = {}
    for name, body in files.items():
        if not name.endswith(".md"):
            continue
        if not body.strip():
            errors.append(f"{name} is empty")
        links[name] = set()
        for line_no, line in enumerate(body.splitlines(), 1):
            for href in re.findall(r"\]\(([^)\s]+)\)", line):
                url = urlsplit(href)
                if url.scheme or url.netloc or not url.path:
                    continue
                target = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path)))
                links[name].add(target)
                if target not in files and not any(p.startswith(target + "/") for p in files):
                    errors.append(f"{name}:{line_no} missing target {target}")

    for language, suffix in LANGUAGES.items():
        readme = f"README{suffix}.md"
        contributing = f"CONTRIBUTING{suffix}.md"
        other = next(s for s in LANGUAGES.values() if s != suffix)
        texts = {f"guidance/general.{language}.md", AI[language]}
        for path in sorted({readme, contributing} | texts):
            if path not in files:
                errors.append(f"Missing document {path}")
        required = {
            readme: texts | {f"README{other}.md", contributing, "LICENSE"},
            contributing: {f"CONTRIBUTING{other}.md", readme},
            AI[language]: set(AI.values()) - {AI[language]},
        }
        for page, targets in required.items():
            for target in sorted(targets - links.get(page, set())):
                errors.append(f"{page} needs a link to {target}")
    return errors


def main():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    files = {}
    for name in tracked.decode().split("\0"):
        if name and (ROOT / name).is_file():
            files[name] = (ROOT / name).read_text(encoding="utf-8") if name.endswith(".md") else ""
    errors = check(files)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Bilingual entry points and local file links passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
