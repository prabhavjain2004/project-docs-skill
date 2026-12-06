#!/usr/bin/env python3
"""Report undefined IDs, duplicate IDs and broken relative links in a docs set."""
import pathlib
import re
import sys

ID = r"(?:PRD|HLD|Tech|UX|RULES)_\d+(?:\.\d+){0,2}"
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
files = [f for f in (root / "docs").rglob("*.md")]
files += [f for f in (root / "AGENTS.md", root / "CLAUDE.md", root / "README.md") if f.exists()]
if not files:
    sys.exit(f"No documents found under {root}")

defined, refs, problems = {}, {}, []
for f in files:
    # Code blocks hold examples, not real definitions or links.
    text = re.sub(r"(?ms)^```.*?^```", "", f.read_text(encoding="utf-8"))
    for m in re.finditer(rf"(?m)^(?:#{{1,4}} |- \*\*)({ID})", text):
        if m.group(1) in defined:
            problems.append(f"duplicate {m.group(1)}: {defined[m.group(1)]} and {f}")
        defined[m.group(1)] = f
    for i in re.findall(rf"\b{ID}\b", text):
        refs.setdefault(i, f)
    for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
        if "://" not in link and not link.startswith("mailto:") and not (f.parent / link).exists():
            problems.append(f"broken link in {f}: {link}")

# Defining PRD_4.6.2 also covers references to PRD_4.6 and PRD_4.
known = set(defined)
for i in defined:
    while "." in i:
        i = i.rsplit(".", 1)[0]
        known.add(i)
problems += [f"undefined {i} (first seen in {f})" for i, f in sorted(refs.items()) if i not in known]

print("\n".join(problems) or f"OK: {len(files)} files, {len(defined)} IDs")
sys.exit(1 if problems else 0)
