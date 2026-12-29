import unittest
from mdextractor import extract_md_blocks


class TestMDExtractor(unittest.TestCase):
    def test_multiple_blocks(self):
        text = """
```
block 1
```
some text or not
```
block 2
```
"""
        self.assertEqual(extract_md_blocks(text), ["block 1", "block 2"])

    def test_with_language_specifier(self):
        text = """
```sometype
block1
```
"""
        self.assertEqual(extract_md_blocks(text), ["block1"])

    def test_preserve_code_whitespace(self):
        for language in ("", "python"):
            for content in ("    def example():\n\tpass", "\ttext  \t", "   "):
                with self.subTest(language=language, content=content):
                    text = f"```{language}\n{content}\n```"
                    self.assertEqual(extract_md_blocks(text), [content])

    def test_trim_fence_newlines_not_indentation(self):
        text = "```yaml\n\n    code\n\n    ```"
        self.assertEqual(extract_md_blocks(text), ["    code"])

    def test_preserve_crlf_inside_a_block(self):
        text = "```\r\n\tfirst\r\nsecond \r\n```"
        self.assertEqual(extract_md_blocks(text), ["\tfirst\r\nsecond "])

    def test_padding_after_language_tag(self):
        self.assertEqual(extract_md_blocks("```python\u00a0example```"), ["python\u00a0example"])
        self.assertEqual(extract_md_blocks("```python example  ```"), ["example  "])
        self.assertEqual(extract_md_blocks("```python\t  example\t```"), ["  example\t"])

    def test_tagged_multiline_boundaries(self):
        for text, expected in (
            ("```python     first\n\tsecond\n```", "    first\n\tsecond"),
            ("```python\t  first\r\nsecond \t```", "  first\r\nsecond \t"),
            ("```python  \n\tfirst\n  ```", "\tfirst"),
            ("```python\n  first  ```", "  first  "),
        ):
            with self.subTest(text=text):
                self.assertEqual(extract_md_blocks(text), [expected])

    def test_single_line(self):
        text = "sometext ```python example```"
        self.assertEqual(extract_md_blocks(text), ["example"])

    def test_no_blocks(self):
        text = "No code blocks here."
        self.assertEqual(extract_md_blocks(text), [])

    def test_empty_string(self):
        self.assertEqual(extract_md_blocks(""), [])

    def test_whitespace_only_string(self):
        self.assertEqual(extract_md_blocks("     "), [])

    def test_malformed_fences(self):
        text = "```incomplete code block"
        self.assertEqual(extract_md_blocks(text), [])

    def test_nested_code_blocks(self):
        text = """
```
Outer ```inner``` end
```
"""
        self.assertEqual(extract_md_blocks(text), ["Outer", "end"])

    def test_consecutive_backticks(self):
        text = "Here is an example of `inline code` and a block: ```code block```"
        self.assertEqual(extract_md_blocks(text), ["block"])

    def test_incorrect_code_block(self):
        text = "```block1"
        self.assertEqual(extract_md_blocks(text), [])


if __name__ == '__main__':
    unittest.main()
