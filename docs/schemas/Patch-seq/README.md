# BICAN Patch-seq Metadata Schema

Document Status: _Draft for review_

Version: 0.1

Date Created: 12-02-2026

## Overview

Metadata of the Patch-seq data (macaque striatum, Allen Institute): the patched
cell, its electrophysiology recording, image stack and reconstruction, the
stimulus sets, and the electrophysiology, morphology and cell type mapping
features. One row per field in [`Patch-seq.csv`](Patch-seq.csv).

Fields of entities reused from the Library Minimal Metadata (barcoded cell
sample, library aliquot, digital asset) and of the donor are not repeated here.

The table follows the new BICAN schema template (draft). It is reviewed in this
Google Sheet, where the second row of each tab explains the columns:
https://docs.google.com/spreadsheets/d/1glQV0yRzEWfenu-W_dTLwCHBimMu7y81KE4_w_9jgug

<!-- schema-diagrams-start -->
## Diagrams
*Auto-generated from the files in this folder. Do not edit this section manually.*

### The Patch-seq data model

What one patched cell goes through, and where its data end up: the specimen
chain from the donor to the library pool (purple), the files in the archives
(DANDI, BIL, NeMO; blue), the feature sets computed from them (light blue), and
the cell type mapping (orange) to the cell type taxonomy (yellow).

![The Patch-seq data model](entity_process_diagrams/patchseq_data_model.png)

### Record types and their links

The record types of this schema, the links between them (solid purple arrows, with how many records a link may point to) and which record type is a kind of which (dashed gray arrows). Dashed boxes are record types defined in other models. Drawn from the LinkML model.

![Record types of the schema and the links between them](figures/record_types.png)

<!-- schema-diagrams-end -->

<!-- schema-properties-start -->
## Schema properties
*Auto-generated from CSV. Do not edit this section manually.*

**Status:** Draft for review &middot; **Version:** 0.1 &middot; **Date:** 2026-12-02

What the columns of the table mean: [BICAN schema template](../../templates/README.md)

### PatchedCell

A single neuron recorded by patch clamp in a brain slice (Pseq Prov: 'Patched Cell', box 5). Its electrophysiology is recorded, it is filled with biocytin for morphology, and its nucleus is extracted for sequencing (into a BarcodedCellSample).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `dissociated cell sample NHash ID` | string | yes | NIMP generated globally unique identifier for a Dissociated Cell Sample |
| `dissociated cell sample local name` | string | no | The dissociated cell sample local name of the patched cell (cell_label in the feature files), e.g. QN23.26.018.14.04A.02. |
| `patched cell structure` | string | no | Ontological structure assigned to a single patched cell.  This is typically assigned and confirmed after imaging. |
| `t_type` | Cluster | no | The cell's current t-type (transcriptomic type): the taxonomy cluster of its current CellTypeMapping. |

### PatchClampEphysRecording

The patch-clamp recording of one patched cell: one NWB file (on DANDI) with the test sweeps and the sweeps of all stimulus sets.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `content_url` | string | no | Link to the NWB file on DANDI. |
| `acquisition_software` | string | no | The software that ran the recording, e.g. MIES (Igor Pro). |
| `acquisition_software_version` | string | no | The version of the acquisition software, e.g. Release_2.7. |
| `stimulus_set_file` | string | no | The MIES stimulus set file used in the recording, e.g. PS_Stimsets_2023_06_21. |
| `dandi_session_id` | string | no | The session id of the NWB file on DANDI. |
| `dandi_participant_id` | string | no | The participant (subject) id of the NWB file on DANDI. |

### ImageStack

A brightfield z-stack (TIF) of one biocytin-filled cell, taken after the slice was fixed and stained (on BIL). A cell can have several, at different magnifications: 10x to locate the cell in the section, 63x for the reconstruction (Pam, 2026-11-06).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `content_url` | string | no | Link to the TIF image stack on BIL. |
| `magnification` | float | no | The magnification of the objective the stack was taken with, e.g. 10 or 63. |
| `cell_specimen_id` | string | no | The Allen Institute LIMS specimen id of the cell, used as the sample id on BIL, e.g. 965161048. |

### NeuronReconstruction

The 3D reconstruction of one neuron (SWC file, on BIL), traced from its image stack (automated tracing, then manually corrected).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `content_url` | string | no | Link to the SWC file on BIL. |

### StimulusSet

A kind of stimulus applied in the patch-clamp recording: long square, short square, ramp or chirp (white paper, Table 2 and Figure 3). The same stimulus set is used for many cells; the sweeps a cell actually got are in its NWB file.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | string | yes | Name of the stimulus set, e.g. Long Square, Short Square, Ramp, Chirp. |
| `description` | string | no | What the stimulus is and what it is used for. |
| `stimulus_type` | StimulusType | yes | The kind of stimulus. |
| `pulse_duration` | float | no | Duration of one current injection (e.g. 1 s for long square, 3 ms for short square, 20 s for chirp). |
| `amplitude_description` | string | no | The current amplitudes used, e.g. for long square (macaque, paper) '-30 to -110 pA in 20 pA steps; rheobase within 10 pA; 30-130 pA above rheobase in 20 pA steps'. |
| `ramp_rate` | float | no | How fast the current increases. Ramp only. |
| `start_frequency` | float | no | The frequency at the start of the stimulus. Chirp only. |
| `end_frequency` | float | no | The frequency at the end of the stimulus. Chirp only. |
| `stimulus_protocols` | StimulusProtocol | no | The MIES protocols that apply this stimulus set. |

### StimulusProtocol

One MIES protocol (stimulus code), part of a stimulus set, e.g. X3LP_Rheo (long square steps, 10 pA apart, to find the rheobase). Each protocol has a MIES analysis function that decides the next amplitude for each cell while recording.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `name` | string | yes | The MIES stimulus code, e.g. X3LP_Rheo, X6SP_Rheo, C2CHIRPA180503. |
| `description` | string | no | What the protocol does, e.g. '1 s steps, 10 pA apart, to find the rheobase'. |
| `analysis_function` | string | no | The MIES analysis function that runs the protocol and decides the amplitudes, e.g. PSQ_Rheobase, PSQ_DAScale, PSQ_Chirp. |

### FeatureSet

The features computed in one feature extraction run for one cell. The run's provenance (software, version, input file) is stated once here, not on each feature.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `software` | string | no | The software used to compute the features (e.g. IPFX for electrophysiology). |
| `software_version` | string | no | The version of the software. |

### EphysFeatureSet

The electrophysiology features of one patched cell computed from the responses to one stimulus set in its NWB recording.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `stimulus_set` | StimulusSet | yes | The stimulus set whose sweeps the features were computed from. It must match the feature set class: a LongSquareFeatureSet points to the long square StimulusSet, a ShortSquareFeatureSet to short square, a RampFeatureSet to ramp and a ChirpFeatureSet to chirp. Not enforced by the schema yet. |

### LongSquareFeatureSet

Features from the long square sweeps: 1 s current steps from below rest to above rheobase. Includes single AP features at rheobase (_rheo) and at rheobase + ~40 pA (_hero), spike train features, and the cross-sweep features (input resistance, tau, sag, f-I slope, rheobase, resting potential).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `adp_v_last_rheo` | float | no | ADP voltage (only if true ADP exists (dV/dt &gt; 0.5 within 5 ms after spike, followed by further dip)). Sweeps: rheobase. Spike: Value for last spike in sweep. |
| `ahp_delay_5spike` | float | no | AP trough time (time to AHP relative to start of spike). Sweeps: smallest input producing &gt;=5 spikes. Spike: first spike in the sweep. |
| `ahp_delay_hero` | float | no | AP trough time (time to AHP relative to start of spike). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `ahp_delay_ratio_5spike` | float | no | AHP delay ratio (time to AHP/trough (as ratio of ISI, on last ISI)). Sweeps: smallest input producing &gt;=5 spikes. Spike: first spike in the sweep. |
| `ahp_delay_ratio_hero` | float | no | AHP delay ratio (time to AHP/trough (as ratio of ISI, on last ISI)). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `downstroke_adapt_ratio` | float | no | AP downstroke rate (min dV/dt). Spike: Feature value for 4th spike relative to 1st spike. |
| `downstroke_hero` | float | no | AP downstroke rate (min dV/dt). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `downstroke_rheo` | float | no | AP downstroke rate (min dV/dt). Sweeps: rheobase. Spike: first spike in the sweep. |
| `fast_trough_v_hero` | float | no | AP fast AHP (spike offset, end of fast downstroke). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `fast_trough_v_last_rheo` | float | no | AP fast AHP (spike offset, end of fast downstroke). Sweeps: rheobase. Spike: Value for last spike in sweep. |
| `fast_trough_v_rheo` | float | no | AP fast AHP (spike offset, end of fast downstroke). Sweeps: rheobase. Spike: first spike in the sweep. |
| `peak_deltav_5th_adapt_ratio` | float | no | AP height. Spike: Feature value for 5th spike relative to 1st spike. |
| `peak_deltav_adapt_ratio` | float | no | AP height. Spike: Feature value for 4th spike relative to 1st spike. |
| `peak_deltav_hero` | float | no | AP height. Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `peak_deltav_rheo` | float | no | AP height. Sweeps: rheobase. Spike: first spike in the sweep. |
| `peak_v_adapt_ratio` | float | no | Peak of AP. Spike: Feature value for 4th spike relative to 1st spike. |
| `peak_v_hero` | float | no | Peak of AP. Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `peak_v_rheo` | float | no | Peak of AP. Sweeps: rheobase. Spike: first spike in the sweep. |
| `postap_slope_hero` | float | no | ADP rate (dV/dt 0.5 ms after spike offset). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `postap_slope_rheo` | float | no | ADP rate (dV/dt 0.5 ms after spike offset). Sweeps: rheobase. Spike: first spike in the sweep. |
| `threshold_v_adapt_ratio` | float | no | AP threshold. Spike: Feature value for 4th spike relative to 1st spike. |
| `threshold_v_hero` | float | no | AP threshold. Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `threshold_v_rheo` | float | no | AP threshold. Sweeps: rheobase. Spike: first spike in the sweep. |
| `trough_t_hero` | float | no | AP trough absolute time. Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `trough_t_rheo` | float | no | AP trough absolute time. Sweeps: rheobase. Spike: first spike in the sweep. |
| `trough_v_hero` | float | no | AP trough (minimum voltage during ISI). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `trough_v_rheo` | float | no | AP trough (minimum voltage during ISI). Sweeps: rheobase. Spike: first spike in the sweep. |
| `upstroke_adapt_ratio` | float | no | AP upstroke rate (max dV/dt). Spike: Feature value for 4th spike relative to 1st spike. |
| `upstroke_downstroke_ratio_hero` | float | no | AP upstroke/downstroke ratio (If not specified, spike features are for first spike in sweep). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `upstroke_downstroke_ratio_rheo` | float | no | AP upstroke/downstroke ratio (If not specified, spike features are for first spike in sweep). Sweeps: rheobase. Spike: first spike in the sweep. |
| `upstroke_hero` | float | no | AP upstroke rate (max dV/dt). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `upstroke_rheo` | float | no | AP upstroke rate (max dV/dt). Sweeps: rheobase. Spike: first spike in the sweep. |
| `width_adapt_ratio` | float | no | AP width (FWHM, half-height measured from trough). Spike: Feature value for 4th spike relative to 1st spike. |
| `width_hero` | float | no | AP width (FWHM, half-height measured from trough). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `width_rheo` | float | no | AP width (FWHM, half-height measured from trough). Sweeps: rheobase. Spike: first spike in the sweep. |
| `width_rheo_ms` | float | no | AP width (FWHM, half-height measured from trough). Sweeps: rheobase. Spike: first spike in the sweep. In ms. |
| `width_suprathresh_hero` | float | no | AP width (at half-height measured from threshold). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| `width_suprathresh_rheo` | float | no | AP width (at half-height measured from threshold). Sweeps: rheobase. Spike: first spike in the sweep. |
| `adapt_hero` | float | no | Adaptation index (mean relative change in consecutive ISIs (ordered)). Sweeps: rheobase +40pA or closest. |
| `adapt_mean` | float | no | Adaptation index (mean relative change in consecutive ISIs (ordered)). Sweeps: mean (probably across sweeps; the lookup lists _mean without a description). |
| `avg_rate_hero` | float | no | Mean firing rate. Sweeps: rheobase +40pA or closest. |
| `avg_rate_max` | float | no | Mean firing rate. Sweeps: maximum (probably across sweeps; the lookup lists _max without a description). |
| `avg_rate_rheo` | float | no | Mean firing rate. Sweeps: rheobase. |
| `first_isi_inv_hero` | float | no | Initial firing rate (inverse of first ISI). Sweeps: rheobase +40pA or closest. |
| `first_isi_inv_rheo` | float | no | Initial firing rate (inverse of first ISI). Sweeps: rheobase. |
| `first_isi_rheo` | float | no | First interspike interval. Sweeps: rheobase. |
| `ir_late_hero` | float | no | Irregularity ratio (largest relative change in consecutive ISIs (unordered, last 500 ms only)). Sweeps: rheobase +40pA or closest. |
| `ir_late_mean` | float | no | Irregularity ratio (largest relative change in consecutive ISIs (unordered, last 500 ms only)). Sweeps: mean (probably across sweeps; the lookup lists _mean without a description). |
| `isi_cv_hero` | float | no | ISI coefficient of variation. Sweeps: rheobase +40pA or closest. |
| `isi_cv_mean` | float | no | ISI coefficient of variation. Sweeps: mean (probably across sweeps; the lookup lists _mean without a description). |
| `last_spike_t_hero` | float | no | Time of last spike in 1s step. Sweeps: rheobase +40pA or closest. |
| `latency_hero` | float | no | Latency (stimulus onset to first spike threshold). Sweeps: rheobase +40pA or closest. |
| `latency_rheo` | float | no | Latency (stimulus onset to first spike threshold). Sweeps: rheobase. |
| `fi_fit_slope` | float | no | F-I slope. |
| `input_resistance` | float | no | Input resistance (calculated from peak hyperpolarization). |
| `input_resistance_mohm_qc` | float | no | Input resistance from QC. Not in the lookup. |
| `input_resistance_ss` | float | no | Input resistance (calculated from steady-state hyperpolarization). |
| `rheobase_i` | float | no | Rheobase. |
| `sag` | float | no | Sag fraction. |
| `sag_area` | float | no | Sag integral (integrated area of sag peak (below steady-state)). |
| `sag_area_depol` | float | no | Sag integral for a depolarizing step (probably). Not in the lookup. |
| `sag_depol` | float | no | Sag fraction for a depolarizing step (probably). Not in the lookup. |
| `sag_ratio` | float | no | Sag ratio. Not in the lookup. |
| `sag_tau` | float | no | Sag time constant (exponential fit of relaxation to steady-state after sag peak). |
| `sag_tau_depol` | float | no | Sag time constant for a depolarizing step (probably). Not in the lookup. |
| `tau` | float | no | Membrane time constant. |
| `v_baseline` | float | no | Resting membrane potential. |
| `v_baseline_fi` | float | no | Baseline membrane potential of the f-I (long square) sweeps (probably). Not in the lookup. |
| `vm_for_sag` | float | no | N/A (not really a cell feature) (peak response of sweep chosen for sag analysis (closest to -100 mV)). |

### ShortSquareFeatureSet

Features from the short square sweeps: 3 ms current pulses at the lowest amplitude that elicits one action potential (_short_square).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `downstroke_short_square` | float | no | AP downstroke rate (min dV/dt). Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep. |
| `peak_deltav_short_square` | float | no | AP height. Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep. |
| `threshold_v_short_square` | float | no | AP threshold. Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep. |
| `upstroke_downstroke_ratio_short_square` | float | no | AP upstroke/downstroke ratio (If not specified, spike features are for first spike in sweep). Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep. |
| `upstroke_short_square` | float | no | AP upstroke rate (max dV/dt). Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep. |
| `width_short_square` | float | no | AP width (FWHM, half-height measured from trough). Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep. |
| `width_suprathresh_short_square` | float | no | AP width (at half-height measured from threshold). Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep. |

### RampFeatureSet

Features from the ramp sweeps: current increasing slowly (25 pA/s) until the cell fires (_ramp).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `downstroke_ramp` | float | no | AP downstroke rate (min dV/dt). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| `peak_deltav_ramp` | float | no | AP height. Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| `postap_slope_ramp` | float | no | ADP rate (dV/dt 0.5 ms after spike offset). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| `threshold_v_ramp` | float | no | AP threshold. Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| `trough_v_ramp` | float | no | AP trough (minimum voltage during ISI). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| `upstroke_downstroke_ratio_ramp` | float | no | AP upstroke/downstroke ratio (If not specified, spike features are for first spike in sweep). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| `upstroke_ramp` | float | no | AP upstroke rate (max dV/dt). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| `width_ramp` | float | no | AP width (FWHM, half-height measured from trough). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| `width_suprathresh_ramp` | float | no | AP width (at half-height measured from threshold). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| `threshold_i_ramp` | float | no | Slow ramp rheobase (current at spike onset (only for ramp sweeps)). Sweeps: mean across ramp sweeps. |

### ChirpFeatureSet

Features from the chirp sweeps: a sinusoidal current with increasing frequency (0.2-40 Hz in 20 s), used to measure the impedance and phase response (_chirp).

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `v_baseline_chirp` | float | no | Baseline membrane potential of the chirp sweeps (probably). Not in the lookup. |
| `freq_3db_chirp` | float | no | Frequency where Z is 3dB less than at 0 freq. Sweeps: mean across chirp sweeps. |
| `low_freq_impedance_chirp` | float | no | Low freq impedance. Sweeps: mean across chirp sweeps. |
| `peak_freq_chirp` | float | no | Frequency for maximum impedance (Z) response. Sweeps: mean across chirp sweeps. |
| `peak_impedance_chirp` | float | no | Peak impedance. Sweeps: mean across chirp sweeps. |
| `peak_ratio_chirp` | float | no | Max Z relative to 0-frequency Z. Sweeps: mean across chirp sweeps. |
| `phase_low_chirp` | float | no | Phase response at 0 freq. Sweeps: mean across chirp sweeps. |
| `phase_peak_chirp` | float | no | Phase response at maximum impedance frequency. Sweeps: mean across chirp sweeps. |
| `sync_freq_chirp` | float | no | Frequency where phase response crosses 0. Sweeps: mean across chirp sweeps. |
| `total_inductive_phase_chirp` | float | no | Integrated area of positive phase response region (at low frequencies if it exists). Sweeps: mean across chirp sweeps. |

### MorphologyFeatureSet

The morphology features of one neuron, computed from its reconstruction.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `neurite_sholl_pc0` | float | no | Neurite Sholl pc 0. |
| `neurite_sholl_pc1` | float | no | Neurite Sholl pc 1. |
| `axon_sholl_pc0` | float | no | Axon Sholl pc 0. |
| `axon_sholl_pc1` | float | no | Axon Sholl pc 1. |
| `dendrite_sholl_pc0` | float | no | Dendrite Sholl pc 0. |
| `dendrite_sholl_pc1` | float | no | Dendrite Sholl pc 1. |
| `axon_bias_dorsal` | float | no | Vertical axon bias. |
| `axon_bias_medial` | float | no | Horizontal axon bias. |
| `axon_exit_distance` | float | no | Axon exit distance. |
| `axon_exit_theta_coronal` | float | no | Axon exit theta. |
| `axon_extent_dorsal` | float | no | Vertical axon extent. |
| `axon_extent_medial` | float | no | Horizontal axon extent. |
| `axon_max_branch_order` | integer | no | Max axon branch order. |
| `axon_max_euclidean_distance` | float | no | Max axon euclidean distance. |
| `axon_max_path_distance` | float | no | Max axon path distance. |
| `axon_mean_contraction` | float | no | Mean axon contraction. |
| `axon_num_branches` | integer | no | Number of axon branches. |
| `axon_soma_percentile_dorsal` | float | no | Vertical axon soma percentile. |
| `axon_soma_percentile_medial` | float | no | Horizontal axon soma percentile. |
| `axon_total_length` | float | no | Axon total length. |
| `basal_dendrite_bias_dorsal` | float | no | Vertical basal bias. |
| `basal_dendrite_bias_medial` | float | no | Horizontal basal bias. |
| `basal_dendrite_calculate_number_of_stems` | integer | no | Number basal stems exiting soma. |
| `basal_dendrite_extent_dorsal` | float | no | Vertical basal extent. |
| `basal_dendrite_extent_medial` | float | no | Horizontal basal extent. |
| `basal_dendrite_max_branch_order` | integer | no | Max basal branch order. |
| `basal_dendrite_max_euclidean_distance` | float | no | Max basal euclidean distance. |
| `basal_dendrite_max_path_distance` | float | no | Max basal path distance. |
| `basal_dendrite_mean_contraction` | float | no | Mean basal contraction. |
| `basal_dendrite_mean_diameter` | float | no | Mean basal diameter. |
| `basal_dendrite_num_branches` | integer | no | Number of basal branches. |
| `basal_dendrite_soma_percentile_dorsal` | float | no | Vertical basal soma percentile. |
| `basal_dendrite_soma_percentile_medial` | float | no | Horizontal basal soma percentile. |
| `basal_dendrite_stem_exit_medial_lateral` | float | no | Basal stem exit medial/lateral. |
| `basal_dendrite_stem_exit_dorsal` | float | no | Basal stem exit dorsal. |
| `basal_dendrite_stem_exit_ventral` | float | no | Basal stem exit ventral. |
| `basal_dendrite_total_length` | float | no | Basal total length. |
| `basal_dendrite_total_surface_area` | float | no | Basal total surface area. |
| `soma_surface_area` | float | no | Soma surface area. |

### CellTypeMapping

The result of mapping one patched cell's transcriptome to a cell type taxonomy with MapMyCells: the cluster it was mapped to, with the MapMyCells confidence values.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `mapping_method` | string | no | The MapMyCells algorithm used, e.g. hierarchical approximate nearest neighbor (HANN). |
| `cluster_accession_id` | string | no | The accession id of the cluster as given in the MMC table, e.g. CS20250428_CLUST_0949. |
| `bootstrapping_probability` | float | no | Fraction of the bootstrap iterations that chose this cluster (probably; MapMyCells documentation, to confirm with Scott). |
| `aggregate_probability` | float | no | Product of the bootstrapping probabilities from the top level down to the cluster (probably; to confirm with Scott). |
| `correlation_coefficient` | float | no | Correlation between the cell and the cluster, on the marker genes (probably; to confirm with Scott). |
| `mapped_cluster` | Cluster | yes | The taxonomy cluster that the cell was mapped to (cell_taxonomy Cluster). |

### Record types from other models

Linked to from this schema; their fields are defined in their own model.

| Record type | Model | Description |
|-------------|-------|-------------|
| DissociatedCellSample | Library Generation | A sample of dissociated cells (for Patch-seq: one patched cell). |
| BarcodedCellSample | Library Generation | The patched cell's nucleus, barcoded for sequencing. |
| LibraryAliquot | Library Generation | An aliquot of the patched cell's sequencing library. |
| DigitalAsset | Library Generation | A file or set of files, e.g. the FASTQ files of a library aliquot on NeMO. |
| Cluster | Cell Taxonomy | A cluster of a cell type taxonomy. |
| CellTypeTaxonomy | Cell Taxonomy | A cell type taxonomy. |

<!-- schema-properties-end -->
