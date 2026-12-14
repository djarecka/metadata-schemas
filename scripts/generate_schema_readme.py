#!/usr/bin/env python3
"""
Generate a "Schema properties" section in a README.md from a BICAN schema CSV:
one table per record type (Property, Type, Required, Description), with the
record type's description from <csv stem>_Classes.csv when it exists. With
--diagrams, also a "Diagrams" section from the schema folder's
entity_process_diagrams/ and figures/record_types.png. A README that does not
exist yet is started from a skeleton with an Overview placeholder for the
authors. The README layout is described in docs/templates/README.md.

The section is rendered by MkDocs (see mkdocs.yml) as part of the schema's
documentation page, so this script only ever writes Markdown/HTML into the
README — it does not produce a separate HTML page.

Usage (file):
    python generate_schema_readme.py <csv_file> --readme README.md \
        [--status "Approved"] [--version "1.0"] [--owner "@someone"] [--date "2025-01-01"] \
        [--description "..."] \
        [--section-key entity-name] [--section-title "Entity properties"] \
        [--related-model-label "Some Model"] [--related-model-url "https://..."]

Usage (directory — auto-discovers CSV and README.md):
    python generate_schema_readme.py <schema_dir>

COLUMN VOCABULARIES — READ BEFORE ADDING A SCHEMA
-------------------------------------------------
The CSVs in this repo do not share one column vocabulary. There are three:

1. Classic BICAN field table: "Proposed BICAN Field Name", "Definition",
   "LinkML Class", "BICAN UUID", "Aliases", "Data Example", "Min/Max Value",
   "Unit", "Subsets".  (Cell Annotation, Developing Human/NHP/Tissue,
   Institutional Certification, Macaque, BICAN-Project-Registration)

2. NIMP-aligned: "BICAN Field Name", "Description", "LinkML Class",
   "LinkML Slot Name", plus NIMP-only identifier columns.
   (Donor_Metadata.csv, Library_Minimal_Metadata.csv, Library_QC_Metadata.csv)

4. BICAN schema template (docs/templates/): "Resource Type" (formerly
   "Record Type"), "BICAN Field Name",
   "Description", "Required" (not "Nullable"), "Recommended", "Multivalued",
   "Annotation: <name>" columns, and the LinkML Fields tab's columns joined on
   (see scripts/fetch_schema_table.py). Rows are grouped by Record Type, in
   the order of the table.

3. schemasheets LinkML model sheet: "LinkML Class Name", "LinkML Slot",
   "Attribute Name", "Definition", "Nullable", "Alias" (singular), plus
   project-specific columns such as "AIT Location" and "Source".
   (Cell-Taxonomy.csv, fetched from a Google Sheet by fetch_schema_tables.yaml)

This script reconciles them only through the fallback chains in `_get`, which
return the first non-empty match. **That fails silently**: a vocabulary the
chain does not know yields an empty string rather than an error. This has
already bitten once — after the `refactoring` merge the Library Minimal
Metadata README shrank by 669 lines while its CSV *gained* rows, because every
field-name lookup resolved to "".

So: when wiring in a new schema, check its header against the chains below, and
sanity-check the generated output size. The chains are also order-dependent —
adding a name can change which column another schema reads.

Unifying this properly (an explicit per-schema column mapping, and a hard error
when a required logical field resolves to nothing) is agreed outstanding work.
"""

import csv
import argparse
import html as html_module
import os
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"


# ---------------------------------------------------------------------------
# CSV helpers
# ---------------------------------------------------------------------------

def find_csv(directory: Path) -> Path:
    """Find the primary schema CSV in a directory.

    Prefers files without 'upd' in the name; falls back to any CSV found.
    """
    csvs = sorted(directory.glob("*.csv"))
    if not csvs:
        raise FileNotFoundError(f"No CSV files found in {directory}")
    preferred = [p for p in csvs if "upd" not in p.name.lower()]
    return preferred[0] if preferred else csvs[0]


def read_csv(csv_path: str) -> tuple[list[str], list[dict]]:
    """Return (fieldnames, rows) from a CSV, handling BOM and stripping whitespace."""
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        fieldnames = [k.strip() for k in (reader.fieldnames or [])]
        rows = []
        for raw in reader:
            rows.append({k.strip(): (v or "").strip() for k, v in raw.items()})
    return fieldnames, rows


def _get(row: dict, *keys: str) -> str:
    """Return the first non-empty value matching any key (case-insensitive)."""
    lower = {k.lower(): v for k, v in row.items()}
    for key in keys:
        v = lower.get(key.lower(), "")
        if v:
            return v
    return ""


# Convenience wrappers for columns that have known name variants across CSVs.

def _field_name(row: dict) -> str:
    # The BICAN field tables name the field directly. A LinkML model sheet
    # (e.g. a schemasheets Slots tab) has no such column -- its identifier is
    # the slot, or the attribute for a class-scoped row. Those come last so a
    # BICAN table is never read through them.
    return _get(
        row,
        "Proposed BICAN Field Name",
        "Proposed BICAN Field",
        "BICAN Field Name",
        "LinkML Slot",
        "Attribute Name",
    )


TYPE_COLUMNS = ("Resource Type", "Record Type")   # the template's column, new and old name


def _linkml_class(row: dict) -> str:
    # The template's Resource Type (formerly Record Type) comes first: its LinkML
    # Class is empty for fields that are not in the model yet.
    return _get(row, *TYPE_COLUMNS, "LinkML Class", "LinkML Class Name")


def _is_template(rows: list[dict]) -> bool:
    return any(c in row for row in rows for c in TYPE_COLUMNS)


def _required(row: dict) -> bool:
    """The template has Required; the older tables have Nullable (inverted)."""
    if any(k.lower() == "required" for k in row):
        return _get(row, "Required").upper() == "TRUE"
    return _get(row, "Nullable", "nullable").upper() == "FALSE"


def _permissible_values(text: str) -> list[str]:
    """The template separates values with '|'; the older tables with ','."""
    sep = "|" if "|" in text else ","
    return [v.strip() for v in text.split(sep) if v.strip()]


# ---------------------------------------------------------------------------
# Shared grouping logic
# ---------------------------------------------------------------------------

def group_rows(rows: list[dict]) -> tuple[list[str], dict[str, list[dict]]]:
    """Group rows by LinkML Class. Returns (ordered_keys, groups)."""
    groups: dict[str, list[dict]] = {}
    for row in rows:
        name = _field_name(row)
        if not name:
            continue
        cls = _linkml_class(row)
        groups.setdefault(cls, []).append(row)
    if _is_template(rows):
        ordered_keys = list(groups)            # template: keep the table's order
    else:
        ordered_keys = sorted(groups.keys(), key=lambda k: ("" if k == "" else "~" + k))
    return ordered_keys, groups


def anchor_id(name: str) -> str:
    return name.strip().replace(" ", "-").replace("[", "").replace("]", "").lower()


def e(text: str) -> str:
    """HTML-escape a string."""
    return html_module.escape(text, quote=False)


def cell(text: str) -> str:
    """Escape a value for use inside a Markdown table cell."""
    return e(text).replace("|", "\\|")


# ---------------------------------------------------------------------------
# README section generation
# ---------------------------------------------------------------------------

def readme_markers(section_key: str = "") -> tuple[str, str]:
    """Start/end marker pair for a README section. A bare key reproduces the
    original single-section markers, so existing single-CSV schemas are unaffected."""
    suffix = f":{section_key}" if section_key else ""
    return f"<!-- schema-properties-start{suffix} -->", f"<!-- schema-properties-end{suffix} -->"


def build_readme_section(
    rows: list[dict],
    section_key: str = "",
    section_title: str = "Schema properties",
    description: str = "",
    status: str = "",
    version: str = "",
    owner: str = "",
    date: str = "",
    related_model_label: str = "",
    related_model_url: str = "",
    classes: list[dict] | None = None,
    columns_doc: str = "",
) -> str:
    """Return the Markdown for a '## <section_title>' section: one table per
    record type, with the record type's description when `classes` (the rows
    of the schema's Classes table) has it."""
    lines: list[str] = []
    readme_start, readme_end = readme_markers(section_key)
    class_info = {c.get("Class Name", ""): c for c in (classes or []) if c.get("Class Name")}

    def w(s: str) -> None:
        lines.append(s)

    ordered_keys, groups = group_rows(rows)

    w(readme_start + "\n")
    w(f"## {section_title}\n")
    w("*Auto-generated from CSV. Do not edit this section manually.*\n")

    meta_items = [("Status", status), ("Version", version), ("Owner", owner), ("Date", date)]
    active_meta = [(k, v) for k, v in meta_items if v]
    if active_meta:
        w("\n" + " &middot; ".join(f"**{k}:** {e(v)}" for k, v in active_meta) + "\n")

    if description:
        w(f"\n{e(description)}\n")

    if related_model_label and related_model_url:
        w(f"\n**Related LinkML model:** [{related_model_label}]({related_model_url})\n")

    if columns_doc:
        w(f"\nWhat the columns of the table mean: {columns_doc}\n")

    for cls in ordered_keys:
        if cls:
            w(f"\n### {cls}\n")
            cls_desc = class_info.get(cls, {}).get("Description", "")
            if cls_desc:
                w(f"\n{e(cls_desc)}\n")

        w("\n| Property | Type | Required | Description |\n")
        w("|----------|------|----------|-------------|\n")
        for row in groups[cls]:
            name = _field_name(row)
            dtype = _get(row, "Data Type") or "—"
            required = "yes" if _required(row) else "no"
            definition = _get(row, "Definition", "definition", "Description")
            w(f"| `{cell(name)}` | {cell(dtype)} | {required} | {cell(definition)} |\n")

    # Record types the fields link to but that are defined in another model.
    own = set(ordered_keys)
    others = [c for name, c in class_info.items() if name not in own]
    if others:
        w("\n### Record types from other models\n")
        w("\nLinked to from this schema; their fields are defined in their own model.\n")
        w("\n| Record type | Model | Description |\n")
        w("|-------------|-------|-------------|\n")
        for c in others:
            w(f"| {cell(c['Class Name'])} | {cell(c.get('Source Model', ''))} | {cell(c.get('Description', ''))} |\n")

    w("\n" + readme_end + "\n")
    return "".join(lines)


# ---------------------------------------------------------------------------
# Diagrams section
# ---------------------------------------------------------------------------

DIAGRAMS_START, DIAGRAMS_END = "<!-- schema-diagrams-start -->", "<!-- schema-diagrams-end -->"
PROCESS_DIR = "entity_process_diagrams"        # workflow ("purple box") diagrams, added by hand
RECORD_TYPES_PNG = "figures/record_types.png"  # drawn by scripts/build_linkml.py
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".svg", ".gif"}


def _diagram_title(path: Path) -> str:
    """'20240213_sequencing_workflow' / 'current_sequencing_workflow' -> 'Sequencing workflow'."""
    stem = re.sub(r"^(current|\d{6,8})[_-]", "", path.stem)
    return stem.replace("_", " ").replace("-", " ").strip().capitalize()


def build_diagrams_section(schema_dir: Path) -> str:
    """The '## Diagrams' section, from the files in the schema folder.

    - entity_process_diagrams/: the workflow diagrams. If some files are named
      current_*, only those are shown (the others are earlier versions). Images
      are shown; PDFs are linked. A caption can be put next to a diagram as
      <same name>.txt (a first line '# Title' sets the title); otherwise the
      title comes from the file name.
    - figures/record_types.png: the record type diagram, if the schema has a
      LinkML model (scripts/build_linkml.py draws it).
    With neither, the section only says where to put a diagram."""
    lines = [DIAGRAMS_START + "\n", "## Diagrams\n",
             "*Auto-generated from the files in this folder. Do not edit this section manually.*\n"]
    files = sorted(f for f in (schema_dir / PROCESS_DIR).glob("*")
                   if f.suffix.lower() in IMAGE_SUFFIXES | {".pdf"}) if (schema_dir / PROCESS_DIR).is_dir() else []
    current = [f for f in files if f.name.startswith("current_")]
    shown = current or files
    for f in shown:
        title = _diagram_title(f)
        rel = f"{PROCESS_DIR}/{f.name}"
        caption = f.with_suffix(".txt").read_text(encoding="utf-8").strip() if f.with_suffix(".txt").exists() else ""
        if caption.startswith("# "):                 # a first line '# Title' sets the title
            first, _, caption = caption.partition("\n")
            title = first[2:].strip()
            caption = caption.strip()
        lines.append(f"\n### {title}\n")
        if caption:
            lines.append("\n" + caption + "\n")
        if f.suffix.lower() == ".pdf":
            lines.append(f"\n[{title} (PDF)]({rel})\n")
        else:
            lines.append(f"\n![{title}]({rel})\n")
    if current and len(files) > len(current):
        lines.append(f"\nEarlier versions are in the `{PROCESS_DIR}/` folder of this schema.\n")
    if (schema_dir / RECORD_TYPES_PNG).exists():
        lines.append("\n### Record types and their links\n")
        lines.append("\nThe record types of this schema, the links between them (solid purple arrows, "
                     "with how many records a link may point to) and which record type is a kind of "
                     "which (dashed gray arrows). Dashed boxes are record types defined in other "
                     "models. Drawn from the LinkML model.\n")
        lines.append(f"\n![Record types of the schema and the links between them]({RECORD_TYPES_PNG})\n")
    if not shown and not (schema_dir / RECORD_TYPES_PNG).exists():
        lines.append(f"\n_No diagrams yet: put the workflow diagram in `{PROCESS_DIR}/`._\n")
    lines.append("\n" + DIAGRAMS_END + "\n")
    return "".join(lines)


def update_diagrams(readme_path: str, section_content: str) -> None:
    """Replace the Diagrams section, or put it right after the Overview (or
    before the first properties section, or before ## Changelog, or at the end)."""
    path = Path(readme_path)
    original = path.read_text(encoding="utf-8")
    if DIAGRAMS_START in original and DIAGRAMS_END in original:
        updated = re.sub(re.escape(DIAGRAMS_START) + r".*?" + re.escape(DIAGRAMS_END),
                         lambda _m: section_content.rstrip("\n"), original, flags=re.DOTALL)
    else:
        overview = re.search(r"^## Overview\b", original, flags=re.MULTILINE)
        after = overview.end() if overview else 0
        m = re.compile(r"^## |^<!-- schema-properties-start", re.MULTILINE).search(original, after) if overview \
            else re.search(r"^<!-- schema-properties-start|^## Changelog\b", original, flags=re.MULTILINE)
        at = m.start() if m else len(original)
        updated = original[:at].rstrip("\n") + "\n\n" + section_content + "\n" + original[at:]
    path.write_text(updated.rstrip("\n") + "\n", encoding="utf-8")


def readme_skeleton(title: str, status: str, version: str, date: str) -> str:
    """A new schema's README: the parts people write, then the generated sections."""
    return (f"# {title}\n\n"
            f"Document Status: _{status or 'Draft'}_\n\n"
            f"Version: {version or '0.1'}\n\n"
            f"Date Created: {date or 'TBD'}\n\n"
            "## Overview\n\n"
            "_To be written by the schema authors: what this schema describes and what it is "
            "for, and whether this is a first review or a revision (and what changed)._\n")


def update_readme(readme_path: str, section_content: str, section_key: str = "") -> None:
    """Insert or replace a Schema properties section in a README.md file.

    Sections are identified by section_key so multiple CSVs in the same
    folder (e.g. per-entity schemas) can each own a distinct section."""
    path = Path(readme_path)
    original = path.read_text(encoding="utf-8") if path.exists() else ""
    readme_start, readme_end = readme_markers(section_key)

    if readme_start in original and readme_end in original:
        # Replace between existing markers (inclusive)
        updated = re.sub(
            re.escape(readme_start) + r".*?" + re.escape(readme_end),
            lambda _match: section_content.rstrip("\n"),
            original,
            flags=re.DOTALL,
        )
    else:
        # Insert just before ## Changelog, or append if not found
        match = re.search(r"^## Changelog\b", original, flags=re.MULTILINE)
        if match:
            insert_at = match.start()
            updated = (
                original[:insert_at].rstrip("\n")
                + "\n\n"
                + section_content
                + "\n"
                + original[insert_at:]
            )
        else:
            updated = original.rstrip("\n") + "\n\n" + section_content

    path.write_text(updated, encoding="utf-8")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a 'Schema properties' README section from a BICAN schema CSV."
    )
    parser.add_argument(
        "input",
        help="Path to a schema CSV file, or a directory containing one (auto-discovers CSV and README.md).",
    )
    parser.add_argument("--description", default="", help="Short schema description")
    parser.add_argument("--status", default="", help="Document status (e.g. Approved BICAN Standard)")
    parser.add_argument("--version", default="", help="Schema version")
    parser.add_argument("--owner", default="", help="Schema owner(s)")
    parser.add_argument("--date", default="", help="Date created")
    parser.add_argument("--readme", default=None, help="README.md to create/update (auto-detected in directory mode)")
    parser.add_argument(
        "--section-key", default="",
        help="Identifies this CSV's README section when a folder has multiple CSVs sharing one README "
             "(e.g. one entity per CSV). Leave unset for single-CSV schemas.",
    )
    parser.add_argument(
        "--section-title", default="Schema properties",
        help="Heading for the README section (default: 'Schema properties'; "
             "set per-CSV, e.g. 'Person properties', for multi-CSV schemas).",
    )
    parser.add_argument(
        "--related-model-label", default="",
        help="Display name of a corresponding LinkML model in brain-bican/models, e.g. 'Library Generation Model'.",
    )
    parser.add_argument(
        "--related-model-url", default="",
        help="URL of the corresponding LinkML model's docs page. Both --related-model-label and "
             "--related-model-url must be set together.",
    )
    parser.add_argument(
        "--classes", default=None,
        help="The schema's Classes table (Class Name, Description, Source Model). "
             "Default: <csv stem>_Classes.csv next to the CSV, if it exists.",
    )
    parser.add_argument(
        "--diagrams", action="store_true",
        help="Also write the '## Diagrams' section from entity_process_diagrams/ and "
             "figures/record_types.png in the README's folder.",
    )
    parser.add_argument(
        "--title", default="",
        help="Title for a README that does not exist yet (default: the folder name).",
    )
    args = parser.parse_args()

    input_path = Path(args.input)

    # Resolve CSV path and apply directory-mode defaults
    if input_path.is_dir():
        schema_dir = input_path
        csv_path = find_csv(schema_dir)
        if not args.readme:
            readme = schema_dir / "README.md"
            if readme.exists():
                args.readme = str(readme)
    else:
        csv_path = input_path

    if not args.readme:
        sys.exit("error: --readme is required (or run in directory mode against a folder with a README.md)")

    print(f"Using CSV: {csv_path}", file=sys.stderr)

    _, rows = read_csv(str(csv_path))
    classes_path = Path(args.classes) if args.classes else csv_path.with_name(f"{csv_path.stem}_Classes.csv")
    classes = read_csv(str(classes_path))[1] if classes_path.exists() else None
    columns_doc = ""
    if _is_template(rows):
        rel = os.path.relpath(DOCS / "templates" / "README.md", Path(args.readme).resolve().parent)
        columns_doc = f"[BICAN schema template]({Path(rel).as_posix()})"

    readme = Path(args.readme)
    if not readme.exists():
        title = args.title or readme.parent.name.replace("-", " ")
        readme.write_text(readme_skeleton(title, args.status, args.version, args.date), encoding="utf-8")
        print(f"README created from the skeleton: {readme}", file=sys.stderr)

    section = build_readme_section(
        rows,
        section_key=args.section_key,
        section_title=args.section_title,
        description=args.description,
        status=args.status,
        version=args.version,
        owner=args.owner,
        date=args.date,
        related_model_label=args.related_model_label,
        related_model_url=args.related_model_url,
        classes=classes,
        columns_doc=columns_doc,
    )
    update_readme(args.readme, section, section_key=args.section_key)
    if args.diagrams:
        update_diagrams(args.readme, build_diagrams_section(readme.parent))
    print(f"README updated: {args.readme}", file=sys.stderr)


if __name__ == "__main__":
    main()
