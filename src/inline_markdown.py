import re

from textnode import TextType, TextNode


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    images_text = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return images_text

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    links_text = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return links_text

def text_to_textnodes(text):
    if text == "":
        return []
    new_nodes = []
    text_node = TextNode(text, TextType.TEXT)
    new_nodes.append(text_node)
    bold_text = split_nodes_delimiter(new_nodes, "**",TextType.BOLD)
    italic_text = split_nodes_delimiter(bold_text, "_" ,TextType.ITALIC)
    code_text = split_nodes_delimiter(italic_text, "`", TextType.CODE)
    image = split_nodes_image(code_text)
    link = split_nodes_link(image)
    return link

def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        original_text = node.text
        extr_img = extract_markdown_images(original_text)
        
        if not extr_img:
            new_nodes.append(node)
            continue
        
        for image in extr_img:
            sections = original_text.split(f"![{image[0]}]({image[1]})", 1)

            if len(sections) != 2:
                raise ValueError("Invalid markdown, image section not closed")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))

            new_nodes.append(TextNode(image[0], TextType.IMAGE, image[1]))
            original_text = sections[1]

        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
            
        original_text = node.text
        extr_link = extract_markdown_links(original_text)


        if not extr_link:
            new_nodes.append(node)
            continue

        for link in extr_link:
            sections = original_text.split(f"[{link[0]}]({link[1]})", 1)
            if len(sections) != 2:
                raise ValueError("Invalid markdown, link section not closed")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            
            new_nodes.append(TextNode(link[0], TextType.LINK, link[1]))
            original_text = sections[1]

        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        if delimiter not in node.text:
            new_nodes.append(node)
            continue
        parts = node.text.split(delimiter)
        if len(parts) % 2 == 0:
            raise ValueError("Invalid markdown, unmatched delimiter")
        for index, part in enumerate(parts):
            if index % 2 == 0:
                if part:
                    text_node = TextNode(part, TextType.TEXT)
                    new_nodes.append(text_node)
            else:
                special_node = TextNode(part, text_type)
                new_nodes.append(special_node)
    return new_nodes

                

