import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "br-web-seo" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import export_report


class TestParseBlocks(unittest.TestCase):

    def test_headings(self):
        blocks = export_report.parse_blocks([
            "# Main heading",
            "### Subheading",
        ])
        self.assertEqual(blocks, [
            ("heading", 1, "Main heading"),
            ("heading", 3, "Subheading"),
        ])

    def test_paragraphs(self):
        blocks = export_report.parse_blocks([
            "First line",
            "Second line",
            "",
            "Another paragraph",
        ])
        self.assertEqual(blocks, [
            ("para", "First line Second line"),
            ("para", "Another paragraph"),
        ])

    def test_horizontal_rule(self):
        blocks = export_report.parse_blocks(["---"])
        self.assertEqual(blocks, [("hr",)])

    def test_fenced_code_with_language(self):
        blocks = export_report.parse_blocks([
            "```python",
            "print('hello')",
            "```",
        ])
        self.assertEqual(blocks, [
            ("code", "python", "print('hello')"),
        ])

    def test_fenced_code_without_language(self):
        blocks = export_report.parse_blocks([
            "```",
            "some code",
            "```",
        ])
        self.assertEqual(blocks, [
            ("code", "", "some code"),
        ])

    def test_nested_list(self):
        blocks = export_report.parse_blocks([
            "- Parent",
            "  - Child",
            "- Another item",
        ])
        items = blocks[0][1]

        self.assertEqual(blocks[0][0], "list")
        self.assertEqual([item["text"] for item in items], [
            "Parent", "Child", "Another item"
        ])
        self.assertEqual([item["level"] for item in items], [0, 1, 0])

    def test_ordered_list(self):
        blocks = export_report.parse_blocks([
            "1. First",
            "2. Second",
        ])
        items = blocks[0][1]

        self.assertEqual([item["ordered"] for item in items], [True, True])
        self.assertEqual([item["num"] for item in items], ["1", "2"])
        self.assertEqual([item["text"] for item in items], ["First", "Second"])

    def test_task_list_checkboxes(self):
        blocks = export_report.parse_blocks([
            "- [x] Completed",
            "- [ ] Pending",
        ])
        items = blocks[0][1]

        self.assertEqual([item["check"] for item in items], [True, False])
        self.assertEqual([item["text"] for item in items], [
            "Completed", "Pending"
        ])

    def test_pipe_table_with_escaped_pipe_and_alignment(self):
        blocks = export_report.parse_blocks([
            "| Name | Description | Status |",
            "|:---|:---:|---:|",
            "| Item | A \\| B | Ready |",
        ])

        self.assertEqual(len(blocks), 1)
        kind, header, rows, aligns = blocks[0]

        self.assertEqual(kind, "table")
        self.assertEqual(header, ["Name", "Description", "Status"])
        self.assertEqual(rows, [["Item", "A | B", "Ready"]])
        self.assertEqual(aligns, ["left", "center", "right"])


class TestParseInline(unittest.TestCase):

    def test_bold(self):
        runs = export_report.parse_inline("**bold**")
        self.assertEqual(runs, [("bold", {"b": True})])

    def test_italic(self):
        runs = export_report.parse_inline("*italic*")
        self.assertEqual(runs, [("italic", {"i": True})])

    def test_inline_code(self):
        runs = export_report.parse_inline("`code`")
        self.assertEqual(runs, [("code", {"code": True})])

    def test_links(self):
        runs = export_report.parse_inline(
            "[Google](https://google.com)"
        )
        self.assertEqual(runs, [
            ("Google", {"href": "https://google.com"})
        ])

    def test_combined_inline_markdown(self):
        runs = export_report.parse_inline(
            "plain **bold** *italic* `code` [link](https://example.com)"
        )

        self.assertEqual(
            "".join(text for text, style in runs),
            "plain bold italic code link",
        )
        self.assertIn(("bold", {"b": True}), runs)
        self.assertIn(("italic", {"i": True}), runs)
        self.assertIn(("code", {"code": True}), runs)
        self.assertIn(("link", {"href": "https://example.com"}), runs)


if __name__ == "__main__":
    unittest.main()
