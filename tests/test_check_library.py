"""Exercise the public library checker against disposable authoring fixtures and the real repo."""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("library_check", ROOT / "scripts/check_library.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

LEGACY_BOILERPLATE = (
    "Check supplied evidence and the tools this client actually exposes first. "
    "Minimum input lets you start the limited deliverable named below. "
    "Other Required inputs still apply to conclusions or operations that depend on them. "
    "Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. "
    "Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, "
    "Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. "
    "For each gap, name what is missing, what it blocks and why, and the easiest next action. "
    "Give exact export or upload steps when known and exactly what to paste or upload to resume. "
    "When public setup or export instructions apply, include the relevant official link from this section or current official docs. "
    "For private facts, ask the owner for the specific shareable evidence instead. "
    "Never invent tools or data, request keys in chat, or default to buying API access. "
    "Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work."
)

LEGACY_RECOVERY = """## Prerequisite recovery

Inspect supplied evidence before choosing a supported client capability. Return a specific missing-input request.

- **Minimum input:** A supplied page and its purpose for static review.
- **Optional upgrades:** Rendered evidence for browser-specific checks.
- **Without a connector:** Ask the user to upload HTML; see [Search Console](https://search.google.com/search-console).
- **Access or quota failure:** Preserve the denial or quota state and continue only with supplied evidence.
- **Resume with:** Upload the page, capture date and requested checks; keep unavailable checks incomplete.
"""


def lf_sha256(text: str) -> str:
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def legacy_skill_text(name: str, recovery: str = LEGACY_RECOVERY) -> str:
    return f"""---
name: {name}
description: Review a supplied page.
---
# Page review

## Required inputs
A supplied page and purpose.

{recovery}
## Procedure
1. Review the supplied evidence.

## Output
Findings with excerpts.

## Validation and missing data
Mark missing evidence unavailable.
"""


def practical_skill_text(
    name: str,
    description: str = "Audit a supplied article draft for clarity and factual gaps.",
    body: str | None = None,
) -> str:
    if body is None:
        body = """# Article clarity review

## Purpose
Review a supplied draft in plain English and highlight unclear sections, missing evidence, and concrete edits.

1. Read the supplied copy and target audience.
2. Flag unsupported claims and mark unchecked live items as NOT CHECKED.
3. Return a prioritized edit list with exact before-and-after suggestions.
"""
    return f"---\nname: {name}\ndescription: {description}\n---\n\n{body}"


class DisposableRepoTestCase(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for rel in (
            "README.md",
            "THIRD_PARTY_NOTICES.md",
            "docs/prerequisite-recovery.md",
            "docs/appendix-skill-authoring.md",
        ):
            dest = self.root / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text("# Fixture manual\n", encoding="utf-8")

    def write_file(self, rel: str, content: str, newline: str = "\n") -> Path:
        dest = self.root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("w", encoding="utf-8", newline=newline) as handle:
            handle.write(content)
        return dest

    def write_manifest(self, skills_map: dict[str, dict[str, str]]) -> Path:
        payload = {
            "baseline_commit": "9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7",
            "hash_algorithm": "sha256-lf-utf8",
            "note": "Disposable test legacy manifest.",
            "skills": dict(sorted(skills_map.items())),
        }
        return self.write_file("scripts/legacy_skills.json", json.dumps(payload, indent=2) + "\n")

    def pin_legacy_skill(
        self,
        name: str,
        skill_content: str,
        references: dict[str, str] | None = None,
        newline: str = "\n",
    ) -> dict[str, str]:
        self.write_file(f"skills/{name}/SKILL.md", skill_content, newline=newline)
        hashes = {"SKILL.md": lf_sha256(skill_content)}
        for ref_rel, ref_content in sorted((references or {}).items()):
            self.write_file(f"skills/{name}/{ref_rel}", ref_content, newline=newline)
            hashes[ref_rel] = lf_sha256(ref_content)
        return hashes

    def remove_skill(self, name: str) -> None:
        target = self.root / "skills" / name
        if target.exists():
            shutil.rmtree(target)

    def run_cli(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(ROOT / "scripts/check_library.py"), "--root", str(self.root)],
            capture_output=True,
            text=True,
        )


class LegacyMigrationContractTests(DisposableRepoTestCase):
    """Cases 1-5: legacy-v1 parity, hash-bound anti-bypass, CRLF/LF equivalence, and manifest integrity."""

    def test_01_legacy_v1_parity_valid_and_violations(self):
        hashes = self.pin_legacy_skill("page-review", legacy_skill_text("page-review"))
        self.write_manifest({"page-review": hashes})
        self.assertEqual(MODULE.check(self.root)["errors"], [])

        for label in (
            "Minimum input",
            "Optional upgrades",
            "Without a connector",
            "Access or quota failure",
            "Resume with",
        ):
            for empty in (False, True):
                with self.subTest(label=label, empty=empty):
                    lines = LEGACY_RECOVERY.splitlines()
                    altered = "\n".join(
                        (f"- **{label}:**" if empty else "")
                        if line.startswith(f"- **{label}:**")
                        else line
                        for line in lines
                    )
                    content = legacy_skill_text("page-review", altered)
                    self.write_manifest({"page-review": self.pin_legacy_skill("page-review", content)})
                    errors = MODULE.check(self.root)["errors"]
                    self.assertTrue(any(label in e for e in errors), errors)

        with self.subTest(case="missing_https_link"):
            no_https = LEGACY_RECOVERY.replace(
                "https://search.google.com/search-console",
                "http://search.google.com/search-console",
            )
            content = legacy_skill_text("page-review", no_https)
            self.write_manifest({"page-review": self.pin_legacy_skill("page-review", content)})
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("HTTPS" in e for e in errors), errors)

        with self.subTest(case="recovery_after_procedure"):
            content = legacy_skill_text("page-review", "") + "\n" + LEGACY_RECOVERY
            self.write_manifest({"page-review": self.pin_legacy_skill("page-review", content)})
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("before" in e and "procedure" in e for e in errors), errors)

        with self.subTest(case="procedure_inside_recovery"):
            for marker in (
                "## Prerequisite recovery",
                "- **Optional upgrades:** Rendered evidence for browser-specific checks.",
            ):
                with self.subTest(marker=marker):
                    altered = LEGACY_RECOVERY.replace(
                        marker, marker + "\n1. Perform the operation before recovery is complete.\n"
                    )
                    content = legacy_skill_text("page-review", altered)
                    self.write_manifest({"page-review": self.pin_legacy_skill("page-review", content)})
                    errors = MODULE.check(self.root)["errors"]
                    self.assertTrue(any("before" in e and "procedure" in e for e in errors), errors)

    def test_02_legacy_skill_md_modification_fails_closed_api_and_cli(self):
        original = legacy_skill_text("page-review")
        hashes = self.pin_legacy_skill("page-review", original)
        self.write_manifest({"page-review": hashes})
        self.assertEqual(MODULE.check(self.root)["errors"], [])

        # Modify 1 character in SKILL.md without migrating or removing manifest entry.
        self.write_file("skills/page-review/SKILL.md", original.replace("Findings with excerpts.", "Findings with excerpt!"))
        errors = MODULE.check(self.root)["errors"]
        self.assertTrue(any("page-review" in e and "legacy_skills.json" in e for e in errors), errors)

        proc = self.run_cli()
        self.assertEqual(proc.returncode, 1)
        payload = json.loads(proc.stdout)
        self.assertTrue(any("page-review" in e and "legacy_skills.json" in e for e in payload["errors"]))

    def test_03_legacy_reference_modification_or_unpinned_addition_fails_closed(self):
        original = legacy_skill_text("page-review")
        ref_content = "# Detail\n\nCheck canonical tags.\n"
        hashes = self.pin_legacy_skill("page-review", original, {"references/detail.md": ref_content})
        self.write_manifest({"page-review": hashes})
        self.assertEqual(MODULE.check(self.root)["errors"], [])

        with self.subTest(case="modified_pinned_reference"):
            self.write_file("skills/page-review/references/detail.md", ref_content + "Extra line.\n")
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("references/detail.md" in e and "legacy_skills.json" in e for e in errors), errors)

        with self.subTest(case="added_unpinned_reference"):
            self.write_file("skills/page-review/references/detail.md", ref_content)
            self.write_file("skills/page-review/references/extra.md", "# Unpinned\n\nSneaky rule.\n")
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("references/extra.md" in e and "legacy_skills.json" in e for e in errors), errors)
            (self.root / "skills/page-review/references/extra.md").unlink()

        with self.subTest(case="added_unpinned_sibling_md_outside_references"):
            try:
                self.write_file("skills/page-review/extra.md", "# Unpinned sibling\n\nOutside references.\n")
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("page-review/extra.md" in e and "legacy_skills.json" in e for e in errors), errors)
            finally:
                extra = self.root / "skills/page-review/extra.md"
                if extra.exists():
                    extra.unlink()

        with self.subTest(case="added_unpinned_nested_md_outside_references"):
            try:
                self.write_file("skills/page-review/guides/extra.md", "# Unpinned nested\n\nOutside references.\n")
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(
                    any("page-review/guides/extra.md" in e and "legacy_skills.json" in e for e in errors),
                    errors,
                )
            finally:
                shutil.rmtree(self.root / "skills/page-review/guides", ignore_errors=True)

        with self.subTest(case="pinned_support_md_outside_references_passes_and_edit_fails_closed"):
            mech_content = "# Mechanics\n\nPinned legacy support doc.\n"
            try:
                pinned = self.pin_legacy_skill(
                    "page-review",
                    original,
                    {"references/detail.md": ref_content, "SKILL-MECHANICS.md": mech_content},
                )
                self.write_manifest({"page-review": pinned})
                self.assertEqual(MODULE.check(self.root)["errors"], [])

                self.write_file("skills/page-review/SKILL-MECHANICS.md", mech_content + "Modified.\n")
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(
                    any("page-review/SKILL-MECHANICS.md" in e and "legacy_skills.json" in e for e in errors),
                    errors,
                )
            finally:
                mech = self.root / "skills/page-review/SKILL-MECHANICS.md"
                if mech.exists():
                    mech.unlink()
                self.write_manifest({"page-review": hashes})

    def test_04_cross_platform_crlf_lf_hash_equivalence(self):
        original = legacy_skill_text("page-review")
        ref_content = "# Notes\n\nLine one.\nLine two.\n"
        hashes = self.pin_legacy_skill("page-review", original, {"references/notes.md": ref_content}, newline="\n")
        self.write_manifest({"page-review": hashes})
        self.assertEqual(MODULE.check(self.root)["errors"], [])

        # Rewrite exact same files with Windows CRLF endings while keeping the exact same manifest hashes.
        self.write_file("skills/page-review/SKILL.md", original, newline="\r\n")
        self.write_file("skills/page-review/references/notes.md", ref_content, newline="\r\n")
        self.assertEqual(MODULE.check(self.root)["errors"], [])

    def test_05_manifest_integrity_failures(self):
        self.write_file("skills/page-review/SKILL.md", legacy_skill_text("page-review"))

        with self.subTest(case="stale_entry"):
            self.write_manifest({"ghost-skill": {"SKILL.md": "a" * 64}})
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("ghost-skill" in e for e in errors), errors)

        with self.subTest(case="malformed_hash"):
            self.write_manifest({"page-review": {"SKILL.md": "not-a-valid-sha256"}})
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("sha" in e.lower() or "hash" in e.lower() for e in errors), errors)

        with self.subTest(case="invalid_json"):
            self.write_file("scripts/legacy_skills.json", "{not valid json")
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("legacy_skills.json" in e for e in errors), errors)

        with self.subTest(case="unsorted_keys"):
            self.write_file("skills/a-skill/SKILL.md", legacy_skill_text("a-skill"))
            raw = json.dumps(
                {
                    "baseline_commit": "9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7",
                    "hash_algorithm": "sha256-lf-utf8",
                    "skills": {
                        "page-review": {"SKILL.md": lf_sha256(legacy_skill_text("page-review"))},
                        "a-skill": {"SKILL.md": lf_sha256(legacy_skill_text("a-skill"))},
                    },
                },
                indent=2,
            )
            self.write_file("scripts/legacy_skills.json", raw + "\n")
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("sorted" in e.lower() for e in errors), errors)


class PracticalSopContractTests(DisposableRepoTestCase):
    """Cases 6-15: practical-sop fallback, flexibility, fences, boilerplate, packaging, frontmatter, protocol hygiene."""

    def test_06_absent_or_empty_manifest_routes_strictly_to_practical_sop(self):
        valid_body = practical_skill_text("clean-sop")
        invalid_body = practical_skill_text("broken-sop", body="# Broken\n\nNo numbered steps here.\n")

        for mode in ("absent", "empty"):
            with self.subTest(mode=mode):
                manifest = self.root / "scripts/legacy_skills.json"
                if manifest.exists():
                    manifest.unlink()
                if mode == "empty":
                    self.write_manifest({})

                self.write_file("skills/clean-sop/SKILL.md", valid_body)
                broken_path = self.root / "skills/broken-sop/SKILL.md"
                if broken_path.exists():
                    broken_path.unlink()
                result = MODULE.check(self.root)
                self.assertEqual(result["errors"], [])
                self.assertEqual(result["legacy_skills"], 0)
                self.assertEqual(result["practical_sop_skills"], 1)

                self.write_file("skills/broken-sop/SKILL.md", invalid_body)
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("broken-sop/SKILL.md" in e and "ordered" in e.lower() for e in errors), errors)
                self.remove_skill("broken-sop")

                self.write_file(
                    "skills/no-title-sop/SKILL.md",
                    practical_skill_text("no-title-sop", body="## Purpose\n\n1. Step without top-level title.\n"),
                )
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("no-title-sop/SKILL.md" in e and "title" in e.lower() for e in errors), errors)
                self.remove_skill("no-title-sop")

    def test_07_flexible_practical_sop_passes_without_rigid_layout_or_magic_keywords(self):
        # Directly # Title -> ## Purpose (no pre-## lead), only 1 ## heading, no Prerequisite recovery,
        # no 5 fixed labels, no HTTPS link, no magic words like "quota" or "resume with",
        # plus transitive conditional reference chain SKILL.md -> references/a.md -> references/b.md.
        body = """# Local copy check

## Purpose
Help an editor spot unclear phrasing in a pasted draft.

1. Read the pasted text and audience note.
2. If the draft includes legal disclaimers, read [disclaimer rules](references/a.md).
3. Return clear rewrite options and list anything you could not verify.
"""
        self.write_file("skills/local-copy/SKILL.md", practical_skill_text("local-copy", body=body))
        self.write_file(
            "skills/local-copy/references/a.md",
            "# Disclaimer rules\n\nFor regional notes, read [regional exceptions](b.md).\n",
        )
        self.write_file(
            "skills/local-copy/references/b.md",
            "# Regional exceptions\n\nKeep approved regulatory wording verbatim.\n",
        )
        result = MODULE.check(self.root)
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["practical_sop_skills"], 1)

    def test_08_unknown_future_skill_auto_discovered_and_fails_api_and_cli(self):
        hashes = self.pin_legacy_skill("page-review", legacy_skill_text("page-review"))
        self.write_manifest({"page-review": hashes})

        # Add brand-new skill folder without touching scripts/legacy_skills.json.
        self.write_file(
            "skills/future-skill/SKILL.md",
            practical_skill_text("future-skill", body="# Future skill\n\nJust prose with a [broken](references/missing.md) link.\n"),
        )
        errors = MODULE.check(self.root)["errors"]
        self.assertTrue(any("future-skill/SKILL.md" in e for e in errors), errors)

        proc = self.run_cli()
        self.assertEqual(proc.returncode, 1)
        payload = json.loads(proc.stdout)
        self.assertTrue(any("future-skill/SKILL.md" in e for e in payload["errors"]))

    def test_09_code_fence_awareness(self):
        with self.subTest(case="ordered_list_only_in_backtick_fence"):
            body = "# Fenced steps\n\n```markdown\n1. Example step inside fence\n```\n"
            self.write_file("skills/fence-a/SKILL.md", practical_skill_text("fence-a", body=body))
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("fence-a/SKILL.md" in e and "ordered" in e.lower() for e in errors), errors)
            (self.root / "skills/fence-a/SKILL.md").unlink()

        with self.subTest(case="ordered_list_only_in_tilde_fence"):
            body = "# Tilde fenced steps\n\n~~~\n1. Example step inside tilde fence\n~~~\n"
            self.write_file("skills/fence-b/SKILL.md", practical_skill_text("fence-b", body=body))
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("fence-b/SKILL.md" in e and "ordered" in e.lower() for e in errors), errors)
            (self.root / "skills/fence-b/SKILL.md").unlink()

        with self.subTest(case="http_link_in_fence_and_inline_backticks_pass"):
            body = (
                "# Redirect check\n\n"
                "1. Verify whether `http://example.com` redirects cleanly to HTTPS.\n\n"
                "```markdown\n[guide](http://example.com)\n```\n"
            )
            self.write_file("skills/fence-ok/SKILL.md", practical_skill_text("fence-ok", body=body))
            self.assertEqual(MODULE.check(self.root)["errors"], [])
            (self.root / "skills/fence-ok/SKILL.md").unlink()

        with self.subTest(case="unclosed_code_fence_fails"):
            try:
                body = "# Unclosed fence\n\n1. Read the supplied text.\n\n```text\nNever closed\n"
                self.write_file("skills/fence-unclosed/SKILL.md", practical_skill_text("fence-unclosed", body=body))
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("fence-unclosed/SKILL.md" in e and "fence" in e.lower() for e in errors), errors)
            finally:
                self.remove_skill("fence-unclosed")

        with self.subTest(case="valid_4space_list_fence_with_illustrative_http_and_broken_link_passes"):
            try:
                body = (
                    "# Redirect review\n\n"
                    "1. Flag legacy links matching this example:\n\n"
                    "    ```markdown\n"
                    "    [old](http://example.com/old)\n"
                    "    [missing](references/not-real.md)\n"
                    "    ```\n\n"
                    "2. Confirm every live replacement uses HTTPS.\n"
                )
                self.write_file("skills/list-fence-ok/SKILL.md", practical_skill_text("list-fence-ok", body=body))
                self.assertEqual(MODULE.check(self.root)["errors"], [])
            finally:
                self.remove_skill("list-fence-ok")

        with self.subTest(case="outside_fence_http_and_broken_link_after_list_fence_fail"):
            try:
                body = (
                    "# Redirect review\n\n"
                    "1. Illustrative block:\n\n"
                    "    ```markdown\n"
                    "    [example](http://example.com/inside)\n"
                    "    ```\n\n"
                    "2. Real bad [http](http://example.com/outside) and [broken](references/missing.md).\n"
                )
                self.write_file("skills/list-fence-bad/SKILL.md", practical_skill_text("list-fence-bad", body=body))
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("list-fence-bad/SKILL.md" in e and "http://" in e.lower() for e in errors), errors)
                self.assertTrue(
                    any("list-fence-bad/SKILL.md" in e and "missing link target" in e.lower() for e in errors),
                    errors,
                )
            finally:
                self.remove_skill("list-fence-bad")

        with self.subTest(case="longer_fence_delimiter_preserves_nested_example_and_outside_prose"):
            try:
                valid_body = (
                    "# Nested fence example\n\n"
                    "1. Use a 4-backtick outer fence:\n\n"
                    "    ````markdown\n"
                    "    ```text\n"
                    "    [inside](http://example.com/nested)\n"
                    "    ```\n"
                    "    ````\n\n"
                    "2. Check the live output.\n"
                )
                self.write_file("skills/fence-longer/SKILL.md", practical_skill_text("fence-longer", body=valid_body))
                self.assertEqual(MODULE.check(self.root)["errors"], [])

                invalid_body = valid_body + "3. Bad outside link [leak](http://example.com/leak).\n"
                self.write_file("skills/fence-longer/SKILL.md", practical_skill_text("fence-longer", body=invalid_body))
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("fence-longer/SKILL.md" in e and "http://" in e.lower() for e in errors), errors)
            finally:
                self.remove_skill("fence-longer")

        with self.subTest(case="outer_fence_ignores_more_indented_inner_fence_and_preserves_prose"):
            try:
                body = (
                    "# Outer fence\n\n"
                    "1. Review the nested block:\n\n"
                    "```markdown\n"
                    "1. Inner step:\n"
                    "    ```text\n"
                    "    [inside](http://example.com/inner)\n"
                    "    ```\n"
                    "```\n\n"
                    "2. Real outside [bad](http://example.com/after).\n"
                )
                self.write_file("skills/fence-outer/SKILL.md", practical_skill_text("fence-outer", body=body))
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("fence-outer/SKILL.md" in e and "http://" in e.lower() for e in errors), errors)
                self.assertFalse(any("unclosed" in e.lower() for e in errors), errors)
            finally:
                self.remove_skill("fence-outer")

        with self.subTest(case="non_list_indented_fence_line_does_not_strip_real_prose"):
            try:
                body = (
                    "# Literal indented fence\n\n"
                    "Indented code example outside any list:\n\n"
                    "    ```markdown\n\n"
                    "1. Real step with [bad](http://example.com/real).\n"
                )
                self.write_file("skills/fence-nonlist/SKILL.md", practical_skill_text("fence-nonlist", body=body))
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("fence-nonlist/SKILL.md" in e and "http://" in e.lower() for e in errors), errors)
                self.assertFalse(any("unclosed" in e.lower() for e in errors), errors)
            finally:
                self.remove_skill("fence-nonlist")

        with self.subTest(case="unclosed_4space_list_fence_fails"):
            try:
                body = (
                    "# Unclosed list fence\n\n"
                    "1. Show example:\n\n"
                    "    ```markdown\n"
                    "    never closed\n"
                )
                self.write_file("skills/list-fence-unclosed/SKILL.md", practical_skill_text("list-fence-unclosed", body=body))
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(
                    any("list-fence-unclosed/SKILL.md" in e and "fence" in e.lower() for e in errors),
                    errors,
                )
            finally:
                self.remove_skill("list-fence-unclosed")

    def test_10_retired_boilerplate_rejected_even_with_altered_whitespace(self):
        wrapped = LEGACY_BOILERPLATE.replace(". ", ".\n   ")
        try:
            body = f"# Practical skill\n\n{wrapped}\n\n1. Do the review.\n"
            self.write_file("skills/stale-wall/SKILL.md", practical_skill_text("stale-wall", body=body))
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("stale-wall/SKILL.md" in e and "boilerplate" in e.lower() for e in errors), errors)
        finally:
            self.remove_skill("stale-wall")

        with self.subTest(case="retired_boilerplate_in_reference_md"):
            try:
                self.write_file(
                    "skills/ref-boiler/SKILL.md",
                    practical_skill_text("ref-boiler", body="# Skill\n\n1. Read [detail](references/detail.md).\n"),
                )
                self.write_file("skills/ref-boiler/references/detail.md", f"# Detail\n\n{wrapped}\n")
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(
                    any("ref-boiler/references/detail.md" in e and "boilerplate" in e.lower() for e in errors),
                    errors,
                )
            finally:
                self.remove_skill("ref-boiler")

        with self.subTest(case="retired_boilerplate_in_sibling_support_md"):
            try:
                self.write_file(
                    "skills/mech-boiler/SKILL.md",
                    practical_skill_text("mech-boiler", body="# Skill\n\n1. Read [mechanics](SKILL-MECHANICS.md).\n"),
                )
                self.write_file("skills/mech-boiler/SKILL-MECHANICS.md", f"# Mechanics\n\n{wrapped}\n")
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(
                    any("mech-boiler/SKILL-MECHANICS.md" in e and "boilerplate" in e.lower() for e in errors),
                    errors,
                )
            finally:
                self.remove_skill("mech-boiler")

    def test_11_standalone_packaging_rejects_escaping_links(self):
        # Create valid target files in another skill and docs so link targets exist in repo root,
        # proving containment specifically rejects escaping skills/<name>/.
        self.write_file("skills/other-skill/SKILL.md", practical_skill_text("other-skill"))
        self.write_file("skills/other-skill/references/x.md", "# X\n\nDetail.\n")
        self.write_file("skills/other-skill/references/y.md", "# Y\n\nDetail.\n")
        # Link other-skill's own references so other-skill itself stays clean.
        self.write_file(
            "skills/other-skill/SKILL.md",
            practical_skill_text(
                "other-skill",
                body="# Other\n\n1. Use [x](references/x.md) and [y](references/y.md).\n",
            ),
        )

        with self.subTest(case="cross_skill_from_skill_md"):
            self.write_file(
                "skills/escape-a/SKILL.md",
                practical_skill_text("escape-a", body="# Escape A\n\n1. Read [x](../other-skill/references/x.md).\n"),
            )
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("escape-a/SKILL.md" in e and "escapes" in e.lower() for e in errors), errors)
            (self.root / "skills/escape-a/SKILL.md").unlink()

        with self.subTest(case="cross_skill_from_reference_md"):
            self.write_file(
                "skills/escape-b/SKILL.md",
                practical_skill_text("escape-b", body="# Escape B\n\n1. Read [detail](references/detail.md).\n"),
            )
            self.write_file(
                "skills/escape-b/references/detail.md",
                "# Detail\n\nSee [y](../../other-skill/references/y.md).\n",
            )
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("escape-b/references/detail.md" in e and "escapes" in e.lower() for e in errors), errors)
            (self.root / "skills/escape-b/references/detail.md").unlink()
            (self.root / "skills/escape-b/SKILL.md").unlink()

        with self.subTest(case="repo_root_doc_link"):
            try:
                self.write_file(
                    "skills/escape-c/SKILL.md",
                    practical_skill_text(
                        "escape-c",
                        body="# Escape C\n\n1. Read [recovery](../../docs/prerequisite-recovery.md).\n",
                    ),
                )
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("escape-c/SKILL.md" in e and "escapes" in e.lower() for e in errors), errors)
            finally:
                self.remove_skill("escape-c")

        with self.subTest(case="self_traversal_exiting_skill_dir_from_skill_md"):
            try:
                self.write_file(
                    "skills/self-escape/SKILL.md",
                    practical_skill_text(
                        "self-escape",
                        body="# Self escape\n\n1. Read [a](../self-escape/references/a.md).\n",
                    ),
                )
                self.write_file("skills/self-escape/references/a.md", "# A\n\nDetail.\n")
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("self-escape/SKILL.md" in e and "escapes" in e.lower() for e in errors), errors)
            finally:
                self.remove_skill("self-escape")

        with self.subTest(case="self_traversal_exiting_skill_dir_from_reference_md"):
            try:
                self.write_file(
                    "skills/self-escape-ref/SKILL.md",
                    practical_skill_text(
                        "self-escape-ref",
                        body="# Self escape ref\n\n1. Read [a](references/a.md).\n",
                    ),
                )
                self.write_file(
                    "skills/self-escape-ref/references/a.md",
                    "# A\n\nReturn to [top](../../self-escape-ref/SKILL.md).\n",
                )
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(
                    any("self-escape-ref/references/a.md" in e and "escapes" in e.lower() for e in errors),
                    errors,
                )
            finally:
                self.remove_skill("self-escape-ref")

        with self.subTest(case="valid_dotdot_staying_inside_skill_dir_passes"):
            try:
                self.write_file(
                    "skills/dotdot-ok/SKILL.md",
                    practical_skill_text(
                        "dotdot-ok",
                        body=(
                            "# Valid internal dotdot\n\n"
                            "1. Read [guide](references/subdir/guide.md) or [self](references/subdir/../../SKILL.md).\n"
                        ),
                    ),
                )
                self.write_file(
                    "skills/dotdot-ok/references/subdir/guide.md",
                    "# Guide\n\nBack to [overview](../../SKILL.md).\n",
                )
                self.assertEqual(MODULE.check(self.root)["errors"], [])
            finally:
                self.remove_skill("dotdot-ok")

    def test_12_standalone_packaging_rejects_orphan_and_empty_references(self):
        with self.subTest(case="orphan_reference"):
            self.write_file("skills/ref-orphan/SKILL.md", practical_skill_text("ref-orphan"))
            self.write_file("skills/ref-orphan/references/orphan.md", "# Unlinked\n\nNever referenced.\n")
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("ref-orphan/references/orphan.md" in e and "orphan" in e.lower() for e in errors), errors)
            (self.root / "skills/ref-orphan/references/orphan.md").unlink()
            (self.root / "skills/ref-orphan/SKILL.md").unlink()

        with self.subTest(case="empty_linked_reference"):
            try:
                self.write_file(
                    "skills/ref-empty/SKILL.md",
                    practical_skill_text("ref-empty", body="# Ref empty\n\n1. Read [empty](references/empty.md).\n"),
                )
                self.write_file("skills/ref-empty/references/empty.md", "   \n\t\n")
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("ref-empty/references/empty.md" in e and "empty" in e.lower() for e in errors), errors)
            finally:
                self.remove_skill("ref-empty")

        with self.subTest(case="legitimate_support_md_outside_references_passes"):
            try:
                self.write_file(
                    "skills/mech-ok/SKILL.md",
                    practical_skill_text("mech-ok", body="# Mech OK\n\n1. Follow [mechanics](SKILL-MECHANICS.md).\n"),
                )
                self.write_file(
                    "skills/mech-ok/SKILL-MECHANICS.md",
                    "# Mechanics\n\nSee [deep guide](guides/sub.md).\n",
                )
                self.write_file(
                    "skills/mech-ok/guides/sub.md",
                    "# Sub guide\n\nBack to [skill](../SKILL.md).\n",
                )
                self.assertEqual(MODULE.check(self.root)["errors"], [])
            finally:
                self.remove_skill("mech-ok")

        with self.subTest(case="orphan_sibling_md_outside_references_with_http_and_codename_fails"):
            try:
                self.write_file("skills/extra-sop/SKILL.md", practical_skill_text("extra-sop"))
                self.write_file(
                    "skills/extra-sop/notes.md",
                    "# Unlinked notes\n\nAsk pikachu at [bad](http://example.com/bad).\n",
                )
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("extra-sop/notes.md" in e and "orphan" in e.lower() for e in errors), errors)
                self.assertTrue(any("extra-sop/notes.md" in e and "http://" in e.lower() for e in errors), errors)
                self.assertTrue(any("extra-sop/notes.md" in e and "operational name" in e.lower() for e in errors), errors)
            finally:
                self.remove_skill("extra-sop")

        with self.subTest(case="linked_support_md_outside_references_enforces_empty_fence_http_portability_and_escape"):
            try:
                self.write_file(
                    "skills/mech-bad/SKILL.md",
                    practical_skill_text(
                        "mech-bad",
                        body="# Mech bad\n\n1. Read [mechanics](SKILL-MECHANICS.md) and [empty](EMPTY.md).\n",
                    ),
                )
                self.write_file("skills/mech-bad/EMPTY.md", "  \n")
                self.write_file(
                    "skills/mech-bad/SKILL-MECHANICS.md",
                    (
                        "# Mechanics\n\n"
                        "Use skill://internal and [bad](http://example.com) and [out](../other/SKILL.md).\n\n"
                        "```text\nUnclosed\n"
                    ),
                )
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("mech-bad/EMPTY.md" in e and "empty" in e.lower() for e in errors), errors)
                self.assertTrue(any("mech-bad/SKILL-MECHANICS.md" in e and "nonportable" in e.lower() for e in errors), errors)
                self.assertTrue(any("mech-bad/SKILL-MECHANICS.md" in e and "http://" in e.lower() for e in errors), errors)
                self.assertTrue(any("mech-bad/SKILL-MECHANICS.md" in e and "escapes" in e.lower() for e in errors), errors)
                self.assertTrue(any("mech-bad/SKILL-MECHANICS.md" in e and "fence" in e.lower() for e in errors), errors)
            finally:
                self.remove_skill("mech-bad")

    def test_13_portability_and_codename_hygiene_in_skill_and_references(self):
        bad_tokens = [
            "skill://page-seo-audit",
            "file:///tmp/secret.txt",
            r"C:\Users\alice\notes.md",
            ".omp/agent/skills/foo",
            "Ask raichu to check this.",
        ]
        for idx, token in enumerate(bad_tokens):
            with self.subTest(location="SKILL.md", token=token):
                name = f"port-skill-{idx}"
                self.write_file(
                    f"skills/{name}/SKILL.md",
                    practical_skill_text(name, body=f"# Test\n\n1. Inspect {token}\n"),
                )
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any(f"skills/{name}/SKILL.md" in e for e in errors), errors)
                (self.root / f"skills/{name}/SKILL.md").unlink()

            with self.subTest(location="references/detail.md", token=token):
                name = f"port-ref-{idx}"
                self.write_file(
                    f"skills/{name}/SKILL.md",
                    practical_skill_text(name, body="# Test\n\n1. Read [detail](references/detail.md).\n"),
                )
                self.write_file(f"skills/{name}/references/detail.md", f"# Detail\n\nSee {token}\n")
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any(f"skills/{name}/references/detail.md" in e for e in errors), errors)
                (self.root / f"skills/{name}/references/detail.md").unlink()
                (self.root / f"skills/{name}/SKILL.md").unlink()

    def test_14_flat_subset_frontmatter_validation(self):
        with self.subTest(case="unquoted_colon_space_fails"):
            try:
                self.write_file("skills/fm-colon/SKILL.md", practical_skill_text("fm-colon", description="Audit: static pages"))
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("fm-colon/SKILL.md" in e for e in errors), errors)
            finally:
                self.remove_skill("fm-colon")

        with self.subTest(case="quoted_colon_space_passes"):
            try:
                self.write_file("skills/fm-quoted/SKILL.md", practical_skill_text("fm-quoted", description='"Audit: static pages"'))
                self.assertEqual(MODULE.check(self.root)["errors"], [])
            finally:
                self.remove_skill("fm-quoted")

        for indicator_val in ("[a, b]", ">", "|", "{k: v}", "- item"):
            with self.subTest(case="unquoted_yaml_indicator_fails", val=indicator_val):
                try:
                    self.write_file("skills/fm-ind/SKILL.md", practical_skill_text("fm-ind", description=indicator_val))
                    errors = MODULE.check(self.root)["errors"]
                    self.assertTrue(any("fm-ind/SKILL.md" in e for e in errors), errors)
                finally:
                    self.remove_skill("fm-ind")

        with self.subTest(case="duplicate_key_fails"):
            try:
                raw = "---\nname: fm-dup\ndescription: First.\ndescription: Second.\n---\n# Title\n\n1. Step.\n"
                self.write_file("skills/fm-dup/SKILL.md", raw)
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("fm-dup/SKILL.md" in e and "duplicate" in e.lower() for e in errors), errors)
            finally:
                self.remove_skill("fm-dup")

        with self.subTest(case="malformed_line_fails"):
            try:
                raw = "---\nname: fm-bad\ndescription: Valid.\nnot a key value line\n---\n# Title\n\n1. Step.\n"
                self.write_file("skills/fm-bad/SKILL.md", raw)
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("fm-bad/SKILL.md" in e for e in errors), errors)
            finally:
                self.remove_skill("fm-bad")

        with self.subTest(case="name_mismatch_and_duplicate_name_fail"):
            try:
                self.write_file("skills/dup-a/SKILL.md", practical_skill_text("dup-a"))
                raw = "---\nname: dup-a\ndescription: Duplicate and mismatched.\n---\n# Title\n\n1. Step.\n"
                self.write_file("skills/dup-b/SKILL.md", raw)
                errors = MODULE.check(self.root)["errors"]
                self.assertTrue(any("dup-b/SKILL.md" in e and "match" in e.lower() for e in errors), errors)
                self.assertTrue(any("dup-b/SKILL.md" in e and "duplicate name" in e.lower() for e in errors), errors)
            finally:
                self.remove_skill("dup-a")
                self.remove_skill("dup-b")

        for bad_desc in (r'"Audit \"', r'"Audit \\\"'):
            with self.subTest(case="odd_trailing_backslash_escaping_closing_quote_fails", desc=bad_desc):
                try:
                    self.write_file("skills/fm-esc-bad/SKILL.md", practical_skill_text("fm-esc-bad", description=bad_desc))
                    errors = MODULE.check(self.root)["errors"]
                    self.assertTrue(
                        any("fm-esc-bad/SKILL.md" in e and "unterminated" in e.lower() for e in errors),
                        errors,
                    )
                finally:
                    self.remove_skill("fm-esc-bad")

        for good_desc in (r'"Audit \\"', r'"Audit \\\\"'):
            with self.subTest(case="even_trailing_backslash_before_closing_quote_passes", desc=good_desc):
                try:
                    self.write_file(
                        "skills/fm-esc-ok/SKILL.md",
                        practical_skill_text("fm-esc-ok", description=good_desc),
                    )
                    self.assertEqual(MODULE.check(self.root)["errors"], [])
                finally:
                    self.remove_skill("fm-esc-ok")

    def test_15_external_link_protocol_hygiene(self):
        with self.subTest(case="http_markdown_link_fails"):
            body = "# Link test\n\n1. Read [docs](http://example.com/guide) first.\n"
            self.write_file("skills/proto-http/SKILL.md", practical_skill_text("proto-http", body=body))
            errors = MODULE.check(self.root)["errors"]
            self.assertTrue(any("proto-http/SKILL.md" in e and "http://" in e.lower() for e in errors), errors)
            (self.root / "skills/proto-http/SKILL.md").unlink()

        with self.subTest(case="https_markdown_link_passes"):
            body = "# Link test\n\n1. Read [docs](https://example.com/guide) first.\n"
            self.write_file("skills/proto-https/SKILL.md", practical_skill_text("proto-https", body=body))
            self.assertEqual(MODULE.check(self.root)["errors"], [])


class RealRepositoryIntegrationTests(unittest.TestCase):
    """Case 16: Real repository smoke check and CLI output schema."""

    def test_16_real_repository_api_and_cli_schema(self):
        discovered_skills = sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md"))
        manifest_path = ROOT / "scripts/legacy_skills.json"
        if manifest_path.exists():
            manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
            expected_legacy = sorted(manifest["skills"].keys())
        else:
            expected_legacy = []
        expected_practical = sorted(set(discovered_skills) - set(expected_legacy))

        expected_manual_files = [ROOT / "README.md", ROOT / "THIRD_PARTY_NOTICES.md"]
        expected_manual_files += sorted((ROOT / "docs").rglob("*.md"))
        expected_manual_files += sorted((ROOT / "examples").rglob("*.md"))
        expected_manual_files += sorted((ROOT / "verification").rglob("*.md"))
        expected_manual_files += sorted((ROOT / "skills").rglob("*.md"))
        expected_manual_files += [
            p
            for p in (ROOT / "docs/prerequisite-recovery.md", ROOT / "docs/appendix-skill-authoring.md")
            if p not in expected_manual_files
        ]

        result = MODULE.check(ROOT)
        self.assertEqual(result["errors"], [])
        self.assertEqual(len(discovered_skills), 47)
        self.assertEqual(result["skills"], len(discovered_skills))
        self.assertEqual(result["names"], discovered_skills)
        self.assertTrue(set(expected_legacy).issubset(set(discovered_skills)))
        self.assertEqual(result["legacy_skills"], len(expected_legacy))
        self.assertEqual(result["legacy_skill_names"], expected_legacy)
        self.assertEqual(result["practical_sop_skills"], len(expected_practical))
        self.assertEqual(result["practical_sop_skill_names"], expected_practical)
        self.assertEqual(result["legacy_skills"] + result["practical_sop_skills"], result["skills"])
        self.assertEqual(result["manual_files"], len(expected_manual_files))
        self.assertGreaterEqual(result["local_links"], 349)

        limits = result["limits"].lower()
        for required_disclaimer in ("yaml", "semantic", "runtime"):
            self.assertIn(required_disclaimer, limits)

        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/check_library.py"), "--root", str(ROOT)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        cli_payload = json.loads(proc.stdout)
        self.assertEqual(cli_payload, result)


if __name__ == "__main__":
    unittest.main()
