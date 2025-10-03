import unittest

from src.textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
        
    def test_nodes_not_equal_text_type(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.IMAGE)
        self.assertNotEqual(node, node2)

    def test_nodes_not_equal_url(self):
        node = TextNode("This is a text node", TextType.BOLD, "https://docs.python.org/3/library/enum.html")
        node2 = TextNode("This is a text node", TextType.BOLD, "https://docs.python.org/3/library/enum")
        self.assertNotEqual(node, node2)

    def test_nodes_not_equal_none_url(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD, "https://example.com")
        self.assertNotEqual(node, node2)

    def test_repr(self):
        node = TextNode("This is a text node", TextType.TEXT, "https://duckduckgo.com/")
        self.assertEqual(
            "TextNode(This is a text node, text, https://duckduckgo.com/)", repr(node)
        )

if __name__ == "__main__":
    unittest.main()
