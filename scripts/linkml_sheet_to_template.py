#!/usr/bin/env python3
"""Convert a schemasheets LinkML model sheet into the tabs of the BICAN schema template.

Input: a folder with one CSV per tab of the model sheet, named after the tab
(Classes.csv, Slots.csv, Relations.csv, ValueSets.csv, Schema.csv, Prefixes.csv,
Subsets.csv), each with the schemasheets header rows (the column names, then the
'>' row of metaslots and the '>' row of directives).

Output: the template tabs as CSVs, named as the Google Sheet tabs
(1_Instructions.csv, 2_Fields.csv, 3_Classes.csv, ...; the version is in the sheet's name only), with the
meaning of each column (from docs/templates/README.md) in row 2.

Columns are mapped by their metaslot (the '>' row), so a column whose metaslot
this script does not know stops it rather than being lost:
- annotations (inner_key k)  -> an "Annotation: <column name>" column;
- local_names                -> Aliases, as "<source>:<name>";
- slot / attribute           -> the field, LinkML Shared Field TRUE / FALSE;
- ignore                     -> kept only for the columns named in KEEP_IGNORED
  (Field, Notes, "... Mapping Names", Relations' Source); the rest is dropped and listed.
Relations: rows with a generic predicate ("slot" metaslot) go to the Relations
tab; rows with a specific one ("attribute" metaslot) are ordinary links and go
to the Fields tab, with the target class as their Data Type (template README,
Relations).

Usage:
    python3 scripts/linkml_sheet_to_template.py SHEET_DIR OUT_DIR --source-model "Cell Taxonomy (AIT)" \\
        [--version v0.1] [--annotation "AIT Location=Where the value is in the AIT file"]
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "docs" / "templates"
SEP = "|"


def snake_case(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def header(name: str) -> list[str]:
    with open(TEMPLATES / name, newline="", encoding="utf-8") as f:
        return next(csv.reader(f))


def column_meanings(section: str) -> dict[str, str]:
    """Column -> meaning, from the column table of a section of the template README."""
    text = (TEMPLATES / "README.md").read_text(encoding="utf-8")
    level = "##" if f"\n## {section}\n" in text else "###"
    body = text.split(f"\n{level} {section}\n", 1)[1].split("\n#", 1)[0]
    out = {}
    for line in body.splitlines():
        if not line.startswith("| **"):
            continue
        cells = [c.replace("\x00", "|").strip() for c in line.replace("\\|", "\x00").strip().strip("|").split("|")]
        meaning = re.sub(r"[`*]", "", re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", cells[1]))
        for name in re.findall(r"\*\*(.+?)\*\*", cells[0]):
            out[name] = meaning
    return out


def read_tab(path: Path) -> tuple[list[dict], dict[str, tuple[str, str]]]:
    """(rows, {column: (metaslot, directive)}) of a schemasheets tab CSV."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = [r for r in csv.reader(f)]
    head = [h.strip() for h in rows[0]]
    meta_rows = [r for r in rows[1:] if r and r[0].strip().startswith(">")]
    metaslots = [c.strip() for c in meta_rows[0]]
    metaslots[0] = metaslots[0].lstrip(">").strip()
    directives = [c.strip() for c in meta_rows[1]] if len(meta_rows) > 1 else [""] * len(head)
    spec = {h: (metaslots[i] if i < len(metaslots) else "", directives[i] if i < len(directives) else "")
            for i, h in enumerate(head) if h}
    data = [dict(zip(head, [c.strip() for c in r])) for r in rows[1 + len(meta_rows):] if any(c.strip() for c in r)]
    return data, spec


def tf(value: str) -> str:
    return "TRUE" if value.strip().upper() == "TRUE" else "FALSE"


SIMPLE = {   # metaslot -> template column (Fields / LinkML Fields)
    "description": "Description", "range": "Data Type", "required": "Required", "recommended": "Recommended",
    "multivalued": "Multivalued", "in_subset": "Subsets", "minimum_value": "Min Value", "maximum_value": "Max Value",
    "aliases": "Aliases", "pattern": "Pattern", "exact_mappings": "Exact Mappings",
    "close_mappings": "Close Mappings", "related_mappings": "Related Mappings",
}
DEFINITION_SOURCE = {"bke": "BKE taxonomy model", "ait": "AIT schema", "both": "AIT schema; BKE taxonomy model"}


class Converter:
    def __init__(self, source_model: str):
        self.source_model = source_model
        self.dropped: dict[str, set[str]] = {}
        self.annotations: list[str] = []          # "Annotation: <name>" columns, in order of appearance

    def drop(self, tab: str, column: str) -> None:
        self.dropped.setdefault(tab, set()).add(column)

    def annotation(self, column: str) -> str:
        name = f"Annotation: {column}"
        if name not in self.annotations:
            self.annotations.append(name)
        return name

    def element(self, tab: str, row: dict, spec: dict, out: dict, notes: list[str]) -> None:
        """Map the columns of one row that are not structural (class, slot, ...)."""
        local = {}
        for col, (meta, directive) in spec.items():
            value = row.get(col, "")
            if meta in SIMPLE:
                if value:
                    target = SIMPLE[meta]
                    out[target] = SEP.join(x for x in (out.get(target, ""), value) if x)
            elif meta == "annotations":
                out[self.annotation(col)] = value
            elif meta == "local_names":
                local[directive.split(":", 1)[1].strip()] = value
            elif meta == "ignore":
                if col == "Notes":
                    if value:
                        notes.insert(0, value)
                elif col.endswith("Mapping Names"):
                    if value:
                        notes.append(f"{col[:-len(' Names')]}: {value}")
                elif col not in ("Field", "Source"):
                    self.drop(tab, col)
            elif value and meta not in ("class", "slot", "attribute", "inverse", "is_a", "mixins", "abstract"):
                sys.exit(f"{tab}: column {col!r} (metaslot {meta!r}) has values, and the template has no "
                         "column for it")
        if local.get("local_name_value"):
            alias = f"{local.get('local_name_source', '')}:{local['local_name_value']}"
            out["Aliases"] = SEP.join(x for x in (alias, out.get("Aliases", "")) if x)

    def field(self, tab: str, row: dict, spec: dict, cls: str, name: str, shared: bool,
              source: str = "") -> dict:
        out = {"Record Type": cls, "BICAN Field Name": row.get("Field") or name, "LinkML Class": cls,
               "LinkML Shared Field": "TRUE" if shared else "FALSE"}
        notes: list[str] = []
        self.element(tab, row, spec, out, notes)
        if snake_case(out["BICAN Field Name"]) != name:
            out["LinkML Slot Name"] = name
        for c in ("Required", "Multivalued"):
            out[c] = tf(out.get(c, ""))
        out["Recommended"] = "TRUE" if out.get("Recommended", "").upper() == "TRUE" else ""
        out["Notes"] = "; ".join(notes)
        out["Definition Source"] = DEFINITION_SOURCE.get(source, source)
        return out

    def convert(self, sheet: Path) -> dict[str, list[dict]]:
        slots, slot_spec = read_tab(sheet / "Slots.csv")
        rels, rel_spec = read_tab(sheet / "Relations.csv")
        classes, class_spec = read_tab(sheet / "Classes.csv")
        col = {meta: c for c, (meta, _) in slot_spec.items()}
        rcol = {meta: c for c, (meta, _) in rel_spec.items()}
        ccol = {meta: c for c, (meta, _) in class_spec.items()}

        fields = []
        for r in slots:
            slot, attr = r.get(col.get("slot", ""), ""), r.get(col.get("attribute", ""), "")
            fields.append(self.field("Slots", r, slot_spec, r[col["class"]], slot or attr, bool(slot)))

        relations = []
        for r in rels:
            general, specific = r.get(rcol.get("slot", ""), ""), r.get(rcol.get("attribute", ""), "")
            source = r.get("Source", "")
            if specific:          # a link specific to its class: an ordinary field
                fields.append(self.field("Relations", r, rel_spec, r[rcol["class"]], specific, False, source))
                continue
            out = {"Class": r.get(rcol["class"], ""), "Relation": general,
                   "Inverse": r.get(rcol.get("inverse", ""), "")}
            notes: list[str] = []
            self.element("Relations", r, rel_spec, out, notes)
            out["Target Class"] = out.pop("Data Type", "")
            if out["Class"]:
                for c in ("Required", "Multivalued"):
                    out[c] = tf(out.get(c, ""))
            out["Notes"] = "; ".join(notes)
            out["Definition Source"] = DEFINITION_SOURCE.get(source, source)
            relations.append(out)
        # fields of a class together, in the order the classes first appear
        order = list(dict.fromkeys(f["Record Type"] for f in fields))
        fields.sort(key=lambda f: order.index(f["Record Type"]))

        class_rows, linkml_classes = [], []
        for r in classes:
            name = r[ccol["class"]]
            out: dict = {}
            notes: list[str] = []
            self.element("Classes", r, class_spec, out, notes)
            class_rows.append({"Class Name": name, "Description": out.get("Description", ""),
                               "Parent Class": r.get(ccol.get("is_a", ""), ""),
                               "Source Model": self.source_model, "Notes": "; ".join(notes)})
            extra = {"Class Name": name, "Mixins": r.get(ccol.get("mixins", ""), ""),
                     "Abstract": "TRUE" if r.get(ccol.get("abstract", ""), "").upper() == "TRUE" else "",
                     "Aliases": out.get("Aliases", ""), "Exact Mappings": out.get("Exact Mappings", ""),
                     "Close Mappings": out.get("Close Mappings", "")}
            if any(v for k, v in extra.items() if k != "Class Name"):
                linkml_classes.append(extra)
            unknown = {"in_subset", "class_uri"} & {m for c, (m, _) in class_spec.items() if r.get(c)}
            if unknown:
                sys.exit(f"Classes: {name} uses {sorted(unknown)}, which the template has no column for")
            if out.get("Subsets") or out.get("Related Mappings"):
                sys.exit(f"Classes: {name} has subsets or related mappings, which the template has no column for")

        enums, enum_spec = read_tab(sheet / "ValueSets.csv")
        ecol = {meta: c for c, (meta, _) in enum_spec.items()}
        for e in enums:
            extra_cols = [c for c, (m, _) in enum_spec.items() if m in ("title", "meaning") and e.get(c)]
            if extra_cols:
                sys.exit(f"ValueSets: {e} uses {extra_cols}, which the template has no column for")
        schema, sspec = read_tab(sheet / "Schema.csv")
        scol = {meta: c for c, (meta, _) in sspec.items()}
        prefixes, pspec = read_tab(sheet / "Prefixes.csv")
        pcol = {meta: c for c, (meta, _) in pspec.items()}
        subsets, subspec = read_tab(sheet / "Subsets.csv")
        sucol = {meta: c for c, (meta, _) in subspec.items()}
        return {
            "fields": fields, "classes": class_rows, "relations": relations, "linkml_classes": linkml_classes,
            "schema": [{"Schema Name": s[scol["schema"]], "Title": s.get(scol.get("title", ""), ""),
                        "Description": s.get(scol.get("description", ""), ""), "URI": s.get(scol.get("id", ""), ""),
                        "Default Prefix": s.get(scol.get("default_prefix", ""), ""),
                        "Imports": s.get(scol.get("imports", ""), "")} for s in schema],
            "prefixes": [{"Prefix": p[pcol["prefix"]], "URI": p[pcol["prefix_reference"]]} for p in prefixes],
            "subsets": [{"Subset": x[sucol["subset"]], "Description": x.get(sucol.get("description", ""), "")}
                        for x in subsets],
            "enums": [{"Enum": e[ecol["enum"]], "Value": e.get(ecol.get("permissible_value", ""), ""),
                       "Description": e.get(ecol.get("description", ""), "")} for e in enums],
        }


def write(path: Path, columns: list[str], rows: list[dict], meanings: dict[str, str]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=columns, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerow({c: meanings.get(c, "") for c in columns})     # row 2: what the columns mean
        w.writerows(rows)


def with_annotations(columns: list[str], annotations: list[str], after: str) -> list[str]:
    i = columns.index(after) + 1
    return columns[:i] + annotations + columns[i:]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sheet", type=Path, help="folder with the model sheet's tabs as CSVs")
    ap.add_argument("out", type=Path, help="folder for the template tabs")
    ap.add_argument("--source-model", required=True, help="Source Model of the classes, e.g. 'Cell Taxonomy (AIT)'")
    ap.add_argument("--version", default="v0.1", help="version shown in the instructions (default v0.1)")
    ap.add_argument("--annotation", action="append", default=[],
                    help="'<column>=<meaning>' for the row 2 of an annotation column (repeatable)")
    args = ap.parse_args()

    conv = Converter(args.source_model)
    t = conv.convert(args.sheet)
    ann_meanings = {f"Annotation: {k.strip()}": v.strip() for k, v in (a.split("=", 1) for a in args.annotation)}
    fields_ann = [a for a in conv.annotations if any(f.get(a) for f in t["fields"])]
    rel_ann = [a for a in conv.annotations if any(r.get(a) for r in t["relations"])]

    m = {s: column_meanings(s) for s in ("Fields", "LinkML Fields", "Classes", "Relations", "LinkML Classes",
                                          "LinkML Schema", "LinkML Prefixes", "LinkML Subsets", "LinkML Enums")}
    for d in m.values():          # "Min Value / Max Value" style rows name several columns
        d.update(ann_meanings)
    v = args.version
    args.out.mkdir(parents=True, exist_ok=True)
    fields_cols = with_annotations(header("BICAN_Schema_Template.csv"), fields_ann, "Subsets")
    rel_cols = with_annotations(header("BICAN_Relations_Template.csv"), rel_ann, "Description")
    write(args.out / "2_Fields.csv", fields_cols, t["fields"], m["Fields"])
    write(args.out / "3_Classes.csv", header("BICAN_Classes_Template.csv"), t["classes"], m["Classes"])
    write(args.out / "4_Relations.csv", rel_cols, t["relations"], m["Relations"])
    write(args.out / "5_LinkML_Fields.csv", header("BICAN_LinkML_Fields_Template.csv"), t["fields"],
          m["LinkML Fields"])
    for i, (name, key) in enumerate([("Classes", "linkml_classes"), ("Schema", "schema"), ("Prefixes", "prefixes"),
                                     ("Subsets", "subsets"), ("Enums", "enums")], start=6):
        write(args.out / f"{i}_LinkML_{name}.csv", header(f"BICAN_LinkML_{name}_Template.csv"), t[key],
              m[f"LinkML {name}"])

    title = t["schema"][0]["Title"] if t["schema"] else args.source_model
    with open(args.out / "1_Instructions.csv", "w", newline="", encoding="utf-8") as f:
        lines = [
            f"{title}: draft {v} for review",
            'The tabs to review come first; the tabs whose name starts with "LinkML" come after them and '
            "don't need review.",
            f'What to review: the "Fields" tab, one row per field. For each field, check that the '
            "description says what the field means, and that the data type, required/recommended and "
            "multivalued are right. The second row of each tab says what its columns mean.",
            f'How to comment: write in your own "Review: <your name>" column at the end of the "Fields" '
            "tab, on the row you comment on. To propose a missing field, write it on a row with the Record "
            "Type it belongs to. If you have no column yet, ask us to add one.",
            'The "Classes" and "Relations" tabs are for context: the record types the fields belong to, and '
            "the generic links between them.",
            'The "LinkML Fields" tab holds the rest of each field\'s description (LinkML names, '
            'identifiers, aliases, mappings): row N there is the same field as row N in "Fields". The '
            'other "LinkML" tabs are needed only to generate the LinkML model.',
            "Column meanings are also in docs/templates/README.md of brain-bican/metadata-schemas (draft).",
        ]
        rows = []
        for line in lines:          # a blank row between paragraphs, for reading
            rows += [[line], [""]]
        csv.writer(f, lineterminator="\n").writerows(rows[:-1])

    print(f"{len(t['fields'])} fields in {len({f['Record Type'] for f in t['fields']})} classes; "
          f"classes {len(t['classes'])} (LinkML Classes {len(t['linkml_classes'])}); relations {len(t['relations'])}; "
          f"enum values {len(t['enums'])}; subsets {len(t['subsets'])}; prefixes {len(t['prefixes'])}")
    print("annotation columns:", ", ".join(conv.annotations) or "none")
    for tab, cols in conv.dropped.items():
        print(f"dropped from {tab}: {', '.join(sorted(cols))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
