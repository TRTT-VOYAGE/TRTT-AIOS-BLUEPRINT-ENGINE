import tempfile
import unittest
from pathlib import Path

from scripts.validate_spider_nodes import (
    validate_child_text,
    validate_link_targets,
    validate_parent_text,
)


class SpiderNodeValidatorTests(unittest.TestCase):
    def test_parent_requires_two_distinct_children(self):
        text = """# Parent
## Two child nodes
1. [Child A](../nodes/A.md)
2. [Child B](../nodes/B.md)
Descendants remain PENDING.
"""
        self.assertEqual(validate_parent_text(text), [])

    def test_parent_rejects_missing_child(self):
        text = """# Parent
## Two child nodes
1. [Child A](../nodes/A.md)
Descendants remain PENDING.
"""
        self.assertTrue(any("exactly 2" in error for error in validate_parent_text(text)))

    def test_child_requires_backlink_and_pending_state(self):
        text = """# Child
- **Node ID:** NODE-A
- **Parent:** [Parent](../../siri-jaal/SIRI-1.md)
## Next-generation rule
Future descendants remain PENDING.
"""
        self.assertEqual(validate_child_text(text), [])

    def test_child_rejects_external_parent_backlink(self):
        text = """# Child\n- **Node ID:** NODE-A\n- **Parent:** [Parent](https://example.org/parent.md)\n## Next-generation rule\nFuture descendants remain PENDING.\n"""
        self.assertTrue(any("repository-relative" in error for error in validate_child_text(text)))

    def test_child_rejects_missing_parent_backlink(self):
        text = """# Child
- **Node ID:** NODE-A
## Next-generation rule
Future descendants remain PENDING.
"""
        self.assertTrue(any("backlink" in error for error in validate_child_text(text)))

    def test_link_validator_rejects_missing_target(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            temp = Path(temp_dir)
            repo = temp / "repo"
            repo.mkdir()
            source = repo / "parent.md"
            errors = validate_link_targets(source, " [Child](missing-child.md)", repo)
        self.assertEqual(len(errors), 1)
        self.assertIn("does not exist", errors[0])

    def test_link_validator_accepts_existing_target(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "parent.md"
            (root / "child.md").write_text("# Child", encoding="utf-8")
            errors = validate_link_targets(source, "[Child](child.md)", root)
        self.assertEqual(errors, [])

    def test_link_validator_rejects_target_outside_repository(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            temp = Path(temp_dir)
            repo = temp / "repo"
            docs = repo / "governance" / "spider-web"
            docs.mkdir(parents=True)
            source = docs / "child.md"
            outside = temp / "outside.md"
            outside.write_text("# Outside", encoding="utf-8")
            errors = validate_link_targets(source, "[Outside](../../../outside.md)", repo)
        self.assertEqual(len(errors), 1)
        self.assertIn("escapes repository root", errors[0])

    def test_link_validator_accepts_nested_relative_target_with_anchor(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "governance" / "siri-jaal" / "parent.md"
            target = root / "governance" / "spider-web" / "nodes" / "child.md"
            source.parent.mkdir(parents=True)
            target.parent.mkdir(parents=True)
            target.write_text("# Child", encoding="utf-8")
            errors = validate_link_targets(source, "../../spider-web/nodes/child.md#node-id", root)
        self.assertEqual(errors, [])

    def test_link_validator_ignores_external_markdown_url(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "parent.md"
            errors = validate_link_targets(source, "[Guide](https://docs.example.org/guide.md)", root)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
