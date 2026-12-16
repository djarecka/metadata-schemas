#!/usr/bin/env python3
"""Build the LinkML model of a schema in the BICAN template, and draw its record type diagram.

Reads the tables published by fetch_schema_table.py (the joined Fields + LinkML
Fields table, Classes, Relations) and downloads the LinkML tabs named in the
schema's config file::

    linkml:
      fields: Patch-seq.csv                 # published tables in docs/schemas/<schema_name>/
      classes: Patch-seq_Classes.csv
      relations: Patch-seq_Relations.csv
      tabs:                                 # the sheet's LinkML tabs (not published)
        classes: {name: LinkML Classes, gid: "..."}
        schema: {name: LinkML Schema, gid: "..."}
        prefixes: {name: LinkML Prefixes, gid: "..."}
        subsets: {name: LinkML Subsets, gid: "..."}
        enums: {name: LinkML Enums, gid: "..."}
      diagram: figures/record_types.png     # written in docs/schemas/<schema_name>/

The template's rules (docs/templates/README.md): rows with an empty LinkML Class
are not modeled yet and are left out; an empty LinkML Slot Name is the BICAN
Field Name in snake_case; LinkML Shared Field TRUE makes a schema-level slot,
otherwise a class attribute. A relation of the Relations tab is a schema-level
slot (defined by its row with an empty Class, or by an imported model), which
the classes use through slot_usage. An alias with a
resource prefix (`AIT:index`) is the field's name in that resource, a LinkML
local name; one without a prefix stays an alias. The YAML is built with
schemasheets; slots that an imported model already defines are removed (as
bkbit's bican_fix does).

The YAML goes to build/<schema_name>/ (not published here: the LinkML model
lives in brain-bican/models). The diagram shows the record types this schema
defines, their links and which is a kind of which; colors follow the BICAN
workflow ("purple box") diagram, by what each record type is a kind of.

Needs: schemasheets, linkml, and Graphviz (`dot`).

Usage:
    python3 scripts/build_linkml.py --schema Patch-seq --imports ../models/linkml-schema
"""

from __future__ import annotations

import argparse
import csv
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_schema_table as fetch  # noqa: E402

ROOT = fetch.ROOT
LINKML_TABS = ("classes", "schema", "prefixes", "subsets", "enums")


def snake_case(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def tf(value: str) -> str:
    return "TRUE" if value.strip().upper() == "TRUE" else ""


def read_published(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def read_linkml_tab(cfg: dict, tab: dict) -> list[dict]:
    rows, _ = fetch.read_tab(cfg, tab, tab.get("description_row", cfg.get("description_row", False)))
    header = rows[0]
    return [dict(zip(header, r + [""] * (len(header) - len(r)))) for r in rows[1:] if any(c.strip() for c in r)]


# --- schemasheets input ------------------------------------------------------------------------

def write_tsv(path: Path, columns: list[str], metaslots: list[str], directives: list[str], rows: list[dict]) -> None:
    """columns: TSV header; metaslots/directives: the two schemasheets '>' rows."""
    with path.open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(columns)
        w.writerow(["> " + metaslots[0]] + metaslots[1:])
        w.writerow([">"] + directives[1:])
        for row in rows:
            w.writerow([row.get(c, "") for c in columns])


def write_schemasheets(tsv: Path, fields: list[dict], classes: list[dict], relations: list[dict],
                       linkml: dict[str, list[dict]]) -> tuple[list[dict], list[dict]]:
    """Write the schemasheets TSVs. Returns (modeled fields, fields left out)."""
    skipped = [r for r in fields if not r.get("LinkML Class")]
    rows = [r for r in fields if r.get("LinkML Class")]
    for r in rows:
        r["_slot"] = r.get("LinkML Slot Name") or snake_case(r["BICAN Field Name"])
    annotation_cols = [c for c in (fields[0] if fields else {}) if c.startswith("Annotation:")]
    enum_names = {e["Enum"] for e in linkml["enums"]}

    spec = {   # TSV column -> (metaslot, directive)
        "class": ("class", ""), "slot": ("slot", ""), "attribute": ("attribute", ""),
        "description": ("description", ""), "range": ("range", ""),
        "required": ("required", ""), "recommended": ("recommended", ""), "multivalued": ("multivalued", ""),
        "minimum_value": ("minimum_value", ""), "maximum_value": ("maximum_value", ""),
        "aliases": ("aliases", 'internal_separator: "|"'), "in_subset": ("in_subset", 'internal_separator: "|"'),
        "pattern": ("pattern", ""),
        "exact_mappings": ("exact_mappings", 'internal_separator: "|"'),
        "close_mappings": ("close_mappings", 'internal_separator: "|"'),
        "related_mappings": ("related_mappings", 'internal_separator: "|"'),
        "title": ("title", ""),
        "unit": ("annotations", "inner_key: unit"),
        "example": ("annotations", "inner_key: example"),
        "statistical_variable_type": ("annotations", "inner_key: statistical_variable_type"),
        "bican_uuid": ("annotations", "inner_key: bican_uuid"),
        "nhash_id": ("annotations", "inner_key: nhash_id"),
        "permissible_values": ("annotations", "inner_key: permissible_values"),
    }
    for c in annotation_cols:
        key = snake_case(c[len("Annotation:"):])
        spec[key] = ("annotations", f"inner_key: {key}")

    def slot_row(r: dict) -> dict:
        shared = tf(r.get("LinkML Shared Field", "")) == "TRUE"
        out = {
            "class": r["LinkML Class"],
            "slot": r["_slot"] if shared else "", "attribute": "" if shared else r["_slot"],
            "description": r.get("Description", ""), "range": r.get("Data Type", ""),
            "required": r.get("Required", ""), "recommended": r.get("Recommended", ""),
            "multivalued": r.get("Multivalued", ""),
            "minimum_value": r.get("Min Value", ""), "maximum_value": r.get("Max Value", ""),
            "aliases": r.get("Aliases", ""), "in_subset": r.get("Subsets", ""),
            "pattern": r.get("Pattern", ""), "exact_mappings": r.get("Exact Mappings", ""),
            "close_mappings": r.get("Close Mappings", ""), "related_mappings": r.get("Related Mappings", ""),
            "title": r["BICAN Field Name"] if r["BICAN Field Name"] != r["_slot"] else "",
            "unit": r.get("Unit", ""), "example": r.get("Data Example", ""),
            "statistical_variable_type": r.get("Statistical Variable Type", ""),
            "bican_uuid": r.get("BICAN UUID", ""), "nhash_id": r.get("NHash ID", ""),
            # an enum's values are in the LinkML Enums tab; a free-text list stays an annotation
            "permissible_values": "" if r.get("Data Type") in enum_names else r.get("Permissible Values", ""),
        }
        for c in annotation_cols:
            out[snake_case(c[len("Annotation:"):])] = r.get(c, "")
        return out

    cols = list(spec)
    write_tsv(tsv / "Slots.tsv", cols, [spec[c][0] for c in cols], [spec[c][1] for c in cols],
              [slot_row(r) for r in rows])

    # Relations: schema-level slots. A row with an empty Class defines the slot; the
    # class rows become slot_usage.
    rel_annotation_cols = [c for c in (relations[0] if relations else {}) if c.startswith("Annotation:")]
    rel_rows = []
    for r in relations:
        targets = r.get("Target Class", "")
        many = "|" in targets
        out = {"class": r.get("Class", ""), "slot": r["Relation"], "description": r.get("Description", ""),
               "range": "" if many else targets, "any_of": targets if many else "",
               "required": r.get("Required", ""), "recommended": r.get("Recommended", ""),
               "multivalued": r.get("Multivalued", ""), "inverse": r.get("Inverse", ""),
               "in_subset": r.get("Subsets", ""),
               "exact_mappings": r.get("Exact Mappings", "") or r.get("Mappings", "")}
        for c in rel_annotation_cols:
            out[snake_case(c[len("Annotation:"):])] = r.get(c, "")
        rel_rows.append(out)
    rspec = {"class": ("class", ""), "slot": ("slot", ""), "description": ("description", ""), "range": ("range", ""), "any_of": ("any_of", "inner_key: range"),
             "required": ("required", ""), "recommended": ("recommended", ""), "multivalued": ("multivalued", ""),
             "inverse": ("inverse", ""), "in_subset": ("in_subset", 'internal_separator: "|"'),
             "exact_mappings": ("exact_mappings", 'internal_separator: "|"')}
    for c in rel_annotation_cols:
        key = snake_case(c[len("Annotation:"):])
        rspec[key] = ("annotations", f"inner_key: {key}")
    rcols = list(rspec)
    write_tsv(tsv / "Relations.tsv", rcols, [rspec[c][0] for c in rcols], [rspec[c][1] for c in rcols], rel_rows)

    extra = {c["Class Name"]: c for c in linkml["classes"]}
    unknown = set(extra) - {c["Class Name"] for c in classes}
    if unknown:
        raise fetch.ConfigError(f"LinkML Classes rows for classes not in the Classes tab: {sorted(unknown)}")
    used = {r["LinkML Class"] for r in rows}
    own_models = {c.get("Source Model", "") for c in classes if c["Class Name"] in used}
    if len(own_models) != 1:
        raise fetch.ConfigError(f"the fields belong to classes of several models: {sorted(own_models)}")
    def class_row(c: dict) -> dict:
        x = extra.get(c["Class Name"], {})
        return {"class": c["Class Name"], "description": c.get("Description", ""), "is_a": c.get("Parent Class", ""),
                "mixins": x.get("Mixins", ""), "abstract": tf(x.get("Abstract", "")), "aliases": x.get("Aliases", ""),
                "exact_mappings": x.get("Exact Mappings", ""), "close_mappings": x.get("Close Mappings", "")}
    class_rows = [class_row(c) for c in classes if c.get("Source Model", "") in own_models]
    ccols = ["class", "description", "is_a", "mixins", "abstract", "aliases", "exact_mappings", "close_mappings"]
    sep = 'internal_separator: "|"'
    write_tsv(tsv / "Classes.tsv", ccols, ccols, ["", "", "", sep, "", sep, sep, sep], class_rows)

    if len(linkml["schema"]) != 1:
        raise fetch.ConfigError(f"the LinkML Schema tab must have one row, it has {len(linkml['schema'])}")
    s = linkml["schema"][0]
    scols = ["schema", "id", "title", "description", "default_prefix", "imports"]
    write_tsv(tsv / "Schema.tsv", scols, scols, ["", "", "", "", "", 'internal_separator: "|"'],
              [{"schema": s["Schema Name"], "id": s["URI"], "title": s["Title"], "description": s["Description"],
                "default_prefix": s["Default Prefix"], "imports": s["Imports"]}])
    write_tsv(tsv / "Prefixes.tsv", ["prefix", "uri"], ["prefix", "prefix_reference"], ["", ""],
              [{"prefix": p["Prefix"], "uri": p["URI"]} for p in linkml["prefixes"]])
    write_tsv(tsv / "Subsets.tsv", ["subset", "description"], ["subset", "description"], ["", ""],
              [{"subset": x["Subset"], "description": x["Description"]} for x in linkml["subsets"]])
    write_tsv(tsv / "Enums.tsv", ["enum", "value", "description"],
              ["enum", "permissible_value", "description"], ["", "", ""],
              [{"enum": e["Enum"], "value": e["Value"], "description": e["Description"]} for e in linkml["enums"]])
    return rows, skipped


PREFIXED = re.compile(r"^([A-Za-z][A-Za-z0-9_]*):(.+)$")


def aliases_to_local_names(schema) -> None:
    """An alias written 'SOURCE:name' is the element's name in SOURCE: a LinkML local
    name. One without a prefix (or a second one from the same source) stays an alias."""
    from linkml_runtime.linkml_model.meta import LocalName

    elements = list(schema.classes.values()) + list(schema.slots.values())
    for c in schema.classes.values():
        elements += list(c.attributes.values()) + list(c.slot_usage.values())
    for el in elements:
        keep = []
        for alias in el.aliases or []:
            m = PREFIXED.match(alias)
            if m and m.group(1) not in el.local_names:
                el.local_names[m.group(1)] = LocalName(local_name_source=m.group(1), local_name_value=m.group(2))
            else:
                keep.append(alias)
        el.aliases = keep


def build_yaml(tsv: Path, build: Path) -> Path:
    from linkml_runtime.dumpers import yaml_dumper
    from linkml_runtime.utils.schemaview import SchemaView
    from schemasheets.schemamaker import SchemaMaker

    schema = SchemaMaker().create_schema([str(p) for p in sorted(tsv.glob("*.tsv"))])
    aliases_to_local_names(schema)
    imported = set()
    for imp in schema.imports:
        if (build / f"{imp}.yaml").exists():
            imported |= set(SchemaView(str(build / f"{imp}.yaml")).all_slots())
    for slot in set(schema.slots) & imported:
        del schema.slots[slot]
    path = build / f"{schema.name}.yaml"
    yaml_dumper.dump(schema, str(path))
    return path


# --- the record type diagram -------------------------------------------------------------------

PURPLE, BLUE, LIGHT, ORANGE, YELLOW, GREY = "#7030a0", "#4472c4", "#c9d9f5", "#ed7d31", "#ffe699", "#ececec"
LINK = "#6B2FA0"
EXCLUDE = {"ProvEntity", "named thing"}
# (what the record type is a kind of, fill, font, legend) -- the first match wins
KINDS = [
    ({"material sample"}, PURPLE, "white", "specimen"),
    ({"DigitalAsset", "dataset"}, BLUE, "white", "file"),
    ({"FeatureSet"}, LIGHT, "black", "feature set"),
    ({"ProvEntity"}, ORANGE, "white", "other derived record"),
]


def draw(yaml_path: Path, png: Path) -> None:
    from linkml_runtime.utils.schemaview import SchemaView

    sv = SchemaView(str(yaml_path))
    own = sorted(sv.all_classes(imports=False))
    allc = set(sv.all_classes())

    def kind(c: str):
        ancestors = set(sv.class_ancestors(c))
        if "cell_taxonomy" in (sv.get_class(c).from_schema or ""):
            return YELLOW, "black", "taxonomy"
        for names, fill, font, label in KINDS:
            if ancestors & names:
                return fill, font, label
        return GREY, "black", "other"

    def links(c: str):
        cl = sv.get_class(c)
        res = []
        for s in dict.fromkeys(list(cl.attributes) + list(cl.slot_usage)):
            ind = sv.induced_slot(s, c)
            targets = [ind.range] if ind.range in allc else [a.range for a in (ind.any_of or []) if a.range in allc]
            res += [(s, t, ind.required, ind.multivalued) for t in targets if t not in EXCLUDE]
        return res

    nodes, body, used_kinds = set(own), [], {}
    for c in own:
        for s, t, req, mv in links(c):
            card = ("1" if req else "0") + ("..*" if mv else ("" if req else "..1"))
            body.append(f'"{c}" -> "{t}" [label=<<B>{html.escape(s)}</B><BR/>{card}>, fontsize=11, '
                        f'color="{LINK}", fontcolor="{LINK}", penwidth=2];')
            nodes.add(t)
        parent = sv.get_class(c).is_a
        if parent and parent not in EXCLUDE:
            body.append(f'"{c}" -> "{parent}" [arrowhead=empty, arrowsize=1.3, style=dashed, color="#888888", '
                        f'label="is a", fontsize=11, fontcolor="#777777"];')
            nodes.add(parent)
    node_lines = []
    for c in sorted(nodes - EXCLUDE):
        if c in own:
            fill, font, label = kind(c)
            used_kinds[label] = (fill, font)
            node_lines.append(f'"{c}" [shape=box, style="rounded,filled", color="#555555", '
                              f'fillcolor="{fill}", fontcolor="{font}"];')
        else:
            node_lines.append(f'"{c}" [shape=box, style="rounded,dashed", color="#888888", fontcolor="#555555"];')

    order = ["specimen", "file", "feature set", "taxonomy", "other derived record", "other"]
    colours = "".join(f'<TD BGCOLOR="{used_kinds[k][0]}"><FONT COLOR="{used_kinds[k][1]}">  {html.escape(k)}  </FONT></TD>'
                      for k in order if k in used_kinds)
    legend = ('legend [shape=plain, label=<<TABLE BORDER="0" CELLSPACING="4">'
              f'<TR><TD ALIGN="LEFT"><FONT COLOR="{LINK}"><B>solid purple arrow</B></FONT>: a link (a field '
              'pointing to another record type), with how many it may point to</TD></TR>'
              '<TR><TD ALIGN="LEFT"><FONT COLOR="#777777"><B>dashed gray arrow</B></FONT>: is a (kind of)</TD></TR>'
              '<TR><TD ALIGN="LEFT"><FONT COLOR="#777777">dashed box</FONT>: record type from another model</TD></TR>'
              f'<TR><TD ALIGN="LEFT"><TABLE BORDER="0" CELLSPACING="2"><TR>{colours}</TR></TABLE></TD></TR>'
              '</TABLE>>];')
    dot = ('digraph G { graph [rankdir=BT, fontname="Helvetica", nodesep=0.4, ranksep=0.6, dpi=150]; '
           'node [fontname="Helvetica", fontsize=12]; edge [fontname="Helvetica", color="#444444"];\n'
           + "\n".join(node_lines + body + [legend]) + "\n}\n")
    png.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["dot", "-Tpng", "-o", str(png)], input=dot.encode(), check=True)


# --- main ----------------------------------------------------------------------------------------

def build_schema(cfg: dict, imports: Path | None) -> None:
    name = cfg["schema_name"]
    spec = cfg.get("linkml")
    if not isinstance(spec, dict):
        raise fetch.ConfigError(f"{cfg['_path']}: no 'linkml' section")
    tabs = spec.get("tabs", {})
    missing = [t for t in LINKML_TABS if not (isinstance(tabs.get(t), dict) and tabs[t].get("gid"))]
    if missing:
        raise fetch.ConfigError(f"{cfg['_path']}: linkml.tabs needs a gid for: {', '.join(missing)}")

    published = fetch.SCHEMA_DIR / name
    tables = {k: read_published(published / spec[k]) for k in ("fields", "classes", "relations")}
    linkml = {t: read_linkml_tab(cfg, tabs[t]) for t in LINKML_TABS}

    build = ROOT / "build" / name
    tsv = build / "tsv"
    if build.exists():
        shutil.rmtree(build)
    tsv.mkdir(parents=True)
    if imports:
        for f in imports.glob("*.yaml"):
            shutil.copy(f, build / f.name)

    rows, skipped = write_schemasheets(tsv, tables["fields"], tables["classes"], tables["relations"], linkml)
    yaml_path = build_yaml(tsv, build)
    print(f"{name}: {len(rows)} fields -> {yaml_path.relative_to(ROOT)}"
          + (f"; not modeled yet: {len(skipped)}" if skipped else ""))
    if spec.get("diagram"):
        png = published / spec["diagram"]
        draw(yaml_path, png)
        print(f"{name}: record type diagram -> {png.relative_to(ROOT)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--all", action="store_true", help="every config with a 'linkml' section")
    group.add_argument("--schema", help="only the config with this schema_name")
    parser.add_argument("--imports", type=Path, help="directory with the imported models (brain-bican/models linkml-schema/)")
    args = parser.parse_args()

    try:
        configs = fetch.collect_configs(argparse.Namespace(config=None, schema=args.schema, all=args.all))
    except fetch.ConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    for c in configs:
        if "linkml" not in c:
            print(f"{c['schema_name']}: no 'linkml' section in its config; nothing to build")
    configs = [c for c in configs if "linkml" in c]

    failures = 0
    for cfg in configs:
        try:
            build_schema(cfg, args.imports)
        except fetch.ConfigError as exc:
            print(f"error: {cfg['schema_name']}: {exc}", file=sys.stderr)
            failures += 1
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
