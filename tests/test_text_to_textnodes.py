import unittest

from src.textnode import TextNode, TextType
from src.inline_markdown import text_to_textnodes


class TestTextToTextNodes(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(text_to_textnodes(""), [])

    def test_plain(self):
        nodes = text_to_textnodes("hello")
        self.assertEqual(len(nodes), 1)
        self.assertEqual(nodes[0], TextNode("hello", TextType.TEXT))

    def test_bold(self):
        nodes = text_to_textnodes("a **b** c")
        self.assertEqual(
            nodes,
            [TextNode("a ", TextType.TEXT),
             TextNode("b", TextType.BOLD),
             TextNode(" c", TextType.TEXT)]
        )

    def test_italic(self):
        nodes = text_to_textnodes("x _y_ z")
        self.assertEqual(
            nodes,
            [TextNode("x ", TextType.TEXT),
             TextNode("y", TextType.ITALIC),
             TextNode(" z", TextType.TEXT)]
        )

    def test_code(self):
        nodes = text_to_textnodes("`x`")
        self.assertEqual(nodes, [TextNode("x", TextType.CODE)])

    def test_image(self):
        s = "pic ![alt](http://u) end"
        nodes = text_to_textnodes(s)
        self.assertEqual(
            nodes,
            [TextNode("pic ", TextType.TEXT),
             TextNode("alt", TextType.IMAGE, "http://u"),
             TextNode(" end", TextType.TEXT)]
        )

    def test_link(self):
        s = "go [home](https://x)"
        nodes = text_to_textnodes(s)
        self.assertEqual(
            nodes,
            [TextNode("go ", TextType.TEXT),
             TextNode("home", TextType.LINK, "https://x")]
        )

    def test_full_sample(self):
        s = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://google.com)"
        nodes = text_to_textnodes(s)
        self.assertEqual(
            nodes,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://google.com"),
            ]
        )

if __name__ == "__main__":
    unittest.main()