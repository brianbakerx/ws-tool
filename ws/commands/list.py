import os
import yaml

# Root workspace location
BASE = os.path.expanduser("~/workspace")

def load_meta(item_path):
    """
    Load meta.yaml from a project/tutorial folder.
    """

    meta_path = os.path.join(item_path, "meta.yaml")

    # Return empty dict if metadata missing
    if not os.path.exists(meta_path):
        return {}

    # Load YAML metadata
    with open(meta_path, "r") as f:
        return yaml.safe_load(f) or {}

def normalize_source(source):
    """
    Handles legacy + new metadata formats.
    Always returns a dict with name/type/url.
    """

    # missing or None
    if not source:
        return {}

    # old format: "StatQuest"
    if isinstance(source, str):
        return {
            "name": source,
            "type": None,
            "url": None
        }

    # new format already correct
    if isinstance(source, dict):
        return source

    # fallback safety
    return {}

def list_items(details=False):
    """
    List all projects and tutorials.
    Optionally show metadata details.
    """

    sections = ["projects", "tutorials"]

    for section in sections:

        path = os.path.join(BASE, section)

        print(f"\n{section.upper()}")
        print("-" * len(section))

        if not os.path.exists(path):
            print("No items found.")
            continue

        items = [
            item for item in sorted(os.listdir(path))
            if not item.startswith(".")
            and os.path.isdir(os.path.join(path, item))
        ]
        
        for item in items:

            print(item)

            # Skip metadata display unless requested
            if not details:
                continue

            # Full path to item
            item_path = os.path.join(path, item)

            # Load metadata
            meta = load_meta(item_path)

            # Display selected fields
            source = normalize_source(meta.get("source"))

            print(f"  tags: {', '.join(meta.get('tags', []))}")
            print(f"  source name: {source.get('name', 'N/A')}")
            print(f"  source type: {source.get('type', 'N/A')}")
            print(f"  source url: {source.get('url', 'N/A')}")
            print(f"  created: {meta.get('created', 'N/A')}")
            print(f"  status: {meta.get('status', 'N/A')}")
            print()
