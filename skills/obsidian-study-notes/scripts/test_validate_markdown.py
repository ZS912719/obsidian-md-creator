"""Regression checks for observable scanner behavior; standard library only."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from validate_markdown import check_text, table_cells


class MarkdownChecks(unittest.TestCase):
    def errors(self, text):
        return [issue for issue in check_text(text) if issue.severity == "ERROR"]

    def test_valid_note(self):
        text = '---\ntitle: Test\n---\n\nInline $x$.\n\n$$\nx = 1\n$$\n\n> [!note]\n> Text\n\n```mermaid\nflowchart TD\n A["Input"] --> B["Output"]\n```\n'
        self.assertEqual(check_text(text), [])

    def test_nested_fences_and_literals_are_ignored(self):
        text = '````markdown\n```python\n$$\n\\[\n［\n```\n````\n\nLiteral `$$` and `&#91;`.\n'
        self.assertEqual(check_text(text), [])

    def test_marker_type_and_length_must_match(self):
        for text in ('````text\n```\n', '```text\n~~~\n'):
            with self.subTest(text=text):
                self.assertTrue(self.errors(text))

    def test_blockquote_math_and_fences(self):
        self.assertEqual(check_text('> $$\n> x\n> $$\n> ```text\n> $$\n> ```\n'), [])

    def test_math_failures_have_line_numbers(self):
        for text, line in [('Text\n$$\nx\n', 2), ('$$x$$\n', 1), ('\\[\n', 1)]:
            with self.subTest(text=text):
                self.assertEqual(self.errors(text)[0].line, line)

    def test_frontmatter_and_horizontal_rules(self):
        self.assertFalse(self.errors('# Heading\n\n---\n\nBody\n'))
        self.assertTrue(self.errors('---\ntitle: Missing end\n'))
        self.assertTrue(self.errors('---\n\ttitle: Tab\n---\n'))

    def test_escaped_pipes_and_table_mismatch(self):
        self.assertEqual(table_cells(r'| a\|b | `x|y` |'), ['a\\|b', ''])
        self.assertFalse(self.errors('| A | B |\n| --- | --- |\n| a\\|b | c |\n'))
        self.assertTrue(self.errors('| A | B |\n| --- | --- |\n| a |\n'))

    def test_cli_exit_codes_and_bytes_are_preserved(self):
        script = Path(__file__).with_name('validate_markdown.py')
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'note.md'
            for payload, expected in [(b'# Good\n', 0), (b'$$\nx\n', 1), (b'\xff', 1), (b'\xef\xbb\xbf# BOM\n', 1), (b'', 1)]:
                path.write_bytes(payload)
                result = subprocess.run([sys.executable, str(script), str(path)], capture_output=True)
                self.assertEqual(result.returncode, expected, result.stdout)
                self.assertEqual(path.read_bytes(), payload)
            result = subprocess.run([sys.executable, str(script)], capture_output=True)
            self.assertEqual(result.returncode, 2)


if __name__ == '__main__':
    unittest.main()
