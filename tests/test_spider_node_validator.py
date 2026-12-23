import unittest

from scripts.validate_spider_nodes import validate_child_text, validate_parent_text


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

    def test_child_rejects_missing_parent_backlink(self):
        text = """# Child
- **Node ID:** NODE-A
## Next-generation rule
Future descendants remain PENDING.
"""
        self.assertTrue(any("backlink" in error for error in validate_child_text(text)))


if __name__ == "__main__":
    unittest.main()
