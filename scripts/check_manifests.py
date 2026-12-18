#!/usr/bin/env python3
"""Check the plugin manifests and look for personal paths.

- Every plugin in plugins/ has .claude-plugin/plugin.json and .cursor-plugin/plugin.json,
  and the two agree on name, version and description.
- Every plugin in plugins/ is in .claude-plugin/marketplace.json, with the same version.
- No file outside .git contains a home directory path (/home/<user>/ or /Users/<user>/).

Exit 1 on any problem. Standard library only.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PERSONAL = re.compile(r"/(home|Users)/[A-Za-z0-9._-]+/")


def main():
    problems = []
    catalog = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    listed = {p["name"]: p for p in catalog["plugins"]}
    for plugin in sorted(p for p in (ROOT / "plugins").iterdir() if p.is_dir()):
        manifests = {}
        for kind in ("claude", "cursor"):
            path = plugin / f".{kind}-plugin" / "plugin.json"
            if not path.is_file():
                problems.append(f"{path.relative_to(ROOT)}: missing")
                continue
            manifests[kind] = json.loads(path.read_text())
        if len(manifests) == 2:
            for key in ("name", "version", "description"):
                if manifests["claude"].get(key) != manifests["cursor"].get(key):
                    problems.append(f"plugins/{plugin.name}: {key} differs between the two manifests")
        claude = manifests.get("claude", {})
        if claude.get("name") != plugin.name:
            problems.append(f"plugins/{plugin.name}: manifest name is {claude.get('name')!r}")
        entry = listed.get(plugin.name)
        if entry is None:
            problems.append(f"plugins/{plugin.name}: not listed in marketplace.json")
        elif entry.get("version") != claude.get("version"):
            problems.append(f"plugins/{plugin.name}: marketplace.json says version "
                            f"{entry.get('version')}, plugin.json says {claude.get('version')}")

    files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True,
                           check=True).stdout.split()
    for name in files:
        path = ROOT / name
        if not path.is_file() or path.stat().st_size > 1_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if PERSONAL.search(line):
                problems.append(f"{name}:{number}: personal path: {line.strip()[:80]}")

    for problem in problems:
        print(problem)
    if not problems:
        print("manifests agree; no personal paths")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
