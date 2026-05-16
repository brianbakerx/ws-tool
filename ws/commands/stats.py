import os
import yaml
from collections import Counter, defaultdict

BASE = os.path.expanduser("~/workspace")


def load_meta(path):
    """
    Load meta.yaml from a project/tutorial folder.
    Returns empty dict if missing or unreadable.
    """
    meta_path = os.path.join(path, "meta.yaml")

    if not os.path.exists(meta_path):
        return {}

    with open(meta_path, "r") as f:
        return yaml.safe_load(f) or {}


def normalize_source(source):
    """
    Normalize old and new source formats.

    Handles:
    source: null
    source: StatQuest
    source:
      name: StatQuest
      type: youtube
      url: ...
    """
    if not source:
        return {}

    if isinstance(source, str):
        return {
            "name": source,
            "type": None,
            "url": None,
        }

    if isinstance(source, dict):
        return source

    return {}


def collect_items():
    """
    Collect metadata from projects and tutorials.
    """
    items = []

    for section in ["projects", "tutorials"]:
        section_path = os.path.join(BASE, section)

        if not os.path.exists(section_path):
            continue

        for item in os.listdir(section_path):
            if item.startswith("."):
                continue

            item_path = os.path.join(section_path, item)

            if not os.path.isdir(item_path):
                continue

            meta = load_meta(item_path)
            source = normalize_source(meta.get("source"))

            items.append({
                "section": section,
                "name": item,
                "tags": meta.get("tags") or [],
                "source_name": source.get("name"),
                "source_type": source.get("type"),
                "created": meta.get("created"),
                "status": meta.get("status"),
            })

    return items

def get_month(created):
    """
    Convert created date like '2026-05-15' into '2026-05'.
    """
    if not created:
        return "unknown"

    return str(created)[:7]

def stats():
    """
    Print cumulative and monthly workspace statistics.
    """
    items = collect_items()

    project_count = sum(1 for item in items if item["section"] == "projects")
    tutorial_count = sum(1 for item in items if item["section"] == "tutorials")

    tag_counts = Counter()
    source_type_counts = Counter()
    source_name_counts = Counter()

    monthly_counts = defaultdict(Counter)
    monthly_tags = defaultdict(Counter)

    for item in items:
        tag_counts.update(item["tags"])

        if item["source_type"]:
            source_type_counts[item["source_type"]] += 1

        if item["source_name"]:
            source_name_counts[item["source_name"]] += 1

        month = get_month(item["created"])

        monthly_counts[month][item["section"]] += 1
        monthly_counts[month]["total"] += 1
        monthly_tags[month].update(item["tags"])

    print("\nWORKSPACE STATS")
    print("---------------")
    print(f"Projects:  {project_count}")
    print(f"Tutorials: {tutorial_count}")
    print(f"Total:     {len(items)}")

    print("\nTOP TAGS")
    print("--------")
    for tag, count in tag_counts.most_common():
        print(f"{tag}: {count}")

    print("\nSOURCE TYPES")
    print("------------")
    for source_type, count in source_type_counts.most_common():
        print(f"{source_type}: {count}")

    print("\nTOP SOURCES")
    print("-----------")
    for source_name, count in source_name_counts.most_common():
        print(f"{source_name}: {count}")

    print("\nMONTHLY STATS")
    print("-------------")
    for month in sorted(monthly_counts):
        projects = monthly_counts[month]["projects"]
        tutorials = monthly_counts[month]["tutorials"]
        total = monthly_counts[month]["total"]

        print(f"\n{month}")
        print(f"  projects:  {projects}")
        print(f"  tutorials: {tutorials}")
        print(f"  total:     {total}")

        if monthly_tags[month]:
            top_tags = ", ".join(
                f"{tag} ({count})"
                for tag, count in monthly_tags[month].most_common()
            )
            print(f"  tags:      {top_tags}")
