from pathlib import Path
import re
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]


class RepositoryValidationTests(unittest.TestCase):
    def test_required_public_files_exist(self):
        required = (
            "SKILL.md",
            "README.md",
            "README.en.md",
            "LICENSE",
            "CONTRIBUTING.md",
            "SECURITY.md",
            "agents/openai.yaml",
        )
        for relative_path in required:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

    def test_skill_frontmatter(self):
        content = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        match = re.match(r"\A---\n(.*?)\n---\n", content, re.DOTALL)
        self.assertIsNotNone(match, "SKILL.md must start with YAML frontmatter")

        metadata = yaml.safe_load(match.group(1))
        self.assertEqual(set(metadata), {"name", "description"})
        self.assertEqual(metadata["name"], "gpt-image-prompt-optimizer")
        self.assertIsInstance(metadata["description"], str)
        self.assertGreater(len(metadata["description"].strip()), 40)

    def test_skill_reference_links_exist(self):
        content = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        references = set(re.findall(r"references/[A-Za-z0-9._/-]+\.md", content))
        self.assertTrue(references, "SKILL.md should link to bundled references")
        for relative_path in references:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

    def test_openai_interface_metadata(self):
        metadata = yaml.safe_load(
            (ROOT / "agents/openai.yaml").read_text(encoding="utf-8")
        )
        interface = metadata["interface"]
        self.assertTrue(interface["display_name"].strip())
        self.assertGreaterEqual(len(interface["short_description"]), 25)
        self.assertLessEqual(len(interface["short_description"]), 64)
        self.assertIn(
            "$gpt-image-prompt-optimizer", interface["default_prompt"]
        )

    def test_repository_yaml_parses(self):
        yaml_files = [ROOT / "agents/openai.yaml"]
        yaml_files.extend((ROOT / ".github").rglob("*.yml"))
        for path in yaml_files:
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertIsNotNone(yaml.safe_load(path.read_text(encoding="utf-8")))

    def test_readme_local_links_exist(self):
        for filename in ("README.md", "README.en.md"):
            content = (ROOT / filename).read_text(encoding="utf-8")
            links = re.findall(r"\[[^]]+\]\((?!https?://|#)([^)]+)\)", content)
            for link in links:
                with self.subTest(readme=filename, link=link):
                    self.assertTrue((ROOT / link).is_file())

    def test_public_docs_do_not_claim_image_generation(self):
        for filename in ("README.md", "README.en.md"):
            content = (ROOT / filename).read_text(encoding="utf-8")
            with self.subTest(path=filename):
                self.assertIn("prompt-only" if filename.endswith(".en.md") else "纯提示词", content)


if __name__ == "__main__":
    unittest.main()
