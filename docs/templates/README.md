# BICAN Schema Template

Every BICAN metadata schema is one table of **fields**: one row per field, so
the table works as a complete data dictionary. A field used in several classes
has one row per class. In the Google Sheet the table is split by columns
into two tabs: **Fields**, the columns scientists review, and
**LinkML Fields**, the LinkML names and the identifiers. Row N of one tab is the same
field as row N of the other.

Templates, one per tab of the Google Sheet (see [below](#google-sheet-layout)):

| File | Tab |
|---|---|
| [`BICAN_Schema_Template.csv`](BICAN_Schema_Template.csv) | Fields |
| [`BICAN_Classes_Template.csv`](BICAN_Classes_Template.csv) | Classes |
| [`BICAN_Relations_Template.csv`](BICAN_Relations_Template.csv) | Relations |
| [`BICAN_LinkML_Fields_Template.csv`](BICAN_LinkML_Fields_Template.csv) | LinkML Fields |
| [`BICAN_LinkML_Classes_Template.csv`](BICAN_LinkML_Classes_Template.csv) | LinkML Classes |
| [`BICAN_LinkML_Schema_Template.csv`](BICAN_LinkML_Schema_Template.csv) | LinkML Schema |
| [`BICAN_LinkML_Prefixes_Template.csv`](BICAN_LinkML_Prefixes_Template.csv) | LinkML Prefixes |
| [`BICAN_LinkML_Subsets_Template.csv`](BICAN_LinkML_Subsets_Template.csv) | LinkML Subsets |
| [`BICAN_LinkML_Enums_Template.csv`](BICAN_LinkML_Enums_Template.csv) | LinkML Enums |

Reviewers can skip the tabs whose name starts with **LinkML**. Apart from
**LinkML Fields**, which also holds each field's identifiers and aliases, they
are needed only to generate the LinkML model.

> **Draft.** Agreed in principle with the BICAN metadata team in November 2026;
> the open points are listed at the end.

## Fields

The tab for scientists who review the schema: what each field means and what
values it takes. Everything needed only to build the LinkML model, and the
identifiers that link a field to other resources, are in the
[LinkML Fields](#linkml-fields) tab.

| Column | What goes in it | Must be filled? |
|---|---|---|
| **Record Type** | The kind of record this field is filled in for (e.g. a patched cell, a long-square feature set): a box (purple or orange) in the workflow diagram, or a class of a BICAN LinkML model. It must be listed in the Classes tab. | yes |
| **BICAN Field Name** | Human-readable name of the field. | yes |
| **Description** | A full definition of the field: what it means, not just its name restated. | yes |
| **Data Type** | Type of the values: `string`, `integer`, `float`, `boolean`, `date`, `uri`; the name of a controlled vocabulary; or, for a link to another entity, the name of that entity (e.g. `StimulusSet`). | yes |
| **Permissible Values** | For fields limited to a fixed set of values: the values, or a pointer to the controlled vocabulary in [`docs/Controlled-Vocabularies/`](../Controlled-Vocabularies/). | if limited |
| **Data Example** | One realistic example value. | recommended |
| **Required** | `TRUE` if every record must have a value, `FALSE` if it may be left empty. (Replaces the earlier `Nullable` column, with the meaning inverted.) | yes |
| **Recommended** | `TRUE` if a value should be given whenever it is known, even though the field is not required. | recommended |
| **Multivalued** | `TRUE` if one record can hold several values for this field, otherwise `FALSE`. | yes |
| **Statistical Variable Type** | One of `categorical`, `continuous`, `ordinal`, `boolean`. | recommended |
| **Min Value** / **Max Value** | Allowed or expected range, for measurements (for example QC thresholds). | if applicable |
| **Unit** | Unit of measurement. | if applicable |
| **Subsets** | Data-use subsets this field belongs to. | if applicable |
| **Notes** | Anything else a reader should know: open questions, doubts (e.g. a unit inferred from the values), how the field relates to other fields. | optional |
| **Definition Source** | Where the field's name and definition come from, named specifically: the paper (authors, year, title), document, code or table that was read, e.g. `Allen Cell Types Database, Technical White Paper: Electrophysiology (2017)`. If the definition was written by the schema authors, say so. Optionally add how confident the definition is. | yes |
| **Data Source** | Where the values come from in data that was actually seen: the file and its column, e.g. `ap_features_20261027.csv, column upstroke_rheo`. Empty when no data has been seen yet. | if known |

A schema may add columns of its own, when they carry information specific to
that schema. They go right after **Subsets** (before **Notes**), and their names
start with `Annotation:` (e.g. `Annotation: Aggregation`). Each becomes an
annotation of the field in the LinkML model, with the column name after
`Annotation:` as its key. Keep the values to a short list, explained in the
column's description in the second row of the sheet.

**Review columns.** While a schema is reviewed, each reviewer gets a column of
their own at the end of the Fields tab, named `Review: <name>` (e.g.
`Review: Pam`), for comments on that row. A missing field is proposed in a
review column on a row of the right record type. Columns whose name starts with
`Review:` are not part of the schema: they are dropped when the table is
published here and when the LinkML model is generated.

**Definition Source** and **Data Source** are kept in the Google Sheet to help
reviewers check a definition against where it comes from, but they are not
published in this repository. Only sources that were actually read go there,
not ones that are expected later.

The version is recorded per schema, not per field: in the name of the Fields tab
(e.g. `Fields v1.2`) and in the schema's config file in this repository.

## LinkML Fields

The rest of each field's description, kept out of the Fields tab so that
reviewers see only what they need. **Row N of the LinkML Fields tab is the same field
as row N of the Fields tab**: the two tabs together are the full table of the
schema. Rows are added, removed or moved in both tabs at once, never in one
only. **BICAN Field Name** is repeated here so that this can be checked: tools
that read both tabs stop if the names on a row differ.

| Column | What goes in it | Must be filled? |
|---|---|---|
| **BICAN Field Name** | The same name as on this row of the Fields tab, to check that the two tabs line up. | yes |
| **LinkML Class** | The LinkML class this field belongs to: the **Record Type** of the Fields tab, as named in the model. Empty while the field is not in the model yet: such rows are left out of the generated LinkML model. | when modeled |
| **LinkML Slot Name** | Name of this field in the LinkML model, **only when it differs** from the **BICAN Field Name** written in `snake_case` (lowercase, every run of other characters replaced by `_`; e.g. `upstroke_rheo` stays `upstroke_rheo`, `Cell prep type` becomes `cell_prep_type`). Empty means that default. | if different |
| **LinkML Shared Field** | `TRUE` if the field is defined once and used by several classes (e.g. `name`, or `upstroke` measured on different stimuli); `FALSE` (the default, also when empty) if it belongs to this class only. | when modeled |
| **BICAN UUID** | Identifier of the field in the BICAN ecosystem. Assigned by BICAN, so it may be empty while a field is still proposed. Once assigned it never changes, even if the field is renamed. | when assigned |
| **NHash ID** | The field's identifier in the NIMP terminology (`PD-…`), which links it unambiguously back to NIMP. | if in NIMP |
| **Aliases** | Names of this field in other resources, each prefixed with the authority it comes from, separated by `\|`. For example `NIMP:bcs_number_of_reads\|AIT:n_reads`. See [Alias authorities](#alias-authorities). | if any |
| **Change** | What changed in this version compared with the previous one: `added`, `changed` or `deprecated`. Empty for unchanged fields; cleared when a new version starts. | optional |

## Classes

One row per class (data entity) used in the Fields or Relations tab. What is
needed only for the LinkML model is in the [LinkML Classes](#linkml-classes) tab.

| Column | What goes in it |
|---|---|
| **Class Name** | Name of the class, as used in the **Record Type** column of the Fields tab. |
| **Description** | What one record of this class is. |
| **Parent Class** | The class this one is a kind of, if any. |
| **Source Model** | The model the class is defined in (this one, or e.g. the Library Generation model it is reused from). |
| **Notes** | As in the Fields tab. |
| **Definition Source** / **Data Source** | As in the Fields tab. |

## Relations

Generic links between entities, used across many classes: `was_derived_from`
(PROV, what a thing was made or computed from) and `about` (what a record
describes). A row with an empty **Class** defines the relation itself. Specific
links (e.g. a feature set's `stimulus_set`) are not here: they are ordinary rows
of the Fields tab, with the target class as their **Data Type**.

| Column | What goes in it | Modeling only |
|---|---|---|
| **Class** | The class the link goes from. |  |
| **Relation** | `was_derived_from` or `about`. |  |
| **Target Class** | The class the link points to; several separated by `\|`. |  |
| **Required** / **Multivalued** | As in the Fields tab. |  |
| **Description** | What the link means for this class. |  |
| **Mappings** | For a relation's definition row: the same relation in other vocabularies (e.g. `IAO:0000136`). | yes |
| **Notes** | As in the Fields tab. |  |
| **Definition Source** / **Data Source** | As in the Fields tab. |  |

## LinkML tabs

Everything else the [brain-bican/models](https://github.com/brain-bican/models)
repository needs to generate the LinkML model from the sheet. Column names are
plain words; the tool that reads the sheet translates them into LinkML. The
schema version is not here: it is taken from the name of the newest Fields tab.

### LinkML Classes

Only classes that need one of these columns, one row each, matched to the
Classes tab by **Class Name** (not by row).

| Column | What goes in it |
|---|---|
| **Class Name** | A class listed in the Classes tab. |
| **Mixins** | Classes whose fields this one also takes, separated by `\|`. |
| **Abstract** | `TRUE` if there are no records of this class itself, only of its subclasses; `FALSE` (the default, also when empty) otherwise. |

### LinkML Schema

One row describing the model.

| Column | What goes in it |
|---|---|
| **Schema Name** | Short name of the model (e.g. `patchseq-schema`). |
| **Title** | Its human-readable title (e.g. `Patch-seq Schema`). |
| **Description** | What the model describes. |
| **URI** | The model's identifier (e.g. `https://identifiers.org/brain-bican/patchseq-schema`). |
| **Default Prefix** | The prefix of the model's own terms (usually `bican`). |
| **Imports** | Models this one builds on, separated by `\|` (e.g. `bican_core\|library_generation`). |

### LinkML Prefixes

One row per prefix used in the model.

| Column | What goes in it |
|---|---|
| **Prefix** | The prefix (e.g. `bican`). |
| **URI** | What it expands to (e.g. `https://identifiers.org/brain-bican/vocab/`). |

### LinkML Subsets

One row per subset named in the **Subsets** column of the Fields tab.

| Column | What goes in it |
|---|---|
| **Subset** | The subset's name. |
| **Description** | What fields in it have in common. |

### LinkML Enums

Controlled vocabularies defined in this model (enums), one row per value. A row
with an empty **Value** describes the enum itself. Fields use an enum by giving
its name as their **Data Type**.

| Column | What goes in it |
|---|---|
| **Enum** | Name of the enum (e.g. `StimulusType`). |
| **Value** | One of its values (e.g. `long_square`). |
| **Description** | What the value (or, on the enum's own row, the enum) means. |
| **Meaning** | Optional: the ontology term for the value (e.g. `NCIT:C12345`). |

## Google Sheet layout

Each model has one Google Sheet. The tabs reviewers look at come first, the
LinkML tabs after them:

1. **Instructions**: what to review and how, for reviewers.
2. **Fields**, one tab per version, newest first, named after the version
   (e.g. `Fields v1.2`).
3. **Classes** and **Relations**, describing the newest version.
4. **LinkML Fields**, one tab per version, newest first (e.g. `LinkML Fields v1.2`):
   the other half of the Fields tab of the same version.
5. **LinkML Classes**, **LinkML Schema**, **LinkML Prefixes**, **LinkML Subsets**
   and **LinkML Enums** (see [LinkML tabs](#linkml-tabs)): needed to generate the
   LinkML model in [brain-bican/models](https://github.com/brain-bican/models).
   A tab with nothing in it may be left out.

A new version starts as a copy of the previous Fields and LinkML Fields tabs,
with empty review columns; older tabs are left unchanged, so they keep the
review comments next to what was reviewed.

Reviewers edit only their `Review:` column; everything else is protected
(Data → Protect sheets and ranges, protecting each tab except the review
columns).

This repository publishes one Fields/LinkML Fields pair per schema table, joined row
by row into one table, chosen in the schema's config file under
[`config/schemas/`](../../config/schemas/). The other tabs are read by the
models repository.

## Schema README

Each schema folder in `docs/schemas/<Schema>/` has a README, which is the
schema's page on the documentation site. People write only the top of it; the
rest is generated (`scripts/generate_schema_readme.py`, run by the workflows
whenever the table changes):

| Section | Written by | Content |
|---|---|---|
| Title, status, version, date | the authors | |
| **Overview** | the authors | What the schema describes and what it is for, and whether this is a first review or a revision (and what changed). A new schema's README starts with a placeholder here. |
| **Diagrams** | generated | The workflow diagrams in `entity_process_diagrams/` (only the `current_*` ones, if some are named so; images are shown, PDFs linked; a caption can go in `<same name>.txt`, whose first line `# Title` sets the title), and the record type diagram `figures/record_types.png` when the schema has a LinkML model. |
| **Schema properties** | generated | One table per record type, with the record type's description from the Classes tab: Property, Type, Required, Description. The other columns stay in the CSV. Record types the schema links to but that are defined in another model are listed at the end. |
| Changelog (optional) | the authors | |

## Alias authorities

Prefixes used in the **Aliases** column. Add a row here before using a new one.

| Prefix | Resource |
|---|---|
| `NIMP` | NIMP terminology (variable names) |
| `AIT` | Allen Institute Taxonomy schema |
| `AIBS` | Allen Institute data releases (column names in released files); *provisional* |
| `BIL` | Brain Image Library |
| `DANDI` | DANDI Archive |
| `NeMO` | Neuroscience Multi-Omic Archive |

## Changes from the earlier NIMP-aligned tables

- `NIMP Variable Name` → moved into **Aliases** as `NIMP:<name>`.
- `Nullable` → **Required**, with values inverted.
- `NIMP Resource Subgroup` and `NIMP Display Name` → dropped. That information
  lives in NIMP and can be looked up there through the **NHash ID**.
- Added **Recommended**, **LinkML Shared Field**, **Notes**, **Definition Source**,
  **Data Source** and **Change**.
- **LinkML Slot Name** is filled in only when it differs from the field name.
- Added back from the earlier BICAN tables: **Data Example**, **Multivalued**.
  `Version Number` and `Version Date` are not per field any more; the version
  belongs to the whole schema.
- `LinkML Class` is called **Record Type** in the Fields tab; the LinkML columns,
  **BICAN UUID**, **NHash ID**, **Aliases** and **Change** moved to the
  LinkML Fields tab. In the same way, **Mixins** and **Abstract** moved from the
  Classes tab to the LinkML Classes tab.
- In the Google Sheet the second row of each tab explains its columns; it is
  dropped when the table is published, so every row of a published table is a
  real field.

## Open points

- Whether **Record Type** should link to the model or diagram it comes from.
  Record Type and LinkML Class hold the same name for now. Readable names
  (e.g. `Patched cell`) are left out until it is clear where they would be kept;
  the natural place is the class `title` in LinkML.
- Whether the **Mappings** column of the Relations tab should move to a LinkML
  tab too.
- Joining the two tabs by row number is simple but fragile (a sort or an insert
  in one tab only breaks it). If that becomes a problem, add a key column to
  both tabs.
- Final list of alias authorities, in particular the prefix for Allen data
  releases (`AIBS` is a placeholder).
- **BICAN Field Name** for fields that have no established human-readable name
  (e.g. Patch-seq features such as `peak_deltav_5th_adapt_ratio`): the LinkML slot
  name is used for now. Keep that, or write readable names?
