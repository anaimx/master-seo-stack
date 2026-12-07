#!/usr/bin/env python3
"""Check repository-local skill contracts, migration manifest, and manual links; no network or dependencies."""
from __future__ import annotations

import argparse
from collections import deque
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

LEGACY_MANIFEST_REL = "scripts/legacy_skills.json"
LEGACY_HASH_ALGORITHM = "sha256-lf-utf8"
SHA256_RE = re.compile(r"\A[0-9a-f]{64}\Z")
SKILL_NAME_RE = re.compile(r"\A[a-z0-9-]+\Z")

RETIRED_BOILERPLATE_FINGERPRINT = (
    "check supplied evidence and the tools this client actually exposes first. "
    "minimum input lets you start the limited deliverable named below."
)

PORTABILITY_RE = re.compile(
    r"skill://|file:///|[A-Za-z]:[/\\]Users[/\\]|\.omp[/\\]agent[/\\]skills",
    re.I,
)
CODENAME_RE = re.compile(
    r"\b(?:raichu|charizard|pikachu|gengar|golem|venusaur|blastoise|pokemon)\b",
    re.I,
)
LINK_RE = re.compile(r"\[[^\]\n]+\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)")
HTTP_LINK_RE = re.compile(r"\[[^\]\n]+\]\(http://[^\s)]+\)", re.I)
INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1)[^\n])+?\1")
FENCE_OPEN_RE = re.compile(r"^([ \t]*)(`{3,}|~{3,})(.*)$")
FENCE_CLOSE_RE = re.compile(r"^([ \t]*)(`{3,}|~{3,})[ \t]*$")
LIST_ITEM_RE = re.compile(r"^([ \t]*)([-+*]|\d{1,9}[.)])(?:([ \t]+)|$)")
YAML_LEADING_INDICATORS = set("[{>|*&!%@`#?")


def visual_indent(prefix: str) -> int:
    return len(prefix.expandtabs(4))


def is_valid_pinned_md_rel(rel_file: object) -> bool:
    if not isinstance(rel_file, str) or "\\" in rel_file or rel_file.startswith("/") or not rel_file.endswith(".md"):
        return False
    parts = rel_file.split("/")
    return all(part and part not in (".", "..") for part in parts) and parts[-1] != ".md"


def iter_skill_support_markdown(skill_dir: Path) -> list[Path]:
    return sorted(
        p
        for p in skill_dir.rglob("*.md")
        if p.is_file() and p.relative_to(skill_dir).as_posix() != "SKILL.md"
    )


def resolve_within_skill_dir(
    skill_dir: Path,
    skill_dir_resolved: Path,
    doc_path: Path,
    target: str,
) -> Path | None:
    """Resolve a relative link target only if its traversal never leaves skill_dir."""
    if target.startswith(("/", "\\")) or Path(target).is_absolute():
        return None
    start_rel = doc_path.parent.relative_to(skill_dir)
    stack = [] if start_rel == Path(".") else list(start_rel.parts)
    for part in re.split(r"[/\\]", target):
        if part in ("", "."):
            continue
        if part == "..":
            if not stack:
                return None
            stack.pop()
        else:
            stack.append(part)
    destination = (doc_path.parent / target).resolve()
    if not destination.is_relative_to(skill_dir_resolved):
        return None
    return destination


def normalize_lf(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def canonical_lf_sha256(path: Path) -> str:
    normalized = normalize_lf(path.read_text(encoding="utf-8-sig"))
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def strip_code_fences(text: str) -> tuple[str, bool]:
    """Remove fenced code blocks (``` or ~~~), including list-indented fences, and report unclosed fences."""
    in_fence = False
    fence_char = ""
    fence_len = 0
    fence_base_indent = 0
    list_indents: list[int] = []
    lines: list[str] = []
    for line in normalize_lf(text).splitlines():
        if not in_fence:
            if not line.strip():
                lines.append(line)
                continue
            leading_ws = line[: len(line) - len(line.lstrip(" \t"))]
            line_indent = visual_indent(leading_ws)
            while list_indents and line_indent < list_indents[-1]:
                list_indents.pop()
            base_indent = list_indents[-1] if list_indents else 0
            list_match = LIST_ITEM_RE.match(line) if line_indent <= base_indent + 3 else None
            if list_match:
                marker_end = visual_indent(list_match[1] + list_match[2])
                raw_content_col = visual_indent(list_match[0])
                if not list_match[3] or raw_content_col - marker_end > 4:
                    content_col = marker_end + 1
                else:
                    content_col = raw_content_col
                list_indents.append(content_col)
                lines.append(line)
                continue
            opener = FENCE_OPEN_RE.match(line)
            if opener and line_indent <= base_indent + 3:
                marker, info = opener[2], opener[3]
                if marker[0] == "`" and "`" in info:
                    lines.append(line)
                else:
                    in_fence = True
                    fence_char = marker[0]
                    fence_len = len(marker)
                    fence_base_indent = base_indent
                    lines.append("")
            else:
                lines.append(line)
        else:
            closer = FENCE_CLOSE_RE.match(line)
            if closer:
                close_indent = visual_indent(closer[1])
                close_marker = closer[2]
                if (
                    close_marker[0] == fence_char
                    and len(close_marker) >= fence_len
                    and close_indent <= fence_base_indent + 3
                ):
                    in_fence = False
                    fence_char = ""
                    fence_len = 0
                    fence_base_indent = 0
            lines.append("")
    return "\n".join(lines), in_fence


def mask_inline_code(text: str) -> str:
    """Replace inline backtick spans with a safe placeholder while preserving surrounding link syntax."""
    return INLINE_CODE_RE.sub("INLINE_CODE", text)


def parse_flat_frontmatter(text: str, relative: str, errors: list[str]) -> tuple[dict[str, str] | None, str]:
    """Validate the repository's flat single-line scalar YAML frontmatter subset."""
    normalized = normalize_lf(text)
    front = re.match(r"\A---\n(.*?)\n---(?:\n|\Z)", normalized, re.S)
    if not front:
        errors.append(f"{relative}: missing YAML frontmatter")
        return None, normalized

    fields: dict[str, str] = {}
    for raw_line in front[1].splitlines():
        if not raw_line.strip():
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):[ \t]*(.*)$", raw_line)
        if not match:
            errors.append(f"{relative}: malformed frontmatter line (flat single-line subset only): {raw_line!r}")
            continue
        key, raw_val = match[1], match[2].strip()
        if key in fields:
            errors.append(f"{relative}: duplicate frontmatter key '{key}'")
            continue
        if not raw_val:
            fields[key] = ""
            continue
        if raw_val[0] in ('"', "'"):
            quote = raw_val[0]
            if len(raw_val) < 2 or not raw_val.endswith(quote):
                errors.append(f"{relative}: unterminated quoted frontmatter scalar for '{key}'")
                fields[key] = ""
                continue
            inner = raw_val[1:-1]
            if quote == '"':
                if re.search(r"(?<!\\)(?:\\\\)*\\\Z", inner):
                    errors.append(f"{relative}: unterminated quoted frontmatter scalar for '{key}'")
                    fields[key] = ""
                    continue
                if re.search(r'(?<!\\)(?:\\\\)*"', inner):
                    errors.append(f"{relative}: unescaped double quote in frontmatter scalar for '{key}'")
                value = re.sub(r'\\(["\\])', r"\1", inner)
            else:
                if "'" in inner.replace("''", ""):
                    errors.append(f"{relative}: unescaped single quote in frontmatter scalar for '{key}'")
                value = inner.replace("''", "'")
            fields[key] = value
        else:
            if ": " in raw_val or raw_val.endswith(":"):
                errors.append(f"{relative}: unquoted ': ' or trailing ':' in frontmatter '{key}'; quote the scalar")
            if raw_val[0] in YAML_LEADING_INDICATORS or raw_val == "-" or raw_val.startswith("- "):
                errors.append(f"{relative}: unquoted leading YAML indicator in frontmatter '{key}'; quote the scalar")
            fields[key] = raw_val

    return fields, normalized[front.end():]


def load_legacy_manifest(root: Path, errors: list[str]) -> set[str]:
    """Load and verify the shrinking canonical-LF SHA-256 baseline manifest if present."""
    manifest_path = root / LEGACY_MANIFEST_REL
    if not manifest_path.exists():
        return set()
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        errors.append(f"{LEGACY_MANIFEST_REL}: invalid JSON: {exc}")
        return set()
    if not isinstance(data, dict):
        errors.append(f"{LEGACY_MANIFEST_REL}: root must be a JSON object")
        return set()
    if "hash_algorithm" in data and data["hash_algorithm"] != LEGACY_HASH_ALGORITHM:
        errors.append(f"{LEGACY_MANIFEST_REL}: unsupported hash_algorithm {data['hash_algorithm']!r}")
    skills_obj = data.get("skills")
    if not isinstance(skills_obj, dict):
        errors.append(f"{LEGACY_MANIFEST_REL}: 'skills' must be a JSON object")
        return set()

    keys = list(skills_obj.keys())
    if keys != sorted(keys):
        errors.append(f"{LEGACY_MANIFEST_REL}: 'skills' keys must be sorted")

    legacy_names: set[str] = set()
    for skill_name, file_map in skills_obj.items():
        if not isinstance(skill_name, str) or not SKILL_NAME_RE.fullmatch(skill_name):
            errors.append(f"{LEGACY_MANIFEST_REL}: invalid legacy skill name {skill_name!r}")
            continue
        skill_dir = root / "skills" / skill_name
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{LEGACY_MANIFEST_REL}: stale legacy skill entry '{skill_name}' (folder or SKILL.md missing)")
            continue
        legacy_names.add(skill_name)
        if not isinstance(file_map, dict):
            errors.append(f"{LEGACY_MANIFEST_REL}: entry for '{skill_name}' must be an object of file hashes")
            continue
        if "SKILL.md" not in file_map:
            errors.append(f"{LEGACY_MANIFEST_REL}: entry for '{skill_name}' must pin 'SKILL.md'")

        actual_files = {
            p.relative_to(skill_dir).as_posix()
            for p in skill_dir.rglob("*.md")
            if p.is_file()
        }

        valid_pinned: dict[str, str] = {}
        for rel_file, expected_hash in file_map.items():
            if not is_valid_pinned_md_rel(rel_file):
                errors.append(f"{LEGACY_MANIFEST_REL}: invalid pinned path '{rel_file}' in '{skill_name}'")
                continue
            if not isinstance(expected_hash, str) or not SHA256_RE.fullmatch(expected_hash):
                errors.append(f"{LEGACY_MANIFEST_REL}: invalid SHA-256 hash for '{skill_name}/{rel_file}'")
                continue
            valid_pinned[rel_file] = expected_hash

        for rel_file in sorted(set(file_map.keys()) - actual_files):
            errors.append(f"{LEGACY_MANIFEST_REL}: pinned file 'skills/{skill_name}/{rel_file}' does not exist on disk")

        for rel_file in sorted(actual_files - set(file_map.keys())):
            errors.append(
                f"skills/{skill_name}/{rel_file}: unpinned Markdown file added to legacy skill '{skill_name}' "
                f"while still listed in {LEGACY_MANIFEST_REL}; migrate it to practical-sop and remove it from the manifest"
            )

        for rel_file, expected_hash in sorted(valid_pinned.items()):
            if rel_file not in actual_files:
                continue
            actual_hash = canonical_lf_sha256(skill_dir / rel_file)
            if actual_hash != expected_hash:
                errors.append(
                    f"skills/{skill_name}/{rel_file}: legacy skill '{skill_name}' ({rel_file}) was modified "
                    f"while still listed in {LEGACY_MANIFEST_REL}; migrate it to practical-sop and remove it from the manifest"
                )

    return legacy_names


def check_portability(text: str, relative: str, errors: list[str]) -> None:
    if PORTABILITY_RE.search(text):
        errors.append(f"{relative}: nonportable operational dependency")
    if CODENAME_RE.search(text):
        errors.append(f"{relative}: non-descriptive operational name")


def iter_local_link_targets(text_no_fences: str) -> list[str]:
    targets: list[str] = []
    masked = mask_inline_code(text_no_fences)
    for match in LINK_RE.finditer(masked):
        raw_target = match[1]
        if re.match(r"[a-z][a-z0-9+.-]*:", raw_target, re.I) or raw_target.startswith("#"):
            continue
        cleaned = unquote(raw_target.split("#", 1)[0].split("?", 1)[0])
        if cleaned:
            targets.append(cleaned)
    return targets


def check_legacy_skill(body: str, relative: str, errors: list[str]) -> None:
    body_no_fences, _ = strip_code_fences(body)
    if not re.search(r"^\s*\d+[.)]\s", body_no_fences, re.M):
        errors.append(f"{relative}: no ordered procedure")
    for label, pattern in (
        ("inputs", r"\binputs?\b"),
        ("output", r"\boutputs?|deliverables?\b"),
        ("validation", r"\bverif\w*|validat\w*|completion\b"),
        ("missing-data path", r"\bmissing|unavailable|incomplete\b"),
    ):
        if not re.search(pattern, body_no_fences, re.I):
            errors.append(f"{relative}: no {label} marker; inspect manually")
    recovery = re.search(r"^## Prerequisite recovery\s*\n(.*?)(?=^## |\Z)", body_no_fences, re.M | re.S)
    if not recovery:
        errors.append(f"{relative}: missing Prerequisite recovery section")
    else:
        first_step = re.search(r"^\s*\d+[.)]\s", body_no_fences, re.M)
        if first_step and recovery.end() > first_step.start():
            errors.append(f"{relative}: the entire recovery section must appear before the ordered procedure")
        for label in ("Minimum input", "Optional upgrades", "Without a connector", "Access or quota failure", "Resume with"):
            if not re.search(r"^- \*\*" + re.escape(label) + r":\*\*[^\S\n]*\S[^\n]*", recovery[1], re.M):
                errors.append(f"{relative}: recovery needs nonempty {label}")
        if not re.search(r"\[[^\]\n]+\]\(https://[^\s)]+\)", recovery[1]):
            errors.append(f"{relative}: recovery needs an HTTPS guidance link; verify official provenance manually")


def check_practical_sop_skill(
    root: Path,
    skill_path: Path,
    body: str,
    relative: str,
    errors: list[str],
) -> None:
    skill_dir = skill_path.parent
    skill_dir_resolved = skill_dir.resolve()
    skill_dir_rel = skill_dir.relative_to(root).as_posix()

    body_no_fences, unclosed = strip_code_fences(body)
    if unclosed:
        errors.append(f"{relative}: unclosed fenced code block")
    if not re.search(r"^#\s+\S", body_no_fences, re.M):
        errors.append(f"{relative}: missing top-level # Title")
    if not re.search(r"^\s*\d+[.)]\s", body_no_fences, re.M):
        errors.append(f"{relative}: no ordered procedure")

    support_files = iter_skill_support_markdown(skill_dir)

    graph: dict[Path, list[Path]] = {}
    doc_entries: list[tuple[Path, str]] = [(skill_path, body_no_fences)]
    for support_path in support_files:
        support_rel = support_path.relative_to(root).as_posix()
        support_text = support_path.read_text(encoding="utf-8-sig")
        if not support_text.strip():
            errors.append(f"{support_rel}: empty support Markdown file")
        support_no_fences, support_unclosed = strip_code_fences(support_text)
        if support_unclosed:
            errors.append(f"{support_rel}: unclosed fenced code block")
        doc_entries.append((support_path, support_no_fences))

    for doc_path, doc_no_fences in doc_entries:
        doc_rel = doc_path.relative_to(root).as_posix()
        collapsed = re.sub(r"\s+", " ", doc_no_fences).lower()
        if RETIRED_BOILERPLATE_FINGERPRINT in collapsed:
            errors.append(
                f"{doc_rel}: contains retired legacy recovery boilerplate; "
                "write concise skill-specific conditional guidance instead"
            )
        if HTTP_LINK_RE.search(mask_inline_code(doc_no_fences)):
            errors.append(f"{doc_rel}: external http:// Markdown link not allowed; use https://")

        doc_resolved = doc_path.resolve()
        edges: list[Path] = []
        for target in iter_local_link_targets(doc_no_fences):
            destination = resolve_within_skill_dir(skill_dir, skill_dir_resolved, doc_path, target)
            if destination is None:
                errors.append(f"{doc_rel}: standalone skill link escapes {skill_dir_rel}/: {target}")
            elif destination.is_file():
                edges.append(destination)
        graph[doc_resolved] = edges

    reachable: set[Path] = set()
    queue: deque[Path] = deque([skill_path.resolve()])
    while queue:
        current = queue.popleft()
        if current in reachable:
            continue
        reachable.add(current)
        for nxt in graph.get(current, []):
            if nxt not in reachable:
                queue.append(nxt)

    for support_path in support_files:
        if support_path.resolve() not in reachable:
            support_rel = support_path.relative_to(root).as_posix()
            errors.append(f"{support_rel}: orphaned support Markdown file not reachable from SKILL.md")


def check(root: Path) -> dict:
    errors: list[str] = []
    skills = sorted((root / "skills").glob("*/SKILL.md"))
    if not skills:
        errors.append("No skills/*/SKILL.md files found")

    legacy_manifest_names = load_legacy_manifest(root, errors)

    names: set[str] = set()
    legacy_skill_names: list[str] = []
    practical_sop_skill_names: list[str] = []
    link_count = 0

    files = [root / "README.md", root / "THIRD_PARTY_NOTICES.md"]
    files += sorted((root / "docs").rglob("*.md"))
    files += sorted((root / "examples").rglob("*.md"))
    files += sorted((root / "verification").rglob("*.md"))
    files += sorted((root / "skills").rglob("*.md"))
    files += [
        p
        for p in (root / "docs/prerequisite-recovery.md", root / "docs/appendix-skill-authoring.md")
        if p not in files
    ]

    for path in skills:
        text = path.read_text(encoding="utf-8-sig")
        relative = path.relative_to(root).as_posix()
        folder_name = path.parent.name

        fields, body = parse_flat_frontmatter(text, relative, errors)
        is_legacy = folder_name in legacy_manifest_names
        if is_legacy:
            legacy_skill_names.append(folder_name)
        else:
            practical_sop_skill_names.append(folder_name)

        if fields is not None:
            declared_name = fields.get("name", "")
            if not declared_name or not SKILL_NAME_RE.fullmatch(declared_name) or declared_name != folder_name:
                errors.append(f"{relative}: name must match its folder")
            if declared_name:
                if declared_name in names:
                    errors.append(f"{relative}: duplicate name {declared_name}")
                else:
                    names.add(declared_name)
            if not fields.get("description", "").strip():
                errors.append(f"{relative}: missing description")

            if is_legacy:
                check_legacy_skill(body, relative, errors)
            else:
                check_practical_sop_skill(root, path, body, relative, errors)

        check_portability(text, relative, errors)
        for support_path in iter_skill_support_markdown(path.parent):
            support_rel = support_path.relative_to(root).as_posix()
            check_portability(support_path.read_text(encoding="utf-8-sig"), support_rel, errors)

    root_resolved = root.resolve()
    for path in files:
        relative = path.relative_to(root).as_posix()
        if not path.is_file():
            errors.append(f"{relative}: missing manual")
            continue
        text = path.read_text(encoding="utf-8-sig")
        text_no_fences, _ = strip_code_fences(text)
        for target in iter_local_link_targets(text_no_fences):
            link_count += 1
            destination = (path.parent / target).resolve()
            if not destination.is_relative_to(root_resolved):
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
        "skills": len(skills),
        "names": sorted(names),
        "legacy_skills": len(legacy_skill_names),
        "legacy_skill_names": sorted(legacy_skill_names),
        "practical_sop_skills": len(practical_sop_skill_names),
        "practical_sop_skill_names": sorted(practical_sop_skill_names),
        "manual_files": len(files),
        "local_links": link_count,
        "errors": errors,
        "limits": (
            "Validates flat single-line YAML frontmatter subset, code-fence-aware structure, "
            "standalone skill-folder links, reachable non-empty support Markdown, retired-boilerplate absence, "
            "hash-pinned legacy-v1 parity, repository local links, and dummy fixture JSON only. "
            "Does NOT validate full YAML 1.2, semantic completeness, meaningful recovery, English readability, "
            "source fidelity, official-link provenance or external URL liveness, git PR manifest-shrink policy, "
            "or installation/runtime behavior in any AI client; all practical_sop_skills require independent "
            "rubric review and observed scenario receipts."
        ),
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
