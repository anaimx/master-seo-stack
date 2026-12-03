#!/usr/bin/env python3
"""Check repository-local skill structure and manual links; no network or dependencies."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote


def check(root: Path) -> dict:
    errors: list[str] = []
    skills = sorted((root / "skills").glob("*/SKILL.md"))
    if not skills:
        errors.append("No skills/*/SKILL.md files found")
    names: set[str] = set()
    link_count = 0
    files = [root / "README.md", root / "THIRD_PARTY_NOTICES.md"]
    files += sorted((root / "docs").rglob("*.md"))
    files += sorted((root / "examples").rglob("*.md"))
    files += sorted((root / "verification").rglob("*.md"))
    files += sorted((root / "skills").rglob("*.md"))
    files += [p for p in (root / "docs/prerequisite-recovery.md", root / "docs/appendix-skill-authoring.md") if p not in files]
    for path in skills:
        text = path.read_text(encoding="utf-8-sig")
        relative = path.relative_to(root).as_posix()
        front = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.S)
        if not front:
            errors.append(f"{relative}: missing YAML frontmatter")
            continue
        name = re.search(r"^name:\s*['\"]?([a-z0-9-]+)['\"]?\s*$", front[1], re.M)
        description = re.search(r"^description:\s*\S", front[1], re.M)
        if not name or name[1] != path.parent.name:
            errors.append(f"{relative}: name must match its folder")
        elif name[1] in names:
            errors.append(f"{relative}: duplicate name {name[1]}")
        else:
            names.add(name[1])
        if not description:
            errors.append(f"{relative}: missing description")
        body = text[front.end():]
        if not re.search(r"^\s*\d+[.)]\s", body, re.M):
            errors.append(f"{relative}: no ordered procedure")
        for label, pattern in (
            ("inputs", r"\binputs?\b"),
            ("output", r"\boutputs?|deliverables?\b"),
            ("validation", r"\bverif\w*|validat\w*|completion\b"),
            ("missing-data path", r"\bmissing|unavailable|incomplete\b"),
        ):
            if not re.search(pattern, body, re.I):
                errors.append(f"{relative}: no {label} marker; inspect manually")
        recovery = re.search(r"^## Prerequisite recovery\s*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
        if not recovery:
            errors.append(f"{relative}: missing Prerequisite recovery section")
        else:
            first_step = re.search(r"^\s*\d+[.)]\s", body, re.M)
            if first_step and recovery.end() > first_step.start():
                errors.append(f"{relative}: the entire recovery section must appear before the ordered procedure")
            for label in ("Minimum input", "Optional upgrades", "Without a connector", "Access or quota failure", "Resume with"):
                if not re.search(r"^- \*\*" + re.escape(label) + r":\*\*[^\S\n]*\S[^\n]*", recovery[1], re.M):
                    errors.append(f"{relative}: recovery needs nonempty {label}")
            if not re.search(r"\[[^\]\n]+\]\(https://[^\s)]+\)", recovery[1]):
                errors.append(f"{relative}: recovery needs an HTTPS guidance link; verify official provenance manually")
        if re.search(r"skill://|file:///|[A-Za-z]:[/\\]Users[/\\]|\.omp[/\\]agent[/\\]skills", text, re.I):
            errors.append(f"{relative}: nonportable operational dependency")
        if re.search(r"\b(?:raichu|charizard|pikachu|gengar|golem|venusaur|blastoise|pokemon)\b", text, re.I):
            errors.append(f"{relative}: non-descriptive operational name")
    for path in files:
        relative = path.relative_to(root).as_posix()
        if not path.is_file():
            errors.append(f"{relative}: missing manual")
            continue
        text = path.read_text(encoding="utf-8-sig")
        # Inline Markdown links only; external URLs are not fetched. Code-fence
        # examples are still checked when they contain literal manual links.
        for match in re.finditer(r"\[[^\]\n]+\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)", text):
            target = match[1]
            if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
                continue
            target = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not target:
                continue
            link_count += 1
            destination = (path.parent / target).resolve()
            if not destination.is_relative_to(root.resolve()):
                errors.append(f"{relative}: link escapes repository: {target}")
            elif not destination.exists():
                errors.append(f"{relative}: missing link target: {target}")
    for path in sorted((root / "examples").glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8-sig"))
            if data.get("dummy") is not True:
                errors.append(f"{path.relative_to(root)}: fixture must identify itself as dummy")
        except (ValueError, AttributeError) as exc:
            errors.append(f"{path.relative_to(root)}: invalid fixture: {exc}")
    return {
        "skills": len(skills), "names": sorted(names), "manual_files": len(files),
        "local_links": link_count, "errors": errors,
        "limits": "Structure, recovery fields and link targets only; not semantic, English, official-link provenance, source coverage, anchor, external URL or client-runtime acceptance.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    result = check(args.root.resolve())
    print(json.dumps(result, indent=2))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    sys.exit(main())
