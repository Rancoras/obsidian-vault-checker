from pathlib import Path
import re

def main() -> None:
    file_paths = sorted(Path("test_vault").glob("*.md"))
    file_names = set()
    linked_notes = set()
    never_orphans = {"index"}
    empty_files = set()
    file_tags = {}

    # Collect all note names first, so links to notes later in the list aren't flagged as broken
    # Read the file name stems into the set
    for p in file_paths:
        file_names.add(p.stem)

    print("Broken Links:")

    # Check for missing files in the links and handle orphans and empty files
    for p in file_paths:
        file_contents = p.read_text()
        links = re.findall(r"\[\[(.*?)\]\]", file_contents)
        if not file_contents.strip():
            empty_files.add(p.name)
        for link in links:
            linked_notes.add(link)
            if link not in file_names:
                print(f"{p.name} -> {link}")
        tags = re.findall(r"#(\w+)", file_contents)
        if tags:
            file_tags[p.name] = tags
    # Handle orphans
    print("Orphans:")
    orphans = file_names - linked_notes - never_orphans
    for name in sorted(orphans):
        print(f"{name}.md")
    # Handle empty files
    print("Empty Files:")
    for name in sorted(empty_files):
        print(name)
    # Handle tags
    print("Tags:")
    for name, tags in file_tags.items():
        print(f"{name}: {", ".join(tags)}")
