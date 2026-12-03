"""Exercise the public library checker against disposable authoring fixtures."""
from pathlib import Path
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("library_check", ROOT / "scripts/check_library.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

RECOVERY = """## Prerequisite recovery

Inspect supplied evidence before choosing a supported client capability. Return a specific missing-input request.

- **Minimum input:** A supplied page and its purpose for static review.
- **Optional upgrades:** Rendered evidence for browser-specific checks.
- **Without a connector:** Ask the user to upload HTML; see [Search Console](https://search.google.com/search-console).
- **Access or quota failure:** Preserve the denial or quota state and continue only with supplied evidence.
- **Resume with:** Upload the page, capture date and requested checks; keep unavailable checks incomplete.
"""


def skill(name, recovery=RECOVERY):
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


class RecoveryContractTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for path in ("README.md", "THIRD_PARTY_NOTICES.md", "docs/prerequisite-recovery.md", "docs/appendix-skill-authoring.md"):
            dest = self.root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text("# Fixture manual\n", encoding="utf-8")
        self.put("page-review")

    def put(self, name, recovery=RECOVERY):
        path = self.root / "skills" / name / "SKILL.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(skill(name, recovery), encoding="utf-8")

    def errors(self):
        return MODULE.check(self.root)["errors"]

    def test_complete_portable_skill_passes(self):
        self.assertEqual(self.errors(), [])

    def test_future_skill_without_recovery_is_rejected_without_registry_update(self):
        self.put("new-capability", "")
        self.assertTrue(any("new-capability/SKILL.md" in e and "Prerequisite recovery" in e for e in self.errors()))

    def test_each_missing_or_empty_recovery_field_is_rejected(self):
        for label in ("Minimum input", "Optional upgrades", "Without a connector", "Access or quota failure", "Resume with"):
            for empty in (False, True):
                with self.subTest(label=label, empty=empty):
                    lines = RECOVERY.splitlines()
                    altered = "\n".join((f"- **{label}:**" if empty else "") if line.startswith(f"- **{label}:**") else line for line in lines)
                    self.put("page-review", altered)
                    self.assertTrue(any(label in e for e in self.errors()))

    def test_recovery_requires_https_guidance_link(self):
        self.put("page-review", RECOVERY.replace("https://search.google.com/search-console", "http://search.google.com/search-console"))
        self.assertTrue(any("HTTPS" in e for e in self.errors()))

    def test_recovery_after_procedure_is_rejected(self):
        self.put("page-review", "")
        path = self.root / "skills/page-review/SKILL.md"
        with path.open("a", encoding="utf-8") as handle:
            handle.write("\n" + RECOVERY)
        self.assertTrue(any("before" in e and "procedure" in e for e in self.errors()))

    def test_procedure_inside_recovery_is_rejected(self):
        for marker in ("## Prerequisite recovery", "- **Optional upgrades:** Rendered evidence for browser-specific checks."):
            with self.subTest(marker=marker):
                self.put("page-review", RECOVERY.replace(marker, marker + "\n1. Perform the operation before recovery is complete.\n"))
                self.assertTrue(any("before" in e and "procedure" in e for e in self.errors()))

    def test_cli_fails_for_unprepared_future_skill(self):
        self.put("future-skill", "")
        result = subprocess.run([sys.executable, str(ROOT / "scripts/check_library.py"), "--root", str(self.root)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertTrue(any("future-skill" in e for e in json.loads(result.stdout)["errors"]))


if __name__ == "__main__":
    unittest.main()
