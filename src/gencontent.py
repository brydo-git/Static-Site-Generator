import os
from block import markdown_to_html_node


def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, "r") as f:
        text = f.read()
    with open(template_path, "r") as f:
        template = f.read()

    root_html_node = markdown_to_html_node(text)
    collected_html = ""
    for item in root_html_node.children:
        collect = item.to_html()
        collected_html += collect
    title = extract_title(text)

    page = template.replace("{{ Title }}", title).replace("{{ Content }}", collected_html)
    page = page.replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w") as f:
        f.write(page)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for item in os.listdir(dir_path_content):
        file_path = os.path.join(dir_path_content, item)
        dir_path = os.path.join(dest_dir_path, item)
        if os.path.isdir(file_path):
            generate_pages_recursive(file_path, template_path, dir_path, basepath)
        elif os.path.isfile(file_path) and item.endswith(".md"):
            out_html = os.path.join(dest_dir_path, os.path.splitext(item)[0] + ".html")
            generate_page(file_path, template_path, out_html, basepath)
    
def extract_title(markdown):
    start_head = markdown.split("\n")
    for line in start_head:
        if line.startswith("# "):
            if len(line) < 3 or line[2] != "#":
                return line[2:].strip()
    raise Exception("No header found.")

