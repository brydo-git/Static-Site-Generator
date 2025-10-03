import os
import shutil

from gencontent import generate_pages_recursive

def dircopy(from_path, dest_path):
    for items in os.listdir(from_path):
        full_items_from_path = os.path.join(from_path, items)
        full_items_dest_path = os.path.join(dest_path, items)
        if os.path.isfile(full_items_from_path):
            shutil.copy(full_items_from_path, full_items_dest_path)
            print(f"Copying file from '{full_items_from_path}' to '{full_items_dest_path}'")
        if os.path.isdir(full_items_from_path):
            os.makedirs(full_items_dest_path, exist_ok=True)
            dircopy(full_items_from_path, full_items_dest_path)

def main():
    public = "public"
    static = "static"
    content = "content"
    template = "template.html"
    
    if not os.path.exists(static):
        raise FileNotFoundError(f"Directory does not exist: {static}")
    if not os.path.exists(content):
        raise FileNotFoundError(f"Directory does not exist: {content}")
    if not os.path.exists(template):
        raise FileNotFoundError(f"Template not found: {template}")
    
    if os.path.exists(public):
        shutil.rmtree(public)
    os.makedirs(public, exist_ok=True)
    dircopy(static, public)

    generate_pages_recursive(content, template, public)

if __name__ == "__main__":
    main()