import os
import yaml

BASE = os.path.expanduser("~/workspace")


def load_meta(path):
    """
    Load meta.yaml safely.
    Returns empty dict if missing.
    """
    meta_path = os.path.join(path, "meta.yaml")

    if not os.path.exists(meta_path):
        return {}

    with open(meta_path, "r") as f:
        return yaml.safe_load(f) or {}


def search(query):
    """
    Search projects and tutorials by:
    - folder name
    - tags in meta.yaml
    """

    query = query.lower()
    sections = ["projects", "tutorials"]

    results = []

    for section in sections:
        base_path = os.path.join(BASE, section)

        if not os.path.exists(base_path):
            continue

        for item in os.listdir(base_path):

            # skip hidden files (.DS_Store, etc.)
            if item.startswith("."):
                continue

            item_path = os.path.join(base_path, item)

            # ensure it's a directory
            if not os.path.isdir(item_path):
                continue

            meta = load_meta(item_path)

            name_match = query in item.lower()

            tags = meta.get("tags", [])
            tag_match = any(query in tag.lower() for tag in tags)

            if name_match or tag_match:
                results.append((section, item, meta))

    # Output results
    if not results:
        print("No matches found.")
        return

    print("\nSEARCH RESULTS")
    print("--------------")

    for section, item, meta in results:
        print(f"{section}/{item}")

        if meta:
            print(f"  tags: {', '.join(meta.get('tags', []))}")
            print(f"  source: {meta.get('source', 'N/A')}")
            print(f"  created: {meta.get('created', 'N/A')}")
        print()
