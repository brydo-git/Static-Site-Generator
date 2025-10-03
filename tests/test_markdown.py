import unittest

from src.inline_markdown import (
    extract_markdown_images, 
    extract_markdown_links,
    extract_title
    )
from src.block import markdown_to_blocks, markdown_to_html_node


class TestMarkdownBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_leading_newlines(self):
        md = """
        
    A

    B

    """
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["A", "B"])

    def test_markdown_to_blocks_multiple_blank_lines(self):
        md = """
    A


    B



    C
    """
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["A", "B", "C"])

    def test_markdown_to_blocks_only_whitespace(self):
        md = " \n\n \n\n"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, [])

    def test_markdown_to_blocks_single_block(self):
        md = "Line 1\nLine 2\nLine 3"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["Line 1\nLine 2\nLine 3"])


class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to imgur](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("to imgur", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_multiple_links(self):
        matches = extract_markdown_links(
            "This is text with a link [imgur](https://i.imgur.com/zjjcJKZ.png) and [youtube](https://www.youtube.com/)"
        )
        self.assertListEqual([("imgur", "https://i.imgur.com/zjjcJKZ.png"), ("youtube", "https://www.youtube.com/")], matches)


class TestMarkdown_to_html(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
    ```
    This is text that _should_ remain
    the **same** even with inline stuff
    ```
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_blockquote_multiline_inline(self):
        md = """
> This is a quote line with **bold**
> and it continues with _italic_ too
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        # Lines are joined with a space by the implementation
        self.assertEqual(
            html,
            "<div><blockquote>This is a quote line with <b>bold</b> and it continues with <i>italic</i> too</blockquote></div>",
        )

    def test_unordered_list_basic(self):
        md = """
- item one with **bold**
- item two with _italic_
- item three with `code`
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>item one with <b>bold</b></li><li>item two with <i>italic</i></li><li>item three with <code>code</code></li></ul></div>",
        )

    def test_ordered_list_basic(self):
        md = """
1. first with **bold**
2. second with _italic_
3. third with `code`
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>first with <b>bold</b></li><li>second with <i>italic</i></li><li>third with <code>code</code></li></ol></div>",
        )

    def test_mixed_content(self):
        md = """
# Title

A short paragraph with **bold** and _italic_.

- list **one**
- list _two_

> quoted `bit`
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Title</h1><p>A short paragraph with <b>bold</b> and <i>italic</i>.</p><ul><li>list <b>one</b></li><li>list <i>two</i></li></ul><blockquote>quoted <code>bit</code></blockquote></div>",
        )

    def test_empty_input(self):
        md = ""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, "<div></div>")
 

class TestExtract_Title(unittest.TestCase):
    def test_h1(self):
        md = "# Hello"
        title = extract_title(md)
        self.assertEqual(title, "Hello")

    def test_h2(self):
        md = "## Hello"
        with self.assertRaises(Exception):
            extract_title(md)

    def test_missing_space(self):
        md = "#Hello"
        with self.assertRaises(Exception):
            extract_title(md)

    def test_h1_later(self):
        md ="Intro line\n## Not the title\n# Title\nMore text"
        title = extract_title(md)
        self.assertEqual(title, "Title")


if __name__ == "__main__":
    unittest.main()