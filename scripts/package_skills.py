#!/usr/bin/env python3
"""Package selected standalone skill folders locally; never install or configure a client."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import stat
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ("operational", "research", "both")
NAME_RE = re.compile(r"\A[a-z0-9]+(?:-[a-z0-9]+)*\Z")
LINK_RE = re.compile(r"\[[^\]\n]+\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)")
# Conservative staging-only policy, not a complete list of every client's discovery paths.
DISCOVERY_PARTS = {"skills", ".agents", ".claude", ".codex", ".omp", ".gemini", ".cursor", ".opencode", ".antigravity", "plugins"}
NOTICES = ("LICENSE", "THIRD_PARTY_NOTICES.md")


def markdown_links(text: str) -> list[re.Match]:
    """Find actual inline Markdown links, not code-span or fenced-code examples."""
    visible = []
    fence = None
    for line in text.splitlines(keepends=True):
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker and fence is None:
            fence = marker.group(1)
            visible.append(" " * len(line))
        elif fence is not None:
            visible.append(" " * len(line))
            if marker and marker.group(1)[0] == fence[0] and len(marker.group(1)) >= len(fence):
                fence = None
        else:
            visible.append(re.sub(r"(`+)(?:(?!\1)[^\n])*?\1", lambda match: " " * len(match.group(0)), line))
    return list(LINK_RE.finditer("".join(visible)))


def reject_links(path: Path) -> None:
    """Reject symlinks and Windows reparse points, including junction ancestors."""
    for component in (path, *path.parents):
        try:
            info = component.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError(f"Symlink or reparse point is not allowed: {component}")


def read_catalog(root: Path) -> dict:
    path = root / "scripts/skill_profiles.json"
    reject_links(path)
    catalog = json.loads(path.read_text(encoding="utf-8"))
    if catalog.get("schema_version") != 1 or not catalog.get("default_maturity"):
        raise ValueError("Unsupported or incomplete profile catalog")
    rows = catalog.get("skills")
    if not isinstance(rows, dict) or not rows:
        raise ValueError("Profile catalog must contain skill rows")
    for name, row in rows.items():
        if not NAME_RE.fullmatch(name) or not isinstance(row, dict):
            raise ValueError(f"Invalid catalog skill name or row: {name!r}")
        if row.get("profile") not in PROFILES[:2] or not row.get("basis"):
            raise ValueError(f"Invalid profile or missing classification basis: {name}")
    skills = root / "skills"
    reject_links(skills)
    actual = set()
    for path in skills.iterdir():
        reject_links(path)
        if not path.is_dir():
            raise ValueError(f"Unexpected file in skills directory: {path.name}")
        actual.add(path.name)
    if set(rows) != actual:
        raise ValueError("Profile catalog must match every source skill folder exactly")
    return catalog


def validate_destination(root: Path, destination: str) -> Path:
    if not destination.strip():
        raise ValueError("An explicit destination is required")
    if ".." in re.split(r"[/\\]", destination):
        raise ValueError("Destination must not contain parent traversal")
    path = Path(destination).expanduser().absolute()
    reject_links(path)
    path = path.resolve()
    if path == root or path.is_relative_to(root) or root.is_relative_to(path):
        raise ValueError("Destination must not overlap the source repository")
    if any(part.casefold() in DISCOVERY_PARTS for part in path.parts):
        raise ValueError("Choose a staging destination outside client discovery paths and skills folders")
    if path.exists():
        raise ValueError(f"Destination already exists; nothing overwritten: {path}")
    if not path.parent.is_dir():
        raise ValueError("Destination parent must already exist")
    return path


def plan_skill(root: Path, name: str, selected: set[str]) -> tuple[dict[Path, Path], dict[Path, dict[str, str]]]:
    """Plan original files and close actual relative-link dependencies inside one folder."""
    skills = root / "skills"
    origin = skills / name
    files: dict[Path, Path] = {}
    replacements: dict[Path, dict[str, str]] = {}
    if not (origin / "SKILL.md").is_file():
        raise ValueError(f"Missing SKILL.md: {name}")
    for directory, dirs, names in os.walk(origin, followlinks=False):
        for entry in [*dirs, *names]:
            reject_links(Path(directory) / entry)
        for entry in names:
            source = Path(directory) / entry
            if not source.is_file():
                raise ValueError(f"Only regular source files can be packaged: {source}")
            files[source] = source.relative_to(origin)
    pending = list(files)
    while pending:
        source = pending.pop()
        if source.suffix.lower() != ".md":
            continue
        text = source.read_text(encoding="utf-8-sig")
        changes = {}
        for match in markdown_links(text):
            raw = match.group(1)
            parsed = urlsplit(raw)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            decoded = unquote(parsed.path)
            if decoded.startswith(("/", "\\")) or "\\" in decoded:
                raise ValueError(f"Unsupported absolute or backslash link in {source}: {raw}")
            target = source.parent / decoded
            reject_links(target)
            target = target.resolve()
            if not target.is_file() or not target.is_relative_to(skills):
                raise ValueError(f"Missing or out-of-library dependency in {source}: {raw}")
            relative = target.relative_to(skills)
            owner = relative.parts[0]
            if owner not in selected:
                raise ValueError(f"{name} depends on excluded skill {owner}: {raw}; choose a compatible profile or repair the source first")
            if target not in files:
                if owner != name and (len(relative.parts) < 3 or relative.parts[1] != "references"):
                    raise ValueError(f"Cross-skill runtime dependency is not a supporting reference: {raw}")
                relocated = target.relative_to(origin) if owner == name else Path("references/package-dependencies") / relative
                if relocated in files.values():
                    raise ValueError(f"Relocated reference collides with existing package file: {relocated}")
                files[target] = relocated
                pending.append(target)
            rewritten = Path(os.path.relpath(files[target], files[source].parent)).as_posix()
            rewritten += ("?" + parsed.query if parsed.query else "") + ("#" + parsed.fragment if parsed.fragment else "")
            if rewritten != raw:
                changes[raw] = rewritten
        if changes:
            replacements[source] = changes
    return files, replacements


def package_skills(root: Path, profile: str, destination: str) -> tuple[Path, int]:
    root = root.resolve()
    dest = validate_destination(root, destination)
    catalog = read_catalog(root)
    selected = {name for name, row in catalog["skills"].items() if profile == "both" or row["profile"] == profile}
    plans = {name: plan_skill(root, name, selected) for name in sorted(selected)}
    for notice in NOTICES:
        reject_links(root / notice)
        if not (root / notice).is_file():
            raise ValueError(f"Missing package rights notice: {notice}")
    manifest = {
        "profile": profile,
        "classification_basis": catalog["classification_basis"],
        "installation_status": "local-staging-only-not-installed",
        "skills": {name: {**catalog["skills"][name], "maturity": catalog["skills"][name].get("maturity", catalog["default_maturity"])} for name in sorted(selected)},
        "relocated_references": [],
    }
    # Exclusive creation prevents any silent overwrite. Clean up only the directory we created.
    dest.mkdir()
    try:
        for name, (files, replacements) in plans.items():
            skill_dest = dest / "skills" / name
            for source, relative in files.items():
                target = skill_dest / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                if source in replacements:
                    text = source.read_text(encoding="utf-8-sig")
                    changes = replacements[source]
                    for match in reversed(markdown_links(text)):
                        if match.group(1) in changes:
                            text = text[:match.start(1)] + changes[match.group(1)] + text[match.end(1):]
                    target.write_text(text, encoding="utf-8")
                else:
                    shutil.copy2(source, target)
                if not source.is_relative_to(root / "skills" / name):
                    manifest["relocated_references"].append({"skill": name, "source": source.relative_to(root).as_posix(), "packaged": target.relative_to(dest).as_posix()})
            # Keep rights with a skill even when its folder alone is transferred later.
            shutil.copy2(root / "LICENSE", skill_dest / "LICENSE")
            shutil.copy2(root / "THIRD_PARTY_NOTICES.md", skill_dest / "THIRD_PARTY_NOTICES.txt")
        for notice in NOTICES:
            shutil.copy2(root / notice, dest / notice)
        (dest / "package-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    except BaseException:
        shutil.rmtree(dest)
        raise
    return dest, len(selected)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--profile", choices=PROFILES, help="Explicit noninteractive package selection")
    choice.add_argument("--interactive", action="store_true", help="Ask Operational / Research / Both in the terminal")
    parser.add_argument("--destination", required=True, help="New staging folder outside the repository and client discovery paths; parent must exist")
    args = parser.parse_args(argv)
    profile = args.profile
    if profile is None:
        if not args.interactive and not sys.stdin.isatty():
            parser.error("Use --profile for noninteractive execution, or --interactive to request a terminal choice")
        print("1. Operational: routine workflows, not organizational approval or proven SEO outcomes")
        print("2. Research: exploratory AI-search interpretation; invoke explicitly")
        print("3. Both: union of the two sets")
        try:
            answer = input("Choose 1, 2, 3 or a profile name: ").strip().lower()
        except EOFError:
            parser.error("No selection received; nothing packaged")
        profile = {"1": "operational", "2": "research", "3": "both"}.get(answer, answer)
        if profile not in PROFILES:
            parser.error("Invalid selection; nothing packaged")
    try:
        destination, count = package_skills(ROOT, profile, args.destination)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Packaging refused: {error}\n")
    print(f"Packaged {count} {profile} skills at {destination}; no client installation performed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
