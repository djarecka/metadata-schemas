#!/usr/bin/env python3
"""Convert a NIMP-aligned schema table to the BICAN schema template.

Writes two CSVs, the Fields and LinkML Fields tabs of the template
(docs/templates/BICAN_Schema_Template.csv and BICAN_LinkML_Fields_Template.csv;
columns explained in docs/templates/README.md). Row N of one is the same field
as row N of the other. Conversion rules:

- ``LinkML Class``        -> ``Record Type`` (Fields). In the NIMP-aligned
                             tables it is a readable name (``Dissociated Cell
                             Sample``), not the name of a class in the LinkML
                             model, so the LinkML Fields ``LinkML Class`` is left
                             empty (= not modeled yet)
- ``LinkML Slot Name``    -> also a readable name there (``cell prep type``):
                             kept in ``Notes``, LinkML Fields ``LinkML Slot Name``
                             left empty
- ``NIMP Variable Name``  -> appended to ``Aliases`` as ``NIMP:<name>``
- ``Nullable``            -> ``Required``, value inverted (TRUE <-> FALSE)
- ``NIMP Resource Subgroup``, ``NIMP Display Name`` -> dropped
- the second row, which explains each column, is dropped
- template columns the source does not have are left empty

Anything unexpected (an unknown column, a Nullable value that is not
TRUE/FALSE/empty) stops the conversion instead of being guessed at.

Usage:
    python3 scripts/convert_to_template.py docs/schemas/X/X.csv          # X_Fields.csv, X_LinkML_Fields.csv next to it
    python3 scripts/convert_to_template.py IN.csv -o OUT_DIR
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "docs" / "templates"
FIELDS_TEMPLATE = TEMPLATES / "BICAN_Schema_Template.csv"
LINKML_FIELDS_TEMPLATE = TEMPLATES / "BICAN_LinkML_Fields_Template.csv"

# Source columns copied unchanged into the template column of the same name.
COPIED = [
    "BICAN Field Name", "BICAN UUID", "Description", "Data Type", "Permissible Values",
    "Statistical Variable Type", "Min Value", "Max Value", "Unit", "Subsets", "NHash ID",
]
# Source columns consumed by a rule, or deliberately dropped.
HANDLED = {"Aliases", "NIMP Variable Name", "Nullable", "LinkML Class", "LinkML Slot Name",
           "NIMP Resource Subgroup", "NIMP Display Name"}

INVERT = {"TRUE": "FALSE", "FALSE": "TRUE", "": ""}


class ConversionError(Exception):
    pass


def template_columns(path: Path) -> list[str]:
    with path.open(newline="", encoding="utf-8") as fh:
        return next(csv.reader(fh))


def is_explanation_row(row: dict) -> bool:
    """The NIMP-aligned tables carry a row explaining each column, not a field."""
    return row.get("Nullable", "").strip() == "Are null values allowed"


def convert_row(row: dict, line: int) -> dict:
    out = {col: (row.get(col) or "").strip() for col in COPIED}

    aliases = [a.strip() for a in (row.get("Aliases") or "").split("|") if a.strip()]
    nimp = (row.get("NIMP Variable Name") or "").strip()
    if nimp:
        aliases.append(f"NIMP:{nimp}")
    out["Aliases"] = "|".join(aliases)

    nullable = (row.get("Nullable") or "").strip().upper()
    if nullable not in INVERT:
        raise ConversionError(f"line {line}: Nullable is {row.get('Nullable')!r}, expected TRUE, FALSE or empty")
    out["Required"] = INVERT[nullable]

    out["Record Type"] = (row.get("LinkML Class") or "").strip()
    slot = (row.get("LinkML Slot Name") or "").strip()
    out["Notes"] = f"LinkML Slot Name in the NIMP-aligned table: {slot}" if slot else ""
    return out


def convert(src: Path) -> tuple[list[dict], int]:
    with src.open(newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        unknown = [c for c in reader.fieldnames or [] if c not in COPIED and c not in HANDLED]
        if unknown:
            raise ConversionError(f"columns with no conversion rule: {', '.join(unknown)}")
        rows, skipped = [], 0
        for line, row in enumerate(reader, start=2):
            if is_explanation_row(row):
                skipped += 1
                continue
            rows.append(convert_row(row, line))
    return rows, skipped


def write(path: Path, columns: list[str], rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows({c: r.get(c, "") for c in columns} for r in rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv", type=Path, help="NIMP-aligned schema table")
    parser.add_argument("-o", "--out-dir", type=Path, help="where to write (default: next to the input)")
    args = parser.parse_args()

    try:
        rows, skipped = convert(args.csv)
    except ConversionError as exc:
        print(f"error: {args.csv}: {exc}", file=sys.stderr)
        return 1

    out_dir = args.out_dir or args.csv.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    fields_path = out_dir / f"{args.csv.stem}_Fields.csv"
    linkml_fields_path = out_dir / f"{args.csv.stem}_LinkML_Fields.csv"
    write(fields_path, template_columns(FIELDS_TEMPLATE), rows)
    write(linkml_fields_path, template_columns(LINKML_FIELDS_TEMPLATE), rows)

    print(f"{args.csv} -> {fields_path.name}, {linkml_fields_path.name}: {len(rows)} fields, "
          f"{skipped} explanation row(s) dropped")
    named = sum(bool(r["Notes"]) for r in rows)
    print(f"  LinkML Class and LinkML Slot Name left empty (the source has readable names, not model names); "
          f"{named} source slot name(s) kept in Notes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
