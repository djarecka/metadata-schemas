

<!-- schema-properties-start -->
## Schema properties
*Auto-generated from CSV. Do not edit this section manually.*

**Related LinkML model:** [Cell Taxonomy Model](https://brain-bican.github.io/models/index_cell_taxonomy/)

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `accession_id` | string | yes | A provider-assigned accession identifier for a given entity. |
| `order` | integer | no | The priority or display order of an entity among all other entities of the same type. |

### Abbreviation

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | yes | Unique identifier for this abbreviation entry. |
| `term` | string | yes | An abbreviation term as it appears in a cell type or cell set name. |
| `meaning` | string | yes | The decoded meaning of the abbreviation term. |
| `entity_type` | AbbreviationEntityType | yes | The entity type which the abbreviation term denotes. |

### Cell

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | yes | Unique identifier for each individual cell. |
| `cluster_id` | string | yes | Human-readable cluster label for the cluster assigned to this cell at a given annotation level. |
| `load_id` | string | no | Identifier for the sequencing library from which molecular measurements were derived. |
| `assay` | string | no | Human-readable sequencing modality (e.g. 10x 3' v3). |
| `assay_ontology_term_id` | string | no | EFO ontology term for assay (e.g. EFO:0009922 for 10x 3' v3). |
| `anatomical_region` | string | no | Human-readable name for the anatomical region from which the cell was collected. |
| `anatomical_region_ontology_term_id` | string | no | UBERON ontology term for anatomical region (e.g. UBERON:0000955 for brain). |
| `brain_region_ontology_term_id` | string | no | Brain atlas region ID from DHBA/HBA/MBA for the anatomical region. |
| `suspension_type` | SuspensionType | yes | Whether the measurement was performed on intact cells, nuclei, or is not applicable. |
| `is_primary_data` | boolean | yes | True if this is the canonical instance of this cellular observation; False for reanalysis or secondary views. |

### CellTypeSet

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | yes | Unique identifier for this annotation level. |
| `name` | string | yes | Name of this annotation level used as column header in obs (e.g. Class, Subclass). |
| `order` | integer | no | Integer rank of this annotation level in the hierarchy; lower values are broader types. |
| `cell_type_set_type` | CellTypeSetType | yes | A tag denoting whether this grouping represents a taxonomic level or neighborhood. |
| `has_abbreviation` | Abbreviation | no | One of potentially many abbreviations that are part of the cell type set name. |

### CellTypeTaxon

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | yes | Unique identifier for this cell type taxon. |
| `name` | string | yes | Human-readable label for this cell type taxon at the given annotation level (e.g. Glutamatergic). |
| `accession_id` | string | yes | Stable cross-version identifier for this cell type taxon (e.g. CS20230722_CLAS_11). |
| `order` | integer | no | The priority or display order of this taxon among all taxons in the taxonomy. |
| `cell_type_ontology_term` | string | no | CL ontology term for this cell type; use CL:0000003 for native cell if unknown. |
| `number_of_cells` | integer | yes | The aggregated number of cells that defines this cell type taxon. |
| `has_abbreviation` | Abbreviation | no | One of potentially many abbreviations that are part of the cell type taxon name. |

### CellTypeTaxonomy

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | yes | Unique identifier for this taxonomy. |
| `title` | string | yes | Description differentiating this taxonomy from others in the same collection; should be unique within a collection. |
| `accession_id` | string | yes | Provider-assigned accession identifier for this taxonomy (e.g. CCN20230722). |
| `schema_version` | string | yes | Version of the AIT schema used to produce this file (e.g. 1.0.0). |
| `content_url` | uri | no | Permanent URL to molecular data if the expression matrix is not embedded in the file. |
| `batch_condition` | string | no | Cell metadata key(s) in obs that define batches for normalization or integration. |
| `dendrogram` | string | no | JSON-formatted hierarchical clustering dendrogram encoding the taxonomy hierarchy. |
| `hierarchy` | string | yes | Ordered mapping of annotation level names to integer ranks; lower rank means broader type. |
| `mode` | string | no | Active taxonomy mode controlling which subset of cells and analysis components to use. |
| `filter` | boolean | no | Per-mode boolean flags indicating cells to exclude (True means exclude). |
| `cluster_algorithm` | string | no | Full description of clustering algorithm and parameters used to produce cluster assignments. |
| `cluster_info` | string | no | Summary table of cluster-level metadata including cluster sizes and representative metadata. |
| `default_embedding` | string | no | Key in obsm of the embedding to display by default; must match an X_-prefixed entry. |
| `cellannotation_schema` | string | no | CAS annotation schema stored as JSON encoding labelset and annotation metadata. |
| `quality_control_markers` | string | no | Marker gene expression data for patchseq quality control analysis. |
| `reference_genome` | string | no | Reference genome assembly used to align the molecular measurements. |
| `gene_annotation_version` | string | no | Genome annotation version used during alignment. |

### Cluster

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | yes | Unique identifier for this cluster. |
| `name` | string | yes | Human-readable label for this cluster; corresponds to cluster_id values in obs. |
| `number_of_observations` | integer | yes | Number of cells assigned to this cluster. |

### ClusterSet

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | yes | Unique identifier for this cluster set. |
| `name` | string | no | Human-readable name for this cluster set (e.g. the name of the clustering run). |

### ColorPalette

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | yes | Unique identifier for this color palette. |
| `name` | string | no | Name of the color palette. |
| `description` | string | no | Description of the color palette. |

### DisplayColor

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | yes | Unique identifier for this display color entry. |
| `color_hex_triplet` | string | yes | A hex string representing the display color for an associated entity. |

### Embedding

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | yes | Unique identifier for this embedding. |
| `embedding_key` | string | yes | Key used to store the embedding in obsm; must be prefixed with X_ (e.g. X_umap, X_pca). |
| `embedding_matrix` | float | yes | N-dimensional matrix of shape n_cells × n_dims representing the low-dimensional projection. |

### ExpressionMatrix

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | yes | Unique identifier for this expression matrix. |
| `matrix_type` | ExpressionMatrixType | yes | Whether this matrix contains normalized expression values or raw counts. |
| `content_url` | uri | no | URL to the matrix file if the matrix is not embedded directly in the h5ad file. |

<!-- schema-properties-end -->
