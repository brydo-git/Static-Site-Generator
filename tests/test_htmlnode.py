import unittest

from src.html_node import HTMLNode, LeafNode, ParentNode
from src.textnode import TextType, TextNode, text_node_to_html_node

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html_eq(self):
        node = HTMLNode(props={"href": "https://www.google.com", "target": "_blank",})
        test_node = node.props_to_html()
        self.assertEqual(test_node, " href=\"https://www.google.com\" target=\"_blank\"")

    def test_props_to_html_neq(self):
        node = HTMLNode(props={"href": "https://www.google.com",})
        test_node = node.props_to_html()
        self.assertNotEqual(test_node, " href=\"https://www.google.com\" target=\"_blank\"")

    def test_props_to_html_none(self):
        node = HTMLNode(props={})
        test_node = node.props_to_html()
        self.assertEqual(test_node, "")

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_Leaf_to_html_value(self):
        node = LeafNode("p", None)
        self.assertRaises(ValueError, node.to_html)

    def test_Leaf_to_html_tag(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")

    def test_Leaf_to_html_props(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Click me!</a>')

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_parent_empty(self):
        node = ParentNode("div", [])
        self.assertEqual(node.to_html(), "<div></div>")

    def test_to_html_parent_nested(self):
        grandchild_node = LeafNode("p", "grandchild")
        child_node = ParentNode("b", [grandchild_node])
        parent_node_one = ParentNode("div", [child_node])
        parent_node_two = ParentNode("span", [parent_node_one])
        parent_node_three = ParentNode("a", [parent_node_two])
        self.assertEqual(parent_node_three.to_html(), "<a><span><div><b><p>grandchild</p></b></div></span></a>")

    def test_to_html_error(self):
        node = LeafNode("p", None)
        parent_node = ParentNode(None, [node])
        self.assertRaises(ValueError, parent_node.to_html)

    def test_to_html_child_error(self):
        node = ParentNode("b", children=None)
        self.assertRaises(ValueError, node.to_html)
        

class TestTextNodeToHTMLNode(unittest.TestCase):
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("This is a text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a text node")

    def test_italic(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is a text node")

    def test_code(self):
        node = TextNode("This is a text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a text node")

    def test_link(self):
        node = TextNode("This is a text node", TextType.LINK, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a text node")
        self.assertEqual(html_node.props, {"href": "https://www.google.com"})

    def test_image(self):
        node = TextNode("My cool image", TextType.IMAGE, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "https://www.google.com", "alt": "My cool image"})

    def test_exception(self):
        node = TextNode("This is a text node", "TextType.GIF")
        
        self.assertRaises(Exception, text_node_to_html_node, node)

if __name__ == "__main__":
    unittest.main()