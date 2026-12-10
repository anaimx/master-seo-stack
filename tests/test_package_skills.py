"""Exercise local packaging through its CLI, without installing skills in a client."""
from __future__ import annotations

import json
import hashlib
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/package_skills.py"
CATALOG = json.loads((ROOT / "scripts/skill_profiles.json").read_text(encoding="utf-8"))
RESEARCH = {name for name, row in CATALOG["skills"].items() if row["profile"] == "research"}
OPERATIONAL = set(CATALOG["skills"]) - RESEARCH


class PackagingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.parent = Path(self.temp.name)

    def run_cli(self, *args, input_text=None, script=SCRIPT):
        return subprocess.run(
            [sys.executable, str(script), *map(str, args)], input=input_text,
            capture_output=True, text=True, timeout=15,
        )

    def package(self, profile):
        dest = self.parent / profile
        result = self.run_cli("--profile", profile, "--destination", dest)
        self.assertEqual(result.returncode, 0, result.stderr)
        manifest = json.loads((dest / "package-manifest.json").read_text(encoding="utf-8"))
        return dest, manifest

    def test_documented_operational_commands_with_explicit_temporary_destination(self):
        for index, document in enumerate((ROOT / "README.md", ROOT / "docs/installation-profiles.md")):
            with self.subTest(document=document.name):
                command = next(line for line in document.read_text(encoding="utf-8").splitlines()
                               if line.startswith("python scripts/package_skills.py --profile operational "))
                args = shlex.split(command)
                destination_index = args.index("--destination") + 1
                # Substitute only the documented example destination, as instructed to the reader.
                dest = self.parent / f"documented-{index}"
                args[destination_index] = str(dest)
                result = self.run_cli(*args[2:])
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual({p.name for p in (dest / "skills").iterdir()}, OPERATIONAL)
                self.assertFalse({p.name for p in (dest / "skills").iterdir()} & RESEARCH)

    def test_profile_selection_physically_excludes_other_set(self):
        observed = {}
        for profile, expected in (("operational", OPERATIONAL), ("research", RESEARCH), ("both", OPERATIONAL | RESEARCH)):
            with self.subTest(profile=profile):
                dest, manifest = self.package(profile)
                observed[profile] = {p.name for p in (dest / "skills").iterdir()}
                self.assertEqual(observed[profile], expected)
                self.assertEqual(set(manifest["skills"]), expected)
                for name in expected:
                    self.assertTrue((dest / "skills" / name / "SKILL.md").is_file())
                self.assertEqual((dest / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())
                self.assertEqual((dest / "THIRD_PARTY_NOTICES.md").read_bytes(), (ROOT / "THIRD_PARTY_NOTICES.md").read_bytes())
        self.assertFalse(observed["operational"] & RESEARCH)
        self.assertEqual(observed["both"], observed["operational"] | observed["research"])
        self.assertEqual(len(OPERATIONAL | RESEARCH), 47)

    def test_supporting_files_and_legacy_dependencies_are_self_contained(self):
        dest, manifest = self.package("operational")
        publishing = dest / "skills/seo-publishing"
        dependency = publishing / "references/package-dependencies/image-seo/references/approved-media-handoff.md"
        self.assertEqual(dependency.read_bytes(), (ROOT / "skills/image-seo/references/approved-media-handoff.md").read_bytes())
        self.assertIn("references/package-dependencies/image-seo/", (publishing / "SKILL.md").read_text(encoding="utf-8"))
        release = dest / "skills/seo-release-checks"
        self.assertTrue((release / "references/package-dependencies/content-brief/references/automotive-calculations.md").is_file())
        source = ROOT / "skills/content-brief/references"
        for path in source.rglob("*"):
            if path.is_file():
                self.assertEqual(path.read_bytes(), (dest / "skills/content-brief/references" / path.relative_to(source)).read_bytes())
        brief = manifest["skills"]["content-brief"]
        self.assertEqual(brief["maturity"], "offline-pilot-accepted")
        self.assertEqual(brief["accepted_skill_raw_sha256"], "9ce361f7199b44d9faf88ea40e2be034be8e56e92da2c68723e7ce35217d4cde")
        packaged = dest / "skills/content-brief/SKILL.md"
        self.assertEqual(packaged.read_bytes(), (ROOT / "skills/content-brief/SKILL.md").read_bytes())
        canonical = packaged.read_text(encoding="utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
        self.assertEqual(hashlib.sha256(canonical.encode("utf-8")).hexdigest(), "fcb4f922ae1bf8db7911c78a14eb5ded512922bce49d6d477539a7658db20ef4")
        self.assertTrue(manifest["relocated_references"])

    def test_interactive_selection_accepts_each_choice(self):
        for choice, profile, expected in (("1", "operational", OPERATIONAL), ("Research", "research", RESEARCH), ("3", "both", OPERATIONAL | RESEARCH)):
            with self.subTest(choice=choice):
                dest = self.parent / profile
                result = self.run_cli("--interactive", "--destination", dest, input_text=choice + "\n")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("Operational", result.stdout)
                self.assertIn("Research", result.stdout)
                self.assertIn("Both", result.stdout)
                self.assertEqual({p.name for p in (dest / "skills").iterdir()}, expected)

    def test_invalid_or_missing_selection_never_creates_output(self):
        for flags, input_text in (([], ""), (["--interactive"], "bad\n"), (["--interactive"], ""), (["--profile", "unknown"], None)):
            with self.subTest(flags=flags, input_text=input_text):
                dest = self.parent / "absent"
                result = self.run_cli(*flags, "--destination", dest, input_text=input_text)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(dest.exists())

    def test_existing_destination_preserves_existing_content(self):
        for existing in ("directory", "file"):
            with self.subTest(existing=existing):
                dest = self.parent / existing
                if existing == "directory":
                    dest.mkdir()
                    sentinel = dest / "sentinel"
                else:
                    sentinel = dest
                sentinel.write_text("keep", encoding="utf-8")
                result = self.run_cli("--profile", "both", "--destination", dest)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(sentinel.read_text(encoding="utf-8"), "keep")

    def test_unsafe_destination_paths_are_rejected(self):
        for dest in (ROOT / "package-output", ROOT.parent, self.parent / ".." / "escape",
                     self.parent / ".agents/skills/output", self.parent / ".claude/output",
                     self.parent / "skills/output", self.parent / "missing/output"):
            with self.subTest(destination=dest):
                result = self.run_cli("--profile", "operational", "--destination", dest)
                self.assertNotEqual(result.returncode, 0)

    def fixture_repo(self):
        repo = self.parent / "fixture"
        (repo / "scripts").mkdir(parents=True)
        shutil.copy2(SCRIPT, repo / "scripts/package_skills.py")
        for name in ("LICENSE", "THIRD_PARTY_NOTICES.md"):
            shutil.copy2(ROOT / name, repo / name)
        shutil.copytree(ROOT / "skills", repo / "skills")
        shutil.copy2(ROOT / "scripts/skill_profiles.json", repo / "scripts/skill_profiles.json")
        return repo

    def test_code_examples_are_not_dependencies(self):
        repo = self.fixture_repo()
        source = repo / "skills/business-context/SKILL.md"
        with source.open("a", encoding="utf-8") as handle:
            handle.write("\n`[label](url)`\n\n```markdown\n[label](missing.md)\n```\n")
        dest = self.parent / "examples-package"
        result = self.run_cli("--profile", "both", "--destination", dest, script=repo / "scripts/package_skills.py")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(source.read_bytes(), (dest / "skills/business-context/SKILL.md").read_bytes())

    def test_hostile_catalog_and_research_dependency_fail_without_output(self):
        repo = self.fixture_repo()
        catalog_path = repo / "scripts/skill_profiles.json"
        for attack in ("traversal", "research-dependency"):
            with self.subTest(attack=attack):
                data = json.loads(json.dumps(CATALOG))
                if attack == "traversal":
                    data["skills"]["../escape"] = data["skills"].pop("business-context")
                else:
                    data["skills"]["image-seo"]["profile"] = "research"
                catalog_path.write_text(json.dumps(data), encoding="utf-8")
                dest = self.parent / "rejected"
                result = self.run_cli("--profile", "operational", "--destination", dest, script=repo / "scripts/package_skills.py")
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(dest.exists())

    def test_symlink_sources_and_destination_ancestors_are_rejected(self):
        repo = self.fixture_repo()
        target = self.parent / "target"
        target.mkdir()
        link = self.parent / "linked"
        try:
            link.symlink_to(target, target_is_directory=True)
        except OSError:
            self.skipTest("Host cannot create symlinks; Windows junction rejection is tested separately")
        result = self.run_cli("--profile", "both", "--destination", link / "out")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((target / "out").exists())
        (repo / "skills/business-context/references/hostile.md").parent.mkdir(exist_ok=True)
        (repo / "skills/business-context/references/hostile.md").symlink_to(ROOT / "LICENSE")
        result = self.run_cli("--profile", "both", "--destination", self.parent / "out", script=repo / "scripts/package_skills.py")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.parent / "out").exists())

    @unittest.skipUnless(sys.platform == "win32", "Windows reparse-point check")
    def test_windows_junction_destination_is_rejected(self):
        target = self.parent / "target"
        target.mkdir()
        link = self.parent / "junction"
        made = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], capture_output=True, text=True)
        self.assertEqual(made.returncode, 0, made.stderr)
        result = self.run_cli("--profile", "both", "--destination", link / "out")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((target / "out").exists())
        link.rmdir()


if __name__ == "__main__":
    unittest.main()
