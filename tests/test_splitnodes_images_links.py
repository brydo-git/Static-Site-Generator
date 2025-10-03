import unittest

from src.textnode import TextNode, TextType
from src.inline_markdown import split_nodes_image, split_nodes_link

class TestSplitMarkdown(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [imgur](https://i.imgur.com/zjjcJKZ.png) and another link [imgur](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("imgur", TextType.LINK, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another link ", TextType.TEXT),
                TextNode(
                    "imgur", TextType.LINK, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_no_image(self):
        node = TextNode("This is text with no image",TextType.TEXT,)
        new_nodes = split_nodes_image([node])
        self.assertListEqual([TextNode("This is text with no image", TextType.TEXT)], new_nodes)
    
    def test_no_link(self):
        node = TextNode("This is text with no image",TextType.TEXT,)
        new_nodes = split_nodes_link([node])
        self.assertListEqual([TextNode("This is text with no image", TextType.TEXT)], new_nodes)
    
    def test_image_start(self):
        node = TextNode("![image](https://i.imgur.com/zjjcJKZ.png) as image at the start", TextType.TEXT,)
        new_nodes = split_nodes_image([node])
        self.assertListEqual([TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                              TextNode(" as image at the start", TextType.TEXT)], new_nodes)
        