import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class SkillSetupTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.home = self.root / "home"
        self.copilot = self.root / "copilot home"
        self.vault = self.root / "notes vault"
        self.vault.mkdir()
        (self.vault / "AGENTS.md").write_text("# Synthetic guidance\n")
        (self.vault / "assistant.md").write_text("# Synthetic index\n")
        self.checkout = self.root / "checkout"
        (self.checkout / "templates").mkdir(parents=True)
        shutil.copyfile(ROOT / "setup_skill.py", self.checkout / "setup_skill.py")
        self.template = self.checkout / "templates" / "SKILL.md"
        shutil.copyfile(ROOT / "templates" / "SKILL.md", self.template)
        self.skill = self.copilot / "skills" / "notes-agent" / "SKILL.md"
        self.link = self.home / ".claude" / "skills" / "notes-agent"

    def run_setup(self, *extra, success=True):
        result = subprocess.run(
            [
                sys.executable, str(self.checkout / "setup_skill.py"),
                "--vault", str(self.vault), "--index", "assistant.md", *extra,
            ],
            env={**os.environ, "HOME": str(self.home), "COPILOT_HOME": str(self.copilot)},
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0 if success else 1, result.stdout + result.stderr)
        return result

    def test_preview_render_and_unchanged_rerun(self):
        self.assertIn("Skill: create", self.run_setup().stdout)
        self.assertFalse(self.copilot.exists())
        self.assertFalse(self.home.exists())
        self.run_setup("--apply")
        rendered = self.skill.read_text()
        self.assertIn(f"Vault root: `{self.vault}`", rendered)
        self.assertIn(f"Assistant index: `{self.vault / 'assistant.md'}`", rendered)
        self.assertNotIn("<VAULT_ROOT>", rendered)
        self.assertIn("disable-model-invocation: true", rendered)
        self.assertIn("$ARGUMENTS", rendered)
        self.assertEqual(self.link.resolve(), self.skill.parent)
        self.assertIn(
            "Skill: unchanged; shared link: unchanged; setup state: unchanged",
            self.run_setup().stdout,
        )

    def test_managed_template_update_preserves_local_edit(self):
        self.run_setup("--apply")
        self.template.write_text(self.template.read_text() + "\nSynthetic template update.\n")
        self.assertIn("Skill: update", self.run_setup().stdout)
        self.run_setup("--apply")
        self.assertIn("Synthetic template update.", self.skill.read_text())
        self.skill.write_text(self.skill.read_text() + "\nLocal customization.\n")
        before = self.snapshot()
        self.template.write_text(self.template.read_text() + "\nAnother update.\n")
        self.assertIn("local changes", self.run_setup("--apply", success=False).stderr)
        self.assertEqual(self.snapshot(), before)

    def test_different_vault_binding_is_preserved(self):
        self.run_setup("--apply")
        before = self.snapshot()
        other = self.root / "other vault"
        shutil.copytree(self.vault, other)
        self.vault = other
        self.assertIn("another vault", self.run_setup("--apply", success=False).stderr)
        self.assertEqual(self.snapshot(), before)

    def test_conflicting_link_does_not_create_skill_or_state(self):
        self.link.mkdir(parents=True)
        marker = self.link / "local.md"
        marker.write_text("Preserve me.\n")
        self.assertIn("points elsewhere", self.run_setup("--apply", success=False).stderr)
        self.assertEqual(marker.read_text(), "Preserve me.\n")
        self.assertFalse(self.copilot.exists())

    def snapshot(self):
        return {
            str(p.relative_to(self.copilot)): p.read_bytes()
            for p in self.copilot.rglob("*") if p.is_file()
        }


if __name__ == "__main__":
    unittest.main()
