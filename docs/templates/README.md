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
| [`BICAN_Proposed_Fields_Template.csv`](BICAN_Proposed_Fields_Template.csv) | Proposed Fields (optional) |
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

The descriptions of the columns that the published schemas also have follow the
BICAN data dictionary of the published schema fields (December 2026), with
notes added for the template.

| Column | What goes in it | Must be filled? |
|---|---|---|
| **Record Type** | The kind of record this field is filled in for (e.g. a patched cell, a long-square feature set): a box (purple or orange) in the workflow diagram, or a class of a BICAN LinkML model. It must be listed in the Classes tab. | yes |
| **BICAN Field Name** | Name for this metadata field/variable in BICAN. | yes |
| **Description** | A description of what this field/variable represents. Should be self-explanatory and non-circular. | yes |
| **Data Type** | The data type of the values for this variable/field: `string`, `integer`, `float`, `boolean`, `date`, `uri`; the name of a controlled vocabulary; or, for a link to another entity, the name of that entity (e.g. `StimulusSet`). | yes |
| **Permissible Values** | The set of allowed values for this field, when this is a restricted set: a list of the value labels (separated by `\|`), or a link to a table with the labels and their descriptions (e.g. a controlled vocabulary in [`docs/Controlled-Vocabularies/`](../Controlled-Vocabularies/)). | if restricted |
| **Data Example** | One typical example value. | recommended |
| **Required** | `TRUE` if this field is required in this data schema/LinkML class (every record must have a value), `FALSE` if it may be left empty. (Replaces the earlier `Nullable` column, with the meaning inverted.) | yes |
| **Recommended** | `TRUE` if a value should be given whenever it is known, even though the field is not required. | optional |
| **Multivalued** | `TRUE` if one record can hold several values for this field; `FALSE` (the default, also when empty) otherwise. | optional |
| **Statistical Variable Type** | The type of this variable/field for statistical analysis purposes: one of `continuous`, `boolean`, `categorical` (discrete), `ordinal` (ref: https://statsandr.com/blog/variable-types-and-examples/). | optional |
| **Min Value** / **Max Value** | For quantities, lower / upper limit of values allowed, if applicable (e.g. QC thresholds). | if applicable |
| **Unit** | For quantities, units for the values in this field. | if applicable |
| **Subsets** | Categories for data usage that include this field, e.g. `analysis` or `acquisition`; several separated by `\|`. Subsets can be flexibly defined based on data modality/pipeline or individual lab usage; each is described in the LinkML Subsets tab. | optional |
| **Notes** | Anything else a reader should know: open questions, doubts (e.g. a unit inferred from the values), how the field relates to other fields. | optional |
| **Definition Source** | Where the field's name and definition come from, named specifically: the paper (authors, year, title), document, code or table that was read, e.g. `Allen Cell Types Database, Technical White Paper: Electrophysiology (2017)`. If the definition was written by the schema authors, say so. Optionally add how confident the definition is. | yes |
| **Data Source** | Where the values come from in data that was actually seen: the file, and its column when the column's name differs from the field's, e.g. `ap_features_20261027.csv` or `all_mapped.csv, column dandi_file_url`. Empty when no data has been seen yet. | if known |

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

The version is recorded per schema, not per field: in the name of the Google
Sheet (e.g. `Patchseq_v0.1`) and in the schema's config file in this repository.
The tab names have no version.

## Proposed Fields

An optional review tab where reviewers propose fields that are missing, or a
different version of an existing field, without changing the Fields tab (whose
rows must stay in line with the LinkML Fields tab). One row per proposal;
reviewers can add rows freely. The schema authors decide on each proposal and
record it in **Status**; an accepted field is added to the Fields and LinkML
Fields tabs together. This tab is not published and is not used to build the
LinkML model.

| Column | What goes in it |
|---|---|
| **Proposed by** | The reviewer's name. |
| **Record Type** | The record type the field belongs to (a class in the Classes tab), or `new: <name>` for a record type that does not exist yet. |
| **BICAN Field Name** | The proposed name. |
| **Description** | What the field means. |
| **Data Type** / **Unit** / **Required** / **Multivalued** | As in the Fields tab, if known. |
| **Data Example** | One typical example value. |
| **Source** | Where the definition comes from (a paper, document, table or code), if known. |
| **Notes** | Anything else, e.g. which existing field it relates to or replaces. |
| **Status** | Filled in by the schema authors: accepted, merged into an existing field, or not added, with a short reason. |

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
| **LinkML Class** | The entity/class in the LinkML data model with which this field is associated: the **Record Type** of the Fields tab, as named in the model. Defined during data modeling; typically a biological specimen type (e.g. the orange boxes in the workflow diagrams) or a digital asset type. Empty while the field is not in the model yet: such rows are left out of the generated LinkML model. | when modeled |
| **LinkML Slot Name** | The attribute name in the LinkML data model that corresponds to this field, **only when it differs** from the **BICAN Field Name** written in `snake_case` (lowercase, every run of other characters replaced by `_`; e.g. `upstroke_rheo` stays `upstroke_rheo`, `Cell prep type` becomes `cell_prep_type`). Empty means that default. | if different |
| **LinkML Shared Field** | `TRUE` if the field is defined once and used by several classes (e.g. `name`, or `upstroke` measured on different stimuli); `FALSE` (the default, also when empty) if it belongs to this class only. | when modeled |
| **BICAN UUID** | Consortium-wide unique identifier for this metadata field/variable in BICAN. Assigned by BICAN, so it may be empty while a field is still proposed. Once assigned it never changes, even if the field is renamed. | when assigned |
| **NHash ID** | Unique NHash identifier for this field at NIMP (`PD-…`), if applicable. | if in NIMP |
| **Aliases** | Name(s) for this field/variable in other schemas, e.g. data repositories or other resources. Each is prefixed with an abbreviated name of the resource it comes from and a colon; several are separated by `\|`. For example `NIMP:bcs_number_of_reads\|AIT:n_reads`. In the LinkML model a prefixed alias becomes the field's local name in that resource; an alias without a prefix (a name with no particular source) stays a plain alias. See [Alias authorities](#alias-authorities). | if any |
| **Pattern** | A regular expression that every value must match, e.g. `^CL:\d{7}$`. | optional |
| **Exact Mappings** | The same field in other models or vocabularies, as CURIEs separated by `\|`: e.g. its BICAN UUID or NHash ID in another BICAN model (`bican:4c0e6380-…\|NIMP:PD-XEMDJF38`), or a term such as `biolink:symbol`. | optional |
| **Close Mappings** | As Exact Mappings, for fields that mean nearly but not exactly the same. | optional |
| **Related Mappings** | As Exact Mappings, for fields that are related but differ in meaning (e.g. a broader field). | optional |
| **Change** | What changed in this version compared with the previous one: `added`, `changed` or `deprecated`. Empty for unchanged fields; cleared when a new version starts. | optional |

**NIMP columns.** Schemas whose fields are kept at the NIMP Portal (e.g. Donor,
Library Minimal Metadata) also have these columns, at the end of this tab. They
are optional and not part of the core template:

| Column | What goes in it |
|---|---|
| **NIMP Variable Name** | Name of the field at the NIMP Portal, if applicable. |
| **NIMP Resource Subgroup** | Resource subgroup to which the field belongs at the NIMP Portal, if applicable. Resource subgroups are subsets defined at NIMP. |
| **NIMP Display Name** | Display name for the field at the NIMP Portal, if applicable. |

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

Generic links between entities, used across many classes: e.g. `was_derived_from`
(PROV, what a thing was made or computed from), `about` (what a record
describes), `has_parent` or `part_of_set`. A row with an empty **Class** defines
the relation itself (unless an imported model defines it, as PROV does
`was_derived_from`); the other rows say how each class uses it. Specific links
(e.g. a feature set's `stimulus_set`, a cell's `part_of_cluster`) are not here:
they are ordinary rows of the Fields tab, with the target class as their
**Data Type**.

Schema-specific `Annotation:` columns can be added here as in the Fields tab
(after **Description**).

| Column | What goes in it | Modeling only |
|---|---|---|
| **Class** | The class the link goes from. |  |
| **Relation** | The relation, e.g. `was_derived_from` or `about`. |  |
| **Target Class** | The class the link points to; several separated by `\|`. |  |
| **Required** / **Recommended** / **Multivalued** / **Subsets** | As in the Fields tab. |  |
| **Inverse** | For a relation's definition row: the relation that goes the other way, if the model has it (e.g. `in_gene_set` for `has_gene`). | yes |
| **Description** | What the link means for this class (on a definition row: what the relation means). |  |
| **Exact Mappings** | For a relation's definition row: the same relation in other vocabularies (e.g. `IAO:0000136`). | yes |
| **Notes** | As in the Fields tab. |  |
| **Definition Source** / **Data Source** | As in the Fields tab. |  |

## LinkML tabs

Everything else the [brain-bican/models](https://github.com/brain-bican/models)
repository needs to generate the LinkML model from the sheet. Column names are
plain words; the tool that reads the sheet translates them into LinkML. The
schema version is not here: it is taken from the name of the sheet.

### LinkML Classes

Only classes that need one of these columns, one row each, matched to the
Classes tab by **Class Name** (not by row).

| Column | What goes in it |
|---|---|
| **Class Name** | A class listed in the Classes tab. |
| **Mixins** | Classes whose fields this one also takes, separated by `\|`. |
| **Abstract** | `TRUE` if there are no records of this class itself, only of its subclasses; `FALSE` (the default, also when empty) otherwise. |
| **Aliases** | Other names of the class, as in the LinkML Fields tab. |
| **Exact Mappings** / **Close Mappings** | The same (or nearly the same) class in other models or vocabularies, as in the LinkML Fields tab (e.g. `NIMP:Donor`). |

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

An ontology term for a value, if there is one, goes in its description (the
template has no separate column for it).

## Google Sheet layout

Each model has one Google Sheet. The tabs reviewers look at come first, the
LinkML tabs after them:

1. **Instructions**: what to review and how, for reviewers.
2. **Fields**: one row per field.
   **Proposed Fields** (optional): new fields proposed by reviewers (see
   [Proposed Fields](#proposed-fields)).
3. **Classes** and **Relations**.
4. **LinkML Fields**: the other half of the Fields tab, row by row.
5. **LinkML Classes**, **LinkML Schema**, **LinkML Prefixes**, **LinkML Subsets**
   and **LinkML Enums** (see [LinkML tabs](#linkml-tabs)): needed to generate the
   LinkML model in [brain-bican/models](https://github.com/brain-bican/models).
   A tab with nothing in it may be left out.

Each version is its own sheet, named after the schema and the version (e.g.
`Patchseq_v0.1`). A new version starts as a copy of the previous sheet with
empty review columns; the earlier sheet is left unchanged, so it keeps the
review comments next to what was reviewed.

Reviewers edit only their `Review:` column and the Proposed Fields tab;
everything else is protected
(Data → Protect sheets and ranges, protecting each tab except the review
columns).

**Review links.** The documentation site is not built for a pull request, so the
review material points to the files in the pull request itself: the Instructions
tab and the instructions Doc link to the schema README and to this template README
on the PR branch, which the fetch workflow names `sheets-fetch/<schema>` (one fixed
branch per schema, so re-running the workflow updates the same PR and the links keep
working). These links have to be updated by hand for every new model and every new
version (new sheet), and once the PR is merged (the branch is then deleted, so the
links should point to the base branch).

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

Questions on the data dictionary of the published schemas (December 2026), to
settle so that the template and the published schemas use the same columns:

- **Resource Type or LinkML Class.** It was agreed to rename **Record Type** to
  **Resource Type** (the NIMP term), optional, for specimen types or digital
  assets. The data dictionary keeps **LinkML Class**, with that same meaning.
  Which name do the published schemas use, and is it still a separate column
  from the LinkML class once a model exists?
- **Multivalued** is not among the columns of the published schemas yet (the
  dictionary itself uses Y/N for it).
- **Required or Nullable.** The dictionary has **Required**, but its lists of
  columns below still say **Nullable**.
- **BICAN UUID** is required in the dictionary. Fields still under review have
  none yet: required only once a schema is published?
- **Data Type** examples: "text, integer" in the dictionary, LinkML types
  (`string`, `integer`, …) here. Agree on one list.
- Booleans: `TRUE`/`FALSE` everywhere, or Y/N in some columns?
- **Permissible Values**: the review-template copy of the dictionary renames
  it "Permissible Values - VALUE SET". Rename the column to **Value Set** (the
  NIMP term), or only say in the description that it may name a value set?
- Columns only in this template: **Data Example**, **Recommended**,
  **Multivalued**, **Notes**, and (not published) **Definition Source**,
  **Data Source**, **LinkML Shared Field**, **Change**. Which should the
  published schemas have too?

- Whether **Record Type** should link to the model or diagram it comes from.
  Record Type and LinkML Class hold the same name for now. Readable names
  (e.g. `Patched cell`) are left out until it is clear where they would be kept;
  the natural place is the class `title` in LinkML.
- Joining the two tabs by row number is simple but fragile (a sort or an insert
  in one tab only breaks it). If that becomes a problem, add a key column to
  both tabs.
- Final list of alias authorities, in particular the prefix for Allen data
  releases (`AIBS` is a placeholder).
- **BICAN Field Name** for fields that have no established human-readable name
  (e.g. Patch-seq features such as `peak_deltav_5th_adapt_ratio`): the LinkML slot
  name is used for now. Keep that, or write readable names?
