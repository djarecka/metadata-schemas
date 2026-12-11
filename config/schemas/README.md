# Schema table configs

One YAML file per schema. The **Fetch Schema Tables from Google Sheets** workflow
(`.github/workflows/fetch_schema_tables.yaml`, run by hand from the Actions tab)
reads them, exports the listed tabs, and opens a pull request with the CSVs in
`docs/schemas/<schema_name>/`. To try it locally:

    python3 scripts/fetch_schema_table.py --schema Patch-seq

The Google Sheet must be shared as "anyone with the link can view". The `gid` of
a tab is the number after `#gid=` in its URL.

## Keys

| Key | Meaning |
|---|---|
| `schema_name` | Directory under `docs/schemas/`. |
| `gsheet_id` | The sheet's id, from its URL (`/spreadsheets/d/<id>/`). |
| `tabs` | List of tabs to publish, each with `gid`, optional `name`, optional `output` (file name). The first tab defaults to `<schema_name>.csv`, the others to `<schema_name>_<name>.csv`. |
| `tab` | Instead of `tabs`, for a single tab. |
| `join` | In a tab: a second tab (`gid`, optional `name`, optional `key`) with the same fields in the same rows, published as one table with the first. Used for the template's `Fields vX` + `LinkML Fields vX` pair; `key` (default `BICAN Field Name`) must match on every row. |
| `description_row` | `true` if row 2 of the tabs explains the columns (as in the [BICAN template](../../docs/templates/README.md)); that row is dropped. Can also be set per tab. |
| `keep_columns` | Columns to publish although they are normally removed (see below). |
| `linkml` | Optional: build the LinkML model from the sheet and draw the record type diagram (`scripts/build_linkml.py`; see its docstring). Names the published `fields`, `classes` and `relations` tables, the gids of the five LinkML tabs under `tabs`, and the `diagram` file. |

## What is not published

The sheet is for review and modeling as well; only the schema is published.
Removed from every tab:

- columns whose name starts with `Review:` (reviewers' comments);
- `Notes`, `Definition Source`, `Data Source`, `Source`;
- schemasheets directive rows (first cell starts with `>`);
- the row explaining the columns, when `description_row` is true;
- rows left empty once those columns are gone.

## Example: a schema in the BICAN template

```yaml
schema_name: Patch-seq
gsheet_id: "<sheet id>"
description_row: true
tabs:
  - name: Fields v0.1        # the version being published
    gid: "<gid>"
    join:                    # its other half, row by row
      name: LinkML Fields v0.1
      gid: "<gid>"
  - name: Classes
    gid: "<gid>"
  - name: Relations
    gid: "<gid>"
```

When a new version of the fields starts (a new `Fields vX.Y` and `LinkML Fields vX.Y`
tab), change the `gid` and `name` of the first tab and of its `join`.
