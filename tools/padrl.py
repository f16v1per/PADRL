#!/usr/bin/env python3
"""PADRL library tool.

    python tools/padrl.py check    Check every entry against AGENTS.md
    python tools/padrl.py index    Rebuild INDEX.md

Requires PyYAML: pip install pyyaml
"""
import csv
import datetime
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is missing. Run: pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent

FIELDS = ["id", "title", "type", "summary", "tags", "status",
          "applies_when", "sources", "related", "updated"]
EXTRA = {
    "component": ["parameters", "interfaces", "cad", "print", "hardware"],
    "interface": ["parameters", "interfaces", "cad"],
    "rule": ["strength"],
}
LISTS = ["tags", "sources", "related", "interfaces", "hardware"]
# type: (folder, ID prefix, required headings)
TYPES = {
    "rule": ("rules", "RULE", [
        "Rule", "Why", "Exceptions", "How to check", "Open questions"]),
    "concept": ("concepts", "CONC", [
        "Summary", "How it works", "Trade-offs", "Related rules", "Open questions"]),
    "component": ("components", "COMP", [
        "Purpose", "Geometry", "Interfaces", "Known limits", "Printing",
        "Assembly", "How to check", "Open questions"]),
    "interface": ("interfaces", "INTF", [
        "Purpose", "Mating geometry", "Keep-out zones", "Known limits",
        "Compatibility", "How to check", "Open questions"]),
    "procedure": ("procedures", "PROC", [
        "Goal", "Inputs", "Steps", "Done when", "Open questions"]),
    "example": ("examples", "EXMP", [
        "Requirements", "Entries used", "Design", "Results", "Lessons",
        "Open questions"]),
}
STATUSES = ["draft", "reviewed", "print-tested", "flight-tested", "deprecated"]
DATA_COLUMNS = ["id", "name", "manufacturer", "part_number", "source",
                "verified", "updated"]
VERIFIED = ["datasheet", "measured", "unverified"]
ID = re.compile(r"\b(?:RULE|CONC|COMP|INTF|PROC|EXMP|DATA)-[A-Z]+-\d{3}\b")
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

errors, warnings = [], []


def rel(path):
    return path.relative_to(ROOT).as_posix()


def error(path, message):
    errors.append(f"ERROR    {rel(path)}: {message}")


def warn(path, message):
    warnings.append(f"WARNING  {rel(path)}: {message}")


def areas():
    """Area codes come from the table in AGENTS.md, section 3."""
    text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    section = text.split("## 3.", 1)[1].split("## 4.", 1)[0]
    return set(re.findall(r"\| `([A-Z]+)` \|", section))


def find_entries():
    """Yield (path, type) for every Markdown entry."""
    for kind, (folder, _, _) in TYPES.items():
        for path in sorted((ROOT / folder).rglob("*.md")):
            if path.name not in ("README.md", "tests.md"):
                yield path, kind


def read_entry(path):
    """Return (header, body), or (None, message) if the header is unusable."""
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\r?\n(.*?)\r?\n---\r?\n(.*)", text, re.S)
    if not match:
        return None, "missing header between --- lines at the top of the file"
    try:
        header = yaml.safe_load(match.group(1))
    except yaml.YAMLError as problem:
        return None, "header is not valid YAML: " + " ".join(str(problem).split())
    if not isinstance(header, dict):
        return None, "header is empty or not a list of fields"
    return header, match.group(2)


def read_data():
    """Return a list of (path, columns, rows)."""
    tables = []
    for path in sorted((ROOT / "data").glob("*.csv")):
        with path.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            tables.append((path, reader.fieldnames or [], list(reader)))
    return tables


def check_id(path, value, prefix, known_areas, seen):
    match = re.fullmatch(r"([A-Z]+)-([A-Z]+)-(\d{3})", str(value))
    if not match:
        error(path, f"ID '{value}' should look like {prefix}-AREA-001")
        return
    if match.group(1) != prefix:
        error(path, f"ID '{value}' should start with {prefix}")
    if match.group(2) not in known_areas:
        error(path, f"area '{match.group(2)}' is not in the AGENTS.md table")
    if value in seen:
        error(path, f"ID '{value}' is already used by {rel(seen[value])}")
    seen[value] = path


def check_files(path, kind, header, questions):
    """Check the files that components, interfaces and examples need."""
    folder, name = path.parent, path.stem
    if folder.name != name:
        error(path, f"file name should match its folder: {folder.name}.md")
    status = header.get("status")
    if kind == "example":
        return
    needed = ["preview.png"]
    if kind == "component" or (folder / "model.sc").exists():
        needed += ["model.sc", "model.script.json", f"exports/{name}.step"]
    if kind == "component":
        needed.append(f"exports/{name}.stl")
        materials = (header.get("print") or {}).get("materials") or []
        if len(materials) > 1:
            needed.append(f"exports/{name}.3mf")
    for item in needed:
        if (folder / item).exists():
            continue
        if status != "draft":
            error(path, f"missing {item}")
        elif Path(item).name not in questions:
            error(path, f"missing {item}: add it, or list it under Open questions")
        else:
            warn(path, f"missing {item} (listed under Open questions)")


def check_entry(path, kind, header, body, known_areas, seen):
    _, prefix, headings = TYPES[kind]
    required = FIELDS + EXTRA.get(kind, [])
    for field in required:
        if field not in header:
            error(path, f"header is missing '{field}'")
        elif field in LISTS:
            if not isinstance(header[field], list):
                error(path, f"'{field}' must be a list, such as []")
        elif header[field] in (None, ""):
            error(path, f"header field '{field}' is empty")
    present = [f for f in header if f in FIELDS]
    if present != [f for f in FIELDS if f in header]:
        error(path, "header fields are out of order")
    if header.get("type") != kind:
        error(path, f"type should be '{kind}' in this folder")
    check_id(path, header.get("id"), prefix, known_areas, seen)
    if not KEBAB.match(path.stem):
        error(path, "file name should be lowercase kebab-case")

    status = header.get("status")
    if status not in STATUSES:
        error(path, f"status should be one of: {', '.join(STATUSES)}")
    if kind == "concept" and status in ("print-tested", "flight-tested"):
        error(path, "concepts can only be draft, reviewed or deprecated")
    if kind == "rule" and header.get("strength") not in ("must", "should", "consider"):
        error(path, "strength should be must, should or consider")
    if not isinstance(header.get("updated"), datetime.date):
        error(path, "updated should be a date: YYYY-MM-DD")
    if not header.get("sources"):
        warn(path, "no sources listed")

    found = [h.strip() for h in re.findall(r"^## (.+)$", body, re.M)]
    if found != headings:
        error(path, "headings should be, in order: " + ", ".join(headings))
    questions = body.split("## Open questions", 1)[-1] if "## Open questions" in body else ""
    before = body.split("## Open questions", 1)[0]
    if "TBD" in str(header) + before and "TBD" not in questions:
        error(path, "contains TBD, but Open questions does not list it as TBD")
    for name, values in (header.get("parameters") or {}).items():
        if isinstance(values, dict) and "TBD" in (str(values.get("min")), str(values.get("max"))):
            error(path, f"parameter '{name}': leave out an unknown min or max")
    used = header.get("used_on") or []
    if not isinstance(used, list):
        error(path, "'used_on' must be a list, such as []")
        used = []
    if status in ("print-tested", "flight-tested") and not used:
        warn(path, f"status '{status}' should name the aircraft in used_on")
    elif status == "flight-tested" and "flown" not in " ".join(map(str, used)).lower():
        warn(path, "status 'flight-tested' should say in used_on which aircraft was flown")
    if status not in ("draft", "deprecated"):
        for name, values in (header.get("parameters") or {}).items():
            default = values.get("default") if isinstance(values, dict) else values
            if default is None or "TBD" in str(default):
                error(path, f"status '{status}' needs a default for parameter '{name}'")

    if kind in ("component", "interface", "example"):
        check_files(path, kind, header, questions)


def check():
    known_areas, seen, mentions, count = areas(), {}, [], 0
    for path, kind in find_entries():
        count += 1
        header, body = read_entry(path)
        if header is None:
            error(path, body)
            continue
        check_entry(path, kind, header, body, known_areas, seen)
        mentions += [(path, i) for i in set(ID.findall(str(header) + body))]
    for path, columns, rows in read_data():
        missing = [c for c in DATA_COLUMNS if c not in columns]
        if missing:
            error(path, "missing columns: " + ", ".join(missing))
            continue
        for row in rows:
            count += 1
            check_id(path, row["id"], "DATA", known_areas, seen)
            if row["verified"] not in VERIFIED:
                error(path, f"{row['id']}: verified should be one of: {', '.join(VERIFIED)}")
            if not row["source"]:
                error(path, f"{row['id']}: source is empty")
    for path, target in sorted(mentions, key=str):
        if target not in seen:
            error(path, f"links to {target}, which does not exist")

    index = ROOT / "INDEX.md"
    if not errors and (not index.exists() or index.read_text(encoding="utf-8") != build_index()):
        warn(index, "out of date. GitHub rebuilds it after the merge to main")

    for line in errors + warnings:
        print(line)
    print(f"{count} entries checked: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


def build_index():
    def cell(value):
        return " ".join(str(value or "").split()).replace("|", "\\|")

    lines = ["# Index", "",
             "Rebuilt automatically after every merge to `main`. Do not edit by hand.", ""]
    for kind, (folder, _, _) in TYPES.items():
        lines += [f"## {folder.capitalize()}", ""]
        rows = []
        for path, entry_kind in find_entries():
            if entry_kind != kind:
                continue
            header, _ = read_entry(path)
            if header is None:
                sys.exit(f"Cannot read {rel(path)}. Run: python tools/padrl.py check")
            rows.append((cell(header.get("id")),
                         f"[{cell(header.get('title'))}]({rel(path)})",
                         cell(header.get("summary")),
                         cell(", ".join(map(str, header.get("tags") or []))),
                         cell(header.get("status"))))
        if rows:
            lines += ["| ID | Title | Summary | Tags | Status |", "|---|---|---|---|---|"]
            lines += ["| " + " | ".join(row) + " |" for row in sorted(rows)]
        else:
            lines.append("No entries yet.")
        lines.append("")
    lines += ["## Data", ""]
    rows = [(cell(r.get("id")), cell(r.get("name")), f"[{p.name}]({rel(p)})", cell(r.get("verified")))
            for p, _, table in read_data() for r in table]
    if rows:
        lines += ["| ID | Name | Table | Verified |", "|---|---|---|---|"]
        lines += ["| " + " | ".join(row) + " |" for row in sorted(rows)]
    else:
        lines.append("No entries yet.")
    return "\n".join(lines) + "\n"


def main():
    command = sys.argv[1] if len(sys.argv) == 2 else ""
    if command == "check":
        return check()
    if command == "index":
        (ROOT / "INDEX.md").write_text(build_index(), encoding="utf-8", newline="\n")
        print("INDEX.md rebuilt")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
