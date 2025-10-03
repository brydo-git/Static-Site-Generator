from enum import Enum 

from html_node import LeafNode, ParentNode
from inline_markdown import text_to_textnodes
from textnode import text_node_to_html_node


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(markdown):
    if is_heading(markdown): 
        return BlockType.HEADING
    if is_code(markdown):
        return BlockType.CODE
    if is_quote(markdown):
        return BlockType.QUOTE
    if is_unordered_list(markdown):
        return BlockType.UNORDERED_LIST
    if is_ordered_list(markdown):
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def is_heading(block):
    line = block.split("\n", 1)[0]
    count = 0
    while count < len(line) and line[count] == "#":
        count += 1
    if count == 0 or count > 6:
        return False 
    elif count >= len(line) or line[count] != " ":
        return False 
    text = line[count+1:].strip()
    return text != ""

def is_code(block):
    lines = block.split("\n")
    if not lines:
        return False
    first = lines[0].strip()
    last = lines[-1].strip()
    return first == "```" and last == "```"

def is_quote(block):
    lines = block.split("\n") 
    if not lines:
        return False
    return all(line.startswith(">") for line in lines)

def is_unordered_list(block):
    lines = block.split("\n")
    if not lines:
        return False
    return all(
        line.startswith("- ") and len(line) > 2 and line[2:].strip() != ""
        for line in lines
    )
        
def is_ordered_list(block):
    lines = block.split("\n")
    count = 1
    for line in lines:
        dot = line.find(".")
        if dot <= 0:
            return False
        if dot + 1 >= len(line) or line[dot+1] != " ":
            return False
        num_str = line[:dot]
        if not num_str.isdigit():
            return False
        if int(num_str) != count:
            return False
        if line[dot+2:].strip() == "":
            return False
        count += 1
    return True
        
def markdown_to_blocks(markdown):
    parts = markdown.split("\n\n")
    parts = [p.strip() for p in parts]
    parts = [p for p in parts if p != ""]
    return parts


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    html_nodes = []
    for block in blocks:
        typ = block_to_block_type(block)

        if typ == BlockType.PARAGRAPH:
            lines = block.split("\n")
            new_lines = [line.strip() for line in lines if line.strip() != ""]
            para_text = " ".join(new_lines)
            html_nodes.append(ParentNode("p", text_to_children(para_text)))

        elif typ == BlockType.HEADING:
            count = 0
            line = block.split("\n")[0]
            while count < len(line) and line[count] == "#":
                count += 1
            text = line[count+1:].strip()
            html_head = ParentNode(f"h{count}", text_to_children(text))
            html_nodes.append(html_head)

        elif typ == BlockType.CODE:
            lines = block.splitlines()
            if lines and lines[0].lstrip().startswith("```"):
                lines = lines[1:]
            if lines and lines[-1].strip().startswith("```"):
                lines = lines[:-1]
            while lines and lines[0].strip() == "":
                lines.pop(0)
            while lines and lines[-1].strip() == "":
                lines.pop()
            common = min((len(ln) - len(ln.lstrip(" ")) for ln in lines if ln.strip()), default=0)
            inner = "\n".join(ln[common:] for ln in lines) + ("\n" if lines else "")
            code_leaf = LeafNode(None, inner)
            html_nodes.append(ParentNode("pre", [ParentNode("code", [code_leaf])]))

        elif typ == BlockType.QUOTE:
            lines = block.split("\n")
            quote_list = []
            for line in lines:
                quote_list.append(line.lstrip("> "))
            new_lines = " ".join(quote_list)
            quote_node = ParentNode("blockquote", text_to_children(new_lines))
            html_nodes.append(quote_node)

        elif typ == BlockType.UNORDERED_LIST:
            lines = block.split("\n")
            unord_list = []
            for line in lines:
                line_content = line.lstrip("- ")
                li_node = ParentNode("li", text_to_children(line_content))
                unord_list.append(li_node)
            ul_node = ParentNode("ul", unord_list)
            html_nodes.append(ul_node)
        
        elif typ == BlockType.ORDERED_LIST:
            lines = block.split("\n")
            ord_list = []
            for line in lines:
                line_content = line.split(". ", 1)[1]
                li_node = ParentNode("li", text_to_children(line_content))
                ord_list.append(li_node)
            ol_node = ParentNode("ol", ord_list)
            html_nodes.append(ol_node)
    return ParentNode("div", html_nodes)

def text_to_children(text):
    new_text = text_to_textnodes(text)
    new_list = []
    for node in new_text:
        new_list.append(text_node_to_html_node(node))
    return new_list