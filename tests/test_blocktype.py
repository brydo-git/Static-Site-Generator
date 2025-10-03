import unittest

from src.block import BlockType, block_to_block_type

class TestBlockType(unittest.TestCase):
    def test_is_heading(self):
        self.assertEqual(block_to_block_type("# Title"), BlockType.HEADING)

    def test_is_not_heading(self):
        self.assertEqual(block_to_block_type("####### Title"), BlockType.PARAGRAPH)

    def test_is_code(self):
        code = "```\nprint\n```"
        self.assertEqual(block_to_block_type(code), BlockType.CODE)

    def test_is_not_code(self):
        code = "``\nprint\n```"
        self.assertEqual(block_to_block_type(code), BlockType.PARAGRAPH)
    
    def test_is_quote(self):
        self.assertEqual(block_to_block_type("> Text"), BlockType.QUOTE)
    
    def test_is_not_quote(self):
        self.assertEqual(block_to_block_type("< Text"), BlockType.PARAGRAPH)

    def test_is_unord_list(self):
        self.assertEqual(block_to_block_type("- Text"), BlockType.UNORDERED_LIST)

    def test_is_not_unord_list(self):
        self.assertEqual(block_to_block_type("-Text"), BlockType.PARAGRAPH)

    def test_is_ord_list(self):
        self.assertEqual(block_to_block_type("1. Text"), BlockType.ORDERED_LIST)
    
    def test_is_not_ord_list(self):
        self.assertEqual(block_to_block_type("1.Text"), BlockType.PARAGRAPH)

    def test_quote_multiline(self):
        self.assertEqual(block_to_block_type("> a\n> b"), BlockType.QUOTE)

    def test_unordered_list_multiline(self):
        self.assertEqual(block_to_block_type("- a\n- b"), BlockType.UNORDERED_LIST)

    def test_ordered_list_multiline(self):
        self.assertEqual(block_to_block_type("1. a\n2. b\n3. c"), BlockType.ORDERED_LIST)

    def test_ordered_list_wrong_start(self):
        self.assertEqual(block_to_block_type("2. a\n3. b"), BlockType.PARAGRAPH)

    def test_ordered_list_wrong_increment(self):
        self.assertEqual(block_to_block_type("1. a\n3. b"), BlockType.PARAGRAPH)

    def test_paragraph_fallback(self):
        self.assertEqual(block_to_block_type("just some text"), BlockType.PARAGRAPH)