# AIT

Document Status: _Draft for review_

Version: 0.1

Date Created: 2026-12-22

## Overview

_To be written by the schema authors: what this schema describes and what it is for, and whether this is a first review or a revision (and what changed)._

<!-- schema-diagrams-start -->
## Diagrams
*Auto-generated from the files in this folder. Do not edit this section manually.*

### Record types and their links

The record types of this schema, the links between them (solid purple arrows, with how many records a link may point to) and which record type is a kind of which (dashed gray arrows). Dashed boxes are record types defined in other models. Drawn from the LinkML model.

![Record types of the schema and the links between them](figures/record_types.png)

<!-- schema-diagrams-end -->

<!-- schema-properties-start -->
## Schema properties
*Auto-generated from CSV. Do not edit this section manually.*

**Status:** Draft for review &middot; **Version:** 0.1 &middot; **Date:** 2026-12-22

What the columns of the table mean: [BICAN schema template](../../templates/README.md)

### Cell

A single cell observation in the taxonomy; corresponds to one row in the obs DataFrame of the h5ad file.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | no | Unique identifier for this cell record, minted by bkbit (not the AIT obs.index; that is Cell.name). |
| `name` | string | yes | Local identifier of the cell (AIT obs.index): the cell barcode followed by '-' and the barcoded cell sample name (load_id), e.g. AAACAGCCAAATGCCC-2362_A05. As in BICAN, the barcoded cell sample name and the cell barcode together identify one cell. This is the cell's name in the BICAN sense, not the record id, which bkbit mints. |
| `cluster_id` | string | yes | Human-readable cluster label for the cluster assigned to this cell at a given annotation level. |
| `load_id` | string | yes | Identifier for the sequencing library for which molecular measurements from a specific set of cells is derived (AIT load_id; from BKP). It is the name of the BICAN BarcodedCellSample (NIMP barcoded_cell_sample_local_name). |
| `assay` | string | yes | Human-readable sequencing modality (e.g. 10x 3' v3). |
| `assay_ontology_term_id` | string | no | EFO ontology term for assay (e.g. EFO:0009922 for 10x 3' v3). |
| `anatomical_region` | string | yes | Human-readable name for the anatomical region from which the cell was collected. |
| `anatomical_region_ontology_term_id` | string | no | UBERON ontology term for anatomical region (e.g. UBERON:0000955 for brain). |
| `brain_region_ontology_term_id` | string | no | Brain atlas region ID from DHBA/HBA/MBA for the anatomical region. |
| `suspension_type` | SuspensionType | yes | Whether the measurement was performed on intact cells, nuclei, or is not applicable. |
| `is_primary_data` | boolean | yes | True if this is the canonical instance of this cellular observation; False for reanalysis or secondary views. |
| `part_of_cluster` | Cluster | no | The cluster to which this cell has been assigned by the clustering algorithm. |
| `was_derived_from` | Donor | no | The donor(s) from which this cell was collected. More than one only for pooled samples, where the cell comes from one of the listed donors. |

### CellTypeSet

A named annotation level in the taxonomy hierarchy (e.g. Class, Subclass) grouping cell type taxons. May represent a taxonomic level or a neighborhood.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | no | Unique identifier for this annotation level record, minted by bkbit (the hierarchy key itself is CellTypeSet.name). |
| `name` | string | no | Name of this annotation level used as column header in obs (e.g. Class, Subclass). |
| `order` | integer | no | Integer rank of this annotation level in the hierarchy; lower values are broader types. |
| `part_of_taxonomy` | CellTypeTaxonomy | no | The taxonomy for which this annotation level is defined. |

### CellTypeTaxon

A node in the cell type taxonomy representing a unit of cell type classification at a specific annotation level. Taxons may be organized into a hierarchy and grouped into neighborhoods.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | no | Unique identifier for this cell type taxon. |
| `name` | string | no | Human-readable label for this cell type taxon at the given annotation level (e.g. Glutamatergic). |
| `cell_type_ontology_term_id` | string | no | CL ontology term for this cell type; use CL:0000003 for native cell if unknown. |

### CellTypeTaxonomy

A systematic classification of cell types and their hierarchical relationships in the mammalian brain, including annotation levels and their corresponding cell type nodes.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | no | Unique identifier for this taxonomy. |
| `title` | string | yes | Description differentiating this taxonomy from others in the same collection; should be unique within a collection. |
| `schema_version` | string | yes | Version of the AIT schema used to produce this file (e.g. 1.0.0). |
| `dataset_purl` | uri | no | Permanent URL to molecular data if the expression matrix is not embedded in the file. |
| `batch_condition` | string | no | Cell metadata key(s) in obs that define batches for normalization or integration. |
| `dendrogram` | string | no | JSON-formatted hierarchical clustering dendrogram encoding the taxonomy hierarchy (AIT type: json). The value is either the content itself, serialized as JSON, or a reference to where it is stored in the source file (e.g. uns/dendrogram, or a URL ending in #/uns/dendrogram). |
| `hierarchy` | string | yes | Ordered mapping of annotation level names to integer ranks; lower rank means broader type (AIT type: dictionary). The value is either the content itself, serialized as JSON, or a reference to where it is stored in the source file (e.g. uns/hierarchy, or a URL ending in #/uns/hierarchy). Its content is also represented by the CellTypeSet records (name, order, has_parent). |
| `mode` | string | yes | Active taxonomy mode controlling which subset of cells and analysis components to use. |
| `filter` | string | yes | List of booleans indicating cells for child taxonomy modes, one list per mode (AIT type: list[bool]); TRUE means the cell is removed from that mode, and the 'standard' mode is all FALSE (mode_schema.md). The value is either the content itself, serialized as JSON, or a reference to where it is stored in the source file (e.g. uns/filter/&lt;mode&gt;, or a URL ending in #/uns/filter/&lt;mode&gt;). |
| `cluster_algorithm` | string | no | Full description of clustering algorithm and parameters used to produce cluster assignments (AIT type: dictionary). The value is either the content itself, serialized as JSON, or a reference to where it is stored in the source file (e.g. uns/cluster_algorithm, or a URL ending in #/uns/cluster_algorithm). |
| `cluster_info` | string | yes | Summary table of cluster-level metadata including cluster sizes and representative metadata (AIT type: data.frame). The value is either the content itself, serialized as JSON, or a reference to where it is stored in the source file (e.g. uns/cluster_info, or a URL ending in #/uns/cluster_info). Its columns are also represented by the CellTypeTaxon and Cluster records. |
| `cellannotation_schema` | string | no | CAS annotation schema encoding labelset and annotation metadata (AIT type: dictionary). The value is either the content itself, serialized as JSON, or a reference to where it is stored in the source file (e.g. uns/cellannotation_schema, or a URL ending in #/uns/cellannotation_schema). |
| `quality_control_markers` | string | no | Marker gene expression data for patchseq quality control analysis (AIT type: data.frame). The value is either the content itself, serialized as JSON, or a reference to where it is stored in the source file (e.g. uns/quality_control_markers, or a URL ending in #/uns/quality_control_markers). |
| `cluster_id_mean_expr` | string | no | Marker gene expression for the taxonomy hierarchy, a genes × clusters matrix (AIT type: numpy.ndarray). The value is either the content itself, serialized as JSON, or a reference to where it is stored in the source file (e.g. varm/cluster_id_mean_expr, or a URL ending in #/varm/cluster_id_mean_expr). |
| `reference_genome` | string | no | Reference genome assembly used to align the molecular measurements. |
| `gene_annotation_version` | string | no | Genome annotation version used during alignment. |
| `has_embedding` | Embedding | no | One or more dimensionality reductions associated with this taxonomy. |
| `has_expression_matrix` | ExpressionMatrix | no | One or more cell-by-gene matrices associated with this taxonomy (normalized and/or raw counts). |
| `default_embedding` | Embedding | no | The embedding to display by default. |
| `has_donor` | Donor | no | One or more donors whose cells make up this taxonomy. |
| `has_gene_set` | GeneSet | no | Named gene sets (highly variable, marker) defined for this taxonomy. |

### Embedding

A low-dimensional representation of the cells (e.g. UMAP, scVI latent space), one per X_-prefixed key in obsm. The cell × dimension values are not stored in the graph; read obsm.&lt;embedding_key&gt; from the source file on request.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | no | Unique identifier for this embedding. |
| `embedding_key` | string | yes | Key used to store the embedding in obsm; must be prefixed with X_ (e.g. X_umap, X_pca). |

### ExpressionMatrix

A cell-by-gene matrix of molecular measurements. Each row represents a cell and each column represents a gene. May be normalized (X) or raw counts (raw.X).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | no | Unique identifier for this expression matrix. |
| `matrix_type` | ExpressionMatrixType | no | Whether this matrix contains normalized expression values or raw counts. |
| `dataset_purl` | uri | no | URL to the matrix file if the matrix is not embedded directly in the h5ad file. |
| `has_variable` | TaxonomyGene | no | One of the genes (variables) measured across all cells in this matrix; corresponds to a column in var. |

### ClusterSet

The set of clusters produced by a single clustering run. A CellTypeTaxonomy is derived from one or more ClusterSets.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | no | Unique identifier for this cluster set. |

### Cluster

A single cluster resulting from a clustering algorithm; groups cells with similar molecular profiles. Corresponds to one row in cluster_info and one distinct value of cluster_id in obs.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | no | Unique identifier for this cluster. |
| `name` | string | yes | Local identifier of the cluster within this taxonomy (AIT cluster_id); unique only within the taxonomy. This is the cluster's name in the BICAN sense, not the record id, which bkbit mints. |

### Donor

An individual from which the cells in the taxonomy were collected; one per distinct obs.donor_id. Same IRI (bican:Donor) as the Donor class of the BICAN library_generation model (NIMP:Donor), so the two describe the same nodes.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | no | Unique identifier for this donor. |
| `name` | string | yes | Local identifier of the donor as given by the brain bank (AIT donor_id; called donor_label in BKP). This is the donor's name in the BICAN sense (as in the BICAN Donor model), not the record id, which bkbit mints. |
| `organism` | string | yes | Species from which cells were collected. |
| `organism_ontology_term_id` | string | no | NCBITaxon identifier; MUST be a child of NCBITaxon:33208. |
| `development_stage` | string | no | Currently a free text field for defining the developmental stage of the donor. |
| `self_reported_sex` | string | yes | Placeholder for donor reported sex; aligns with BKP `donor_sex`. Use sentence case (e.g., "Female", "Male"). |
| `self_reported_sex_ontology_term_id` | string | no | A child of PATO:0001894 for phenotypic sex or "unknown" if unavailable or if sex corresponds to something not included in PATO. Female = PATO_0000383 and Male = PATO_0000384. |
| `self_reported_ethnicity` | string | no | Only relevant for human data. Any term corresponding to self-reported ethnicity. |
| `self_reported_ethnicity_ontology_term_id` | string | no | Either the most relevant HANCESTRO term, "multiethnic" if more than one ethnicity is reported, or "unknown" if unavailable. |
| `disease` | string | no | A term corresponding to disease state (or "control" for normal/healthy) |
| `disease_ontology_term_id` | string | no | MUST be a MONDO term or 'PATO:0000461' for normal/healthy. |

### TaxonomyGene

A gene as described in a taxonomy file: one per row of var (the genes measured in the expression matrix). is_a biolink gene. Not a genome_annotation GeneAnnotation record: the AIT files do not say which genome annotation the genes come from (gene_annotation_version is empty), and GeneAnnotation requires it (referenced_in). Its fields map to the GeneAnnotation fields; a gene can point to the matching GeneAnnotation of an annotation file with exact_match.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | no | Unique identifier for this gene record, minted by bkbit (not the AIT var.index; that is TaxonomyGene.name). |
| `name` | string | no | Human-readable SYMBOL term for the gene feature (AIT var.index); unique within the file. This is the gene's name in the BICAN sense, not the record id, which bkbit mints. |
| `ensembl_id` | string | no | Gene ID from Ensembl; must map to unique ensembl_id identifiers (AIT var.ensembl_id). |

### GeneSet

A named set of genes defined for this taxonomy; one per var.highly_variable_genes[_name] or var.marker_genes[_name] column (the genes where the column is true). Abstract: use HighlyVariableGeneSet or MarkerGeneSet.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | no | Unique identifier for this gene set, minted by bkbit. |
| `name` | string | yes | Name of the gene set: the [_name] suffix of its var column, e.g. 'standard' for var.highly_variable_genes_standard. The AIT mode schema calls the suffix the taxonomy mode (uns.mode); a column without a suffix gets the name 'standard'. |

### MarkerGeneSet

A curated set of marker genes: genes that distinguish cell types. One per var.marker_genes[_name] column.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `marks` | CellTypeTaxon | no | The cell type taxa that the genes of this set mark. |

### Record types from other models

Linked to from this schema; their fields are defined in their own model.

| Record type | Model | Description |
|-------------|-------|-------------|
| HighlyVariableGeneSet | Cell Taxonomy (AIT) | A computed set of highly variable genes: the genes that vary most across the cells of the taxonomy (or of one taxonomy mode). Used for mapping (scrattch corr.map, seurat.map) and for computing embeddings. One per var.highly_variable_genes[_name] column. |

<!-- schema-properties-end -->
