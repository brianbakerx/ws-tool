#!/usr/bin/env python3

# Standard libraries only (no external dependencies except PyYAML)
import os
import shutil
import hashlib
import yaml
from datetime import datetime

from ws.commands.list import list_items
from ws.commands.search import search
from ws.commands.stats import stats
from ws.core.templates import write_readme, write_gitignore

# Root workspace directory (single source of truth for storage)
BASE = os.path.expanduser("~/workspace")


# -----------------------------
# Utility: convert text → safe folder slug
# -----------------------------
def slug(text):
    # lowercases, trims whitespace, replaces spaces with underscores
    return text.strip().lower().replace(" ", "_")

def short_hash(text):
    """
    Generate short deterministic hash.
    """
    return hashlib.md5(text.encode()).hexdigest()[:4]

# -----------------------------
# Utility: create standard project structure
# -----------------------------
def make_dirs(path):
    # Ensure base project folder exists
    os.makedirs(path, exist_ok=True)

    # Standard internal structure for ALL projects/tutorials
    # (keeps consistency across workspace)
    folders = [
        "data/raw",
        "data/processed",
        "data/databases",
        "src/sql/ingestion",
        "src/sql/staging",
        "src/sql/intermediate",
        "src/sql/marts",
        "src/python",
        "src/r",
        "src/shell",
        "notebooks",
        "docs",
        "reports/figures",
        "reports/tables"
    ]

    # Create each subfolder inside the project
    for folder in folders:
        os.makedirs(os.path.join(path, folder), exist_ok=True)


# -----------------------------
# Utility: write metadata file (single source of truth)
# -----------------------------
def write_meta(path, meta):
    # meta.yaml becomes the canonical description of the project
    # filenames no longer need to encode meaning (like dates or tags)
    with open(os.path.join(path, "meta.yaml"), "w") as f:
        yaml.dump(meta, f, sort_keys=False)

# -----------------------------
# Create a new project or tutorial
# -----------------------------
def create_item(kind):
    # Ask user for core metadata inputs
    name = input(f"{kind} name: ")
    tags = input("tags (space-separated): ")
    
# -----------------------------
# Source metadata (structured input)
# -----------------------------

    source_name = input("source name (optional, ENTER to skip): ").strip() or None
    source_type = None
    source_url = None

    if source_name:
        source_type = input("source type (youtube/blog/book/substack/etc): ").strip() or None
        source_url = input("source url (optional): ").strip() or None

    # Normalize inputs
    name_slug = slug(name)
    tag_list = tags.split() if tags else []

    # Determine where this item lives
    # (NO DATE IN FOLDER NAME — metadata handles time now)
    base_dir = "projects" if kind == "project" else "tutorials"

    # Folder name is now semantic, not chronological
    created_at = datetime.now().isoformat(timespec="seconds")
    created_date = created_at[:10]

    unique_id = short_hash(f"{name_slug}-{created_at}")

    folder = f"{name_slug}_{unique_id}"

    # Full path to item
    path = os.path.join(BASE, base_dir, folder)

    # Build folder structure
    make_dirs(path)

    # Metadata is now the authoritative record of the project
    meta = {
        "title": name,                # human-readable name
        "type": kind,                 # project or tutorial
        "tags": tag_list,             # structured list of tags
        "source": {
            "name": source_name or None,
            "type": source_type or None,
            "url": source_url or None
            },
        "created": created_date,
        "created_at": created_at,
        "status": "active"            # lifecycle tracking
    }

    # Write metadata to disk
    write_meta(path, meta)

    # Create README for human notes (optional but useful)
    write_readme(path, meta)
    write_gitignore(path)

    # Feedback to user
    print(f"\nCreated {kind}: {path}\n")


# -----------------------------
# Archive an item (move to archive folder)
# -----------------------------

def archive(kind, name):
    # Determine source directory
    section = "projects" if kind == "project" else "tutorials"

    # Full source path
    src = os.path.join(BASE, section, name)

    # Ensure item exists
    if not os.path.exists(src):
        print("Item not found.")
        return

    # Destination path inside archive
    dest = os.path.join(BASE, "archive", section, name)

    # Ensure archive section exists
    os.makedirs(os.path.dirname(dest), exist_ok=True)

    # Move item
    shutil.move(src, dest)

    print(f"Archived: {src} -> {dest}")

# -----------------------------
# Command router (CLI entry point)
# -----------------------------
def main():
    import sys

    # Basic CLI usage check
    if len(sys.argv) < 2:
        print("Usage:")
        print("  ws new project")
        print("  ws new tutorial")
        print("  ws archive <name>")
        return

    cmd = sys.argv[1]

    # Dispatch commands

    if cmd == "new":
        create_item(sys.argv[2])

    elif cmd == "archive":
        if len(sys.argv) < 4:
            print("Usage:")
            print("  ws archive project <name>")
            print("  ws archive tutorial <name>")
            return

        archive(sys.argv[2], sys.argv[3])

    elif cmd == "list":
        details = "--details" in sys.argv
        list_items(details=details)

    elif cmd == "search":
        search(sys.argv[2])

    elif cmd == "stats":
        stats()

    else:
        print("Unknown command")


# Standard Python entrypoint
if __name__ == "__main__":
    main()
