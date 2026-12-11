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

## Diagrams

### The Patch-seq data model

What one patched cell goes through, and where its data end up: the specimen
chain from the donor to the library pool (purple), the files in the archives
(DANDI, BIL, NeMO; blue), the feature sets computed from them (light blue), and
the cell type mapping (orange) to the cell type taxonomy (yellow).

![The Patch-seq data model: the specimen chain from donor to library pool with the patched cell; the electrophysiology recording in DANDI, the image stack and neuron reconstruction in BIL, and the sequence data in NeMO; the electrophysiology and morphology feature sets; the cell type mapping and the cell type taxonomy](figures/patchseq_model.png)

### Record types and their links

The record types of this schema (the Record Type column of the table), the
links between them (solid purple arrows, with how many records a link may
point to) and which record type is a kind of which (dashed gray arrows).
Dashed boxes are record types defined in other models. Generated from the
LinkML model.

![Record types of the Patch-seq schema and the links between them](figures/patchseq_classes.png)

<!-- schema-properties-start -->
## Schema properties
*Auto-generated from CSV. Do not edit this section manually.*

**Status:** Draft for review &middot; **Version:** 0.1 &middot; **Date:** 2026-12-02

### Properties

#### PatchedCell

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`dissociated cell sample NHash ID`](#dissociated-cell-sample-nhash-id) | string | yes | NIMP:dissociated_cell_sample_nhash_id\|AIBS:Dissociated Cell Sample NHash ID | NIMP generated globally unique identifier for a Dissociated Cell Sample |
| [`dissociated cell sample local name`](#dissociated-cell-sample-local-name) | string | no | AIBS:Dissociated Cell Sample Local Name | The dissociated cell sample local name of the patched cell (cell_label in the feature files), e.g. QN23.26.018.14.04A.02… |
| [`patched cell structure`](#patched-cell-structure) | string | no | NIMP:patched_cell_structure\|AIBS:structure_dhba | Ontological structure assigned to a single patched cell.  This is typically assigned and confirmed after imaging. |
| [`t_type`](#t_type) | Cluster | no | — | The cell&#x27;s current t-type (transcriptomic type): the taxonomy cluster of its current CellTypeMapping. |

#### PatchClampEphysRecording

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`content_url`](#patchclampephysrecording-content_url) | string | no | AIBS:dandi_file_url | Link to the NWB file on DANDI. |
| [`acquisition_software`](#acquisition_software) | string | no | — | The software that ran the recording, e.g. MIES (Igor Pro). |
| [`acquisition_software_version`](#acquisition_software_version) | string | no | — | The version of the acquisition software, e.g. Release_2.7. |
| [`stimulus_set_file`](#stimulus_set_file) | string | no | — | The MIES stimulus set file used in the recording, e.g. PS_Stimsets_2023_06_21. |
| [`dandi_session_id`](#dandi_session_id) | string | no | AIBS:dandi_session_id | The session id of the NWB file on DANDI. |
| [`dandi_participant_id`](#dandi_participant_id) | string | no | AIBS:dandi_participant_id | The participant (subject) id of the NWB file on DANDI. |

#### ImageStack

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`content_url`](#imagestack-content_url) | string | no | AIBS:bil_url_tiff | Link to the TIF image stack on BIL. |
| [`magnification`](#magnification) | float | no | — | The magnification of the objective the stack was taken with, e.g. 10 or 63. |
| [`cell_specimen_id`](#cell_specimen_id) | string | no | AIBS:cell_specimen_id (BIL Sample Local ID) | The Allen Institute LIMS specimen id of the cell, used as the sample id on BIL, e.g. 965161048. |

#### NeuronReconstruction

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`content_url`](#neuronreconstruction-content_url) | string | no | AIBS:bil_url_swc | Link to the SWC file on BIL. |

#### StimulusSet

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`name`](#stimulusset-name) | string | yes | — | Name of the stimulus set, e.g. Long Square, Short Square, Ramp, Chirp. |
| [`description`](#stimulusset-description) | string | no | — | What the stimulus is and what it is used for. |
| [`stimulus_type`](#stimulus_type) | StimulusType | yes | — | The kind of stimulus. |
| [`pulse_duration`](#pulse_duration) | float | no | — | Duration of one current injection (e.g. 1 s for long square, 3 ms for short square, 20 s for chirp). |
| [`amplitude_description`](#amplitude_description) | string | no | — | The current amplitudes used, e.g. for long square (macaque, paper) &#x27;-30 to -110 pA in 20 pA steps; rheobase within 10 pA… |
| [`ramp_rate`](#ramp_rate) | float | no | — | How fast the current increases. Ramp only. |
| [`start_frequency`](#start_frequency) | float | no | — | The frequency at the start of the stimulus. Chirp only. |
| [`end_frequency`](#end_frequency) | float | no | — | The frequency at the end of the stimulus. Chirp only. |
| [`stimulus_protocols`](#stimulus_protocols) | StimulusProtocol | no | — | The MIES protocols that apply this stimulus set. |

#### StimulusProtocol

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`name`](#stimulusprotocol-name) | string | yes | — | The MIES stimulus code, e.g. X3LP_Rheo, X6SP_Rheo, C2CHIRPA180503. |
| [`description`](#stimulusprotocol-description) | string | no | — | What the protocol does, e.g. &#x27;1 s steps, 10 pA apart, to find the rheobase&#x27;. |
| [`analysis_function`](#analysis_function) | string | no | — | The MIES analysis function that runs the protocol and decides the amplitudes, e.g. PSQ_Rheobase, PSQ_DAScale, PSQ_Chirp. |

#### FeatureSet

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`software`](#software) | string | no | — | The software used to compute the features (e.g. IPFX for electrophysiology). |
| [`software_version`](#software_version) | string | no | — | The version of the software. |

#### EphysFeatureSet

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`stimulus_set`](#stimulus_set) | StimulusSet | yes | — | The stimulus set whose sweeps the features were computed from. It must match the feature set class: a LongSquareFeatureS… |

#### LongSquareFeatureSet

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`adp_v_last_rheo`](#adp_v_last_rheo) | float | no | AIBS:adp_v_last_rheo | ADP voltage (only if true ADP exists (dV/dt &gt; 0.5 within 5 ms after spike, followed by further dip)). Sweeps: rheobase. … |
| [`ahp_delay_5spike`](#ahp_delay_5spike) | float | no | AIBS:ahp_delay_5spike | AP trough time (time to AHP relative to start of spike). Sweeps: smallest input producing &gt;=5 spikes. Spike: first spike… |
| [`ahp_delay_hero`](#ahp_delay_hero) | float | no | AIBS:ahp_delay_hero | AP trough time (time to AHP relative to start of spike). Sweeps: rheobase +40pA or closest. Spike: first spike in the sw… |
| [`ahp_delay_ratio_5spike`](#ahp_delay_ratio_5spike) | float | no | AIBS:ahp_delay_ratio_5spike | AHP delay ratio (time to AHP/trough (as ratio of ISI, on last ISI)). Sweeps: smallest input producing &gt;=5 spikes. Spike:… |
| [`ahp_delay_ratio_hero`](#ahp_delay_ratio_hero) | float | no | AIBS:ahp_delay_ratio_hero | AHP delay ratio (time to AHP/trough (as ratio of ISI, on last ISI)). Sweeps: rheobase +40pA or closest. Spike: first spi… |
| [`downstroke_adapt_ratio`](#downstroke_adapt_ratio) | float | no | AIBS:downstroke_adapt_ratio | AP downstroke rate (min dV/dt). Spike: Feature value for 4th spike relative to 1st spike. |
| [`downstroke_hero`](#downstroke_hero) | float | no | AIBS:downstroke_hero | AP downstroke rate (min dV/dt). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| [`downstroke_rheo`](#downstroke_rheo) | float | no | AIBS:downstroke_rheo | AP downstroke rate (min dV/dt). Sweeps: rheobase. Spike: first spike in the sweep. |
| [`fast_trough_v_hero`](#fast_trough_v_hero) | float | no | AIBS:fast_trough_v_hero | AP fast AHP (spike offset, end of fast downstroke). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| [`fast_trough_v_last_rheo`](#fast_trough_v_last_rheo) | float | no | AIBS:fast_trough_v_last_rheo | AP fast AHP (spike offset, end of fast downstroke). Sweeps: rheobase. Spike: Value for last spike in sweep. |
| [`fast_trough_v_rheo`](#fast_trough_v_rheo) | float | no | AIBS:fast_trough_v_rheo | AP fast AHP (spike offset, end of fast downstroke). Sweeps: rheobase. Spike: first spike in the sweep. |
| [`peak_deltav_5th_adapt_ratio`](#peak_deltav_5th_adapt_ratio) | float | no | AIBS:peak_deltav_5th_adapt_ratio | AP height. Spike: Feature value for 5th spike relative to 1st spike. |
| [`peak_deltav_adapt_ratio`](#peak_deltav_adapt_ratio) | float | no | AIBS:peak_deltav_adapt_ratio | AP height. Spike: Feature value for 4th spike relative to 1st spike. |
| [`peak_deltav_hero`](#peak_deltav_hero) | float | no | AIBS:peak_deltav_hero | AP height. Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| [`peak_deltav_rheo`](#peak_deltav_rheo) | float | no | AIBS:peak_deltav_rheo | AP height. Sweeps: rheobase. Spike: first spike in the sweep. |
| [`peak_v_adapt_ratio`](#peak_v_adapt_ratio) | float | no | AIBS:peak_v_adapt_ratio | Peak of AP. Spike: Feature value for 4th spike relative to 1st spike. |
| [`peak_v_hero`](#peak_v_hero) | float | no | AIBS:peak_v_hero | Peak of AP. Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| [`peak_v_rheo`](#peak_v_rheo) | float | no | AIBS:peak_v_rheo | Peak of AP. Sweeps: rheobase. Spike: first spike in the sweep. |
| [`postap_slope_hero`](#postap_slope_hero) | float | no | AIBS:postap_slope_hero | ADP rate (dV/dt 0.5 ms after spike offset). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| [`postap_slope_rheo`](#postap_slope_rheo) | float | no | AIBS:postap_slope_rheo | ADP rate (dV/dt 0.5 ms after spike offset). Sweeps: rheobase. Spike: first spike in the sweep. |
| [`threshold_v_adapt_ratio`](#threshold_v_adapt_ratio) | float | no | AIBS:threshold_v_adapt_ratio | AP threshold. Spike: Feature value for 4th spike relative to 1st spike. |
| [`threshold_v_hero`](#threshold_v_hero) | float | no | AIBS:threshold_v_hero | AP threshold. Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| [`threshold_v_rheo`](#threshold_v_rheo) | float | no | AIBS:threshold_v_rheo | AP threshold. Sweeps: rheobase. Spike: first spike in the sweep. |
| [`trough_t_hero`](#trough_t_hero) | float | no | AIBS:trough_t_hero | AP trough absolute time. Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| [`trough_t_rheo`](#trough_t_rheo) | float | no | AIBS:trough_t_rheo | AP trough absolute time. Sweeps: rheobase. Spike: first spike in the sweep. |
| [`trough_v_hero`](#trough_v_hero) | float | no | AIBS:trough_v_hero | AP trough (minimum voltage during ISI). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| [`trough_v_rheo`](#trough_v_rheo) | float | no | AIBS:trough_v_rheo | AP trough (minimum voltage during ISI). Sweeps: rheobase. Spike: first spike in the sweep. |
| [`upstroke_adapt_ratio`](#upstroke_adapt_ratio) | float | no | AIBS:upstroke_adapt_ratio | AP upstroke rate (max dV/dt). Spike: Feature value for 4th spike relative to 1st spike. |
| [`upstroke_downstroke_ratio_hero`](#upstroke_downstroke_ratio_hero) | float | no | AIBS:upstroke_downstroke_ratio_hero | AP upstroke/downstroke ratio (If not specified, spike features are for first spike in sweep). Sweeps: rheobase +40pA or … |
| [`upstroke_downstroke_ratio_rheo`](#upstroke_downstroke_ratio_rheo) | float | no | AIBS:upstroke_downstroke_ratio_rheo | AP upstroke/downstroke ratio (If not specified, spike features are for first spike in sweep). Sweeps: rheobase. Spike: f… |
| [`upstroke_hero`](#upstroke_hero) | float | no | AIBS:upstroke_hero | AP upstroke rate (max dV/dt). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| [`upstroke_rheo`](#upstroke_rheo) | float | no | AIBS:upstroke_rheo | AP upstroke rate (max dV/dt). Sweeps: rheobase. Spike: first spike in the sweep. |
| [`width_adapt_ratio`](#width_adapt_ratio) | float | no | AIBS:width_adapt_ratio | AP width (FWHM, half-height measured from trough). Spike: Feature value for 4th spike relative to 1st spike. |
| [`width_hero`](#width_hero) | float | no | AIBS:width_hero | AP width (FWHM, half-height measured from trough). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| [`width_rheo`](#width_rheo) | float | no | AIBS:width_rheo | AP width (FWHM, half-height measured from trough). Sweeps: rheobase. Spike: first spike in the sweep. |
| [`width_rheo_ms`](#width_rheo_ms) | float | no | AIBS:width_rheo_ms | AP width (FWHM, half-height measured from trough). Sweeps: rheobase. Spike: first spike in the sweep. In ms. |
| [`width_suprathresh_hero`](#width_suprathresh_hero) | float | no | AIBS:width_suprathresh_hero | AP width (at half-height measured from threshold). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep. |
| [`width_suprathresh_rheo`](#width_suprathresh_rheo) | float | no | AIBS:width_suprathresh_rheo | AP width (at half-height measured from threshold). Sweeps: rheobase. Spike: first spike in the sweep. |
| [`adapt_hero`](#adapt_hero) | float | no | AIBS:adapt_hero | Adaptation index (mean relative change in consecutive ISIs (ordered)). Sweeps: rheobase +40pA or closest. |
| [`adapt_mean`](#adapt_mean) | float | no | AIBS:adapt_mean | Adaptation index (mean relative change in consecutive ISIs (ordered)). Sweeps: mean (probably across sweeps; the lookup … |
| [`avg_rate_hero`](#avg_rate_hero) | float | no | AIBS:avg_rate_hero | Mean firing rate. Sweeps: rheobase +40pA or closest. |
| [`avg_rate_max`](#avg_rate_max) | float | no | AIBS:avg_rate_max | Mean firing rate. Sweeps: maximum (probably across sweeps; the lookup lists _max without a description). |
| [`avg_rate_rheo`](#avg_rate_rheo) | float | no | AIBS:avg_rate_rheo | Mean firing rate. Sweeps: rheobase. |
| [`first_isi_inv_hero`](#first_isi_inv_hero) | float | no | AIBS:first_isi_inv_hero | Initial firing rate (inverse of first ISI). Sweeps: rheobase +40pA or closest. |
| [`first_isi_inv_rheo`](#first_isi_inv_rheo) | float | no | AIBS:first_isi_inv_rheo | Initial firing rate (inverse of first ISI). Sweeps: rheobase. |
| [`first_isi_rheo`](#first_isi_rheo) | float | no | AIBS:first_isi_rheo | First interspike interval. Sweeps: rheobase. |
| [`ir_late_hero`](#ir_late_hero) | float | no | AIBS:ir_late_hero | Irregularity ratio (largest relative change in consecutive ISIs (unordered, last 500 ms only)). Sweeps: rheobase +40pA o… |
| [`ir_late_mean`](#ir_late_mean) | float | no | AIBS:ir_late_mean | Irregularity ratio (largest relative change in consecutive ISIs (unordered, last 500 ms only)). Sweeps: mean (probably a… |
| [`isi_cv_hero`](#isi_cv_hero) | float | no | AIBS:isi_cv_hero | ISI coefficient of variation. Sweeps: rheobase +40pA or closest. |
| [`isi_cv_mean`](#isi_cv_mean) | float | no | AIBS:isi_cv_mean | ISI coefficient of variation. Sweeps: mean (probably across sweeps; the lookup lists _mean without a description). |
| [`last_spike_t_hero`](#last_spike_t_hero) | float | no | AIBS:last_spike_t_hero | Time of last spike in 1s step. Sweeps: rheobase +40pA or closest. |
| [`latency_hero`](#latency_hero) | float | no | AIBS:latency_hero | Latency (stimulus onset to first spike threshold). Sweeps: rheobase +40pA or closest. |
| [`latency_rheo`](#latency_rheo) | float | no | AIBS:latency_rheo | Latency (stimulus onset to first spike threshold). Sweeps: rheobase. |
| [`fi_fit_slope`](#fi_fit_slope) | float | no | AIBS:fi_fit_slope | F-I slope. |
| [`input_resistance`](#input_resistance) | float | no | AIBS:input_resistance | Input resistance (calculated from peak hyperpolarization). |
| [`input_resistance_mohm_qc`](#input_resistance_mohm_qc) | float | no | AIBS:input_resistance_mohm_qc | Input resistance from QC. Not in the lookup. |
| [`input_resistance_ss`](#input_resistance_ss) | float | no | AIBS:input_resistance_ss | Input resistance (calculated from steady-state hyperpolarization). |
| [`rheobase_i`](#rheobase_i) | float | no | AIBS:rheobase_i | Rheobase. |
| [`sag`](#sag) | float | no | AIBS:sag | Sag fraction. |
| [`sag_area`](#sag_area) | float | no | AIBS:sag_area | Sag integral (integrated area of sag peak (below steady-state)). |
| [`sag_area_depol`](#sag_area_depol) | float | no | AIBS:sag_area_depol | Sag integral for a depolarizing step (probably). Not in the lookup. |
| [`sag_depol`](#sag_depol) | float | no | AIBS:sag_depol | Sag fraction for a depolarizing step (probably). Not in the lookup. |
| [`sag_ratio`](#sag_ratio) | float | no | AIBS:sag_ratio | Sag ratio. Not in the lookup. |
| [`sag_tau`](#sag_tau) | float | no | AIBS:sag_tau | Sag time constant (exponential fit of relaxation to steady-state after sag peak). |
| [`sag_tau_depol`](#sag_tau_depol) | float | no | AIBS:sag_tau_depol | Sag time constant for a depolarizing step (probably). Not in the lookup. |
| [`tau`](#tau) | float | no | AIBS:tau | Membrane time constant. |
| [`v_baseline`](#v_baseline) | float | no | AIBS:v_baseline | Resting membrane potential. |
| [`v_baseline_fi`](#v_baseline_fi) | float | no | AIBS:v_baseline_FI | Baseline membrane potential of the f-I (long square) sweeps (probably). Not in the lookup. |
| [`vm_for_sag`](#vm_for_sag) | float | no | AIBS:vm_for_sag | N/A (not really a cell feature) (peak response of sweep chosen for sag analysis (closest to -100 mV)). |

#### ShortSquareFeatureSet

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`downstroke_short_square`](#downstroke_short_square) | float | no | AIBS:downstroke_short_square | AP downstroke rate (min dV/dt). Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike i… |
| [`peak_deltav_short_square`](#peak_deltav_short_square) | float | no | AIBS:peak_deltav_short_square | AP height. Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep. |
| [`threshold_v_short_square`](#threshold_v_short_square) | float | no | AIBS:threshold_v_short_square | AP threshold. Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep. |
| [`upstroke_downstroke_ratio_short_square`](#upstroke_downstroke_ratio_short_square) | float | no | AIBS:upstroke_downstroke_ratio_short_square | AP upstroke/downstroke ratio (If not specified, spike features are for first spike in sweep). Sweeps: mean across short … |
| [`upstroke_short_square`](#upstroke_short_square) | float | no | AIBS:upstroke_short_square | AP upstroke rate (max dV/dt). Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in … |
| [`width_short_square`](#width_short_square) | float | no | AIBS:width_short_square | AP width (FWHM, half-height measured from trough). Sweeps: mean across short square sweeps at minimum spiking current. S… |
| [`width_suprathresh_short_square`](#width_suprathresh_short_square) | float | no | AIBS:width_suprathresh_short_square | AP width (at half-height measured from threshold). Sweeps: mean across short square sweeps at minimum spiking current. S… |

#### RampFeatureSet

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`downstroke_ramp`](#downstroke_ramp) | float | no | AIBS:downstroke_ramp | AP downstroke rate (min dV/dt). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| [`peak_deltav_ramp`](#peak_deltav_ramp) | float | no | AIBS:peak_deltav_ramp | AP height. Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| [`postap_slope_ramp`](#postap_slope_ramp) | float | no | AIBS:postap_slope_ramp | ADP rate (dV/dt 0.5 ms after spike offset). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| [`threshold_v_ramp`](#threshold_v_ramp) | float | no | AIBS:threshold_v_ramp | AP threshold. Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| [`trough_v_ramp`](#trough_v_ramp) | float | no | AIBS:trough_v_ramp | AP trough (minimum voltage during ISI). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| [`upstroke_downstroke_ratio_ramp`](#upstroke_downstroke_ratio_ramp) | float | no | AIBS:upstroke_downstroke_ratio_ramp | AP upstroke/downstroke ratio (If not specified, spike features are for first spike in sweep). Sweeps: mean across ramp s… |
| [`upstroke_ramp`](#upstroke_ramp) | float | no | AIBS:upstroke_ramp | AP upstroke rate (max dV/dt). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| [`width_ramp`](#width_ramp) | float | no | AIBS:width_ramp | AP width (FWHM, half-height measured from trough). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| [`width_suprathresh_ramp`](#width_suprathresh_ramp) | float | no | AIBS:width_suprathresh_ramp | AP width (at half-height measured from threshold). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep. |
| [`threshold_i_ramp`](#threshold_i_ramp) | float | no | AIBS:threshold_i_ramp | Slow ramp rheobase (current at spike onset (only for ramp sweeps)). Sweeps: mean across ramp sweeps. |

#### ChirpFeatureSet

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`v_baseline_chirp`](#v_baseline_chirp) | float | no | AIBS:v_baseline_chirp | Baseline membrane potential of the chirp sweeps (probably). Not in the lookup. |
| [`freq_3db_chirp`](#freq_3db_chirp) | float | no | AIBS:3db_freq_chirp | Frequency where Z is 3dB less than at 0 freq. Sweeps: mean across chirp sweeps. |
| [`low_freq_impedance_chirp`](#low_freq_impedance_chirp) | float | no | AIBS:low_freq_impedance_chirp | Low freq impedance. Sweeps: mean across chirp sweeps. |
| [`peak_freq_chirp`](#peak_freq_chirp) | float | no | AIBS:peak_freq_chirp | Frequency for maximum impedance (Z) response. Sweeps: mean across chirp sweeps. |
| [`peak_impedance_chirp`](#peak_impedance_chirp) | float | no | AIBS:peak_impedance_chirp | Peak impedance. Sweeps: mean across chirp sweeps. |
| [`peak_ratio_chirp`](#peak_ratio_chirp) | float | no | AIBS:peak_ratio_chirp | Max Z relative to 0-frequency Z. Sweeps: mean across chirp sweeps. |
| [`phase_low_chirp`](#phase_low_chirp) | float | no | AIBS:phase_low_chirp | Phase response at 0 freq. Sweeps: mean across chirp sweeps. |
| [`phase_peak_chirp`](#phase_peak_chirp) | float | no | AIBS:phase_peak_chirp | Phase response at maximum impedance frequency. Sweeps: mean across chirp sweeps. |
| [`sync_freq_chirp`](#sync_freq_chirp) | float | no | AIBS:sync_freq_chirp | Frequency where phase response crosses 0. Sweeps: mean across chirp sweeps. |
| [`total_inductive_phase_chirp`](#total_inductive_phase_chirp) | float | no | AIBS:total_inductive_phase_chirp | Integrated area of positive phase response region (at low frequencies if it exists). Sweeps: mean across chirp sweeps. |

#### MorphologyFeatureSet

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`neurite_sholl_pc0`](#neurite_sholl_pc0) | float | no | AIBS:23_Sholl_PC0 | Neurite Sholl pc 0. |
| [`neurite_sholl_pc1`](#neurite_sholl_pc1) | float | no | AIBS:23_Sholl_PC1 | Neurite Sholl pc 1. |
| [`axon_sholl_pc0`](#axon_sholl_pc0) | float | no | AIBS:2_Sholl_PC0 | Axon Sholl pc 0. |
| [`axon_sholl_pc1`](#axon_sholl_pc1) | float | no | AIBS:2_Sholl_PC1 | Axon Sholl pc 1. |
| [`dendrite_sholl_pc0`](#dendrite_sholl_pc0) | float | no | AIBS:3_Sholl_PC0 | Dendrite Sholl pc 0. |
| [`dendrite_sholl_pc1`](#dendrite_sholl_pc1) | float | no | AIBS:3_Sholl_PC1 | Dendrite Sholl pc 1. |
| [`axon_bias_dorsal`](#axon_bias_dorsal) | float | no | AIBS:axon_bias_dorsal | Vertical axon bias. |
| [`axon_bias_medial`](#axon_bias_medial) | float | no | AIBS:axon_bias_medial | Horizontal axon bias. |
| [`axon_exit_distance`](#axon_exit_distance) | float | no | AIBS:axon_exit_distance | Axon exit distance. |
| [`axon_exit_theta_coronal`](#axon_exit_theta_coronal) | float | no | AIBS:axon_exit_theta_coronal | Axon exit theta. |
| [`axon_extent_dorsal`](#axon_extent_dorsal) | float | no | AIBS:axon_extent_dorsal | Vertical axon extent. |
| [`axon_extent_medial`](#axon_extent_medial) | float | no | AIBS:axon_extent_medial | Horizontal axon extent. |
| [`axon_max_branch_order`](#axon_max_branch_order) | integer | no | AIBS:axon_max_branch_order | Max axon branch order. |
| [`axon_max_euclidean_distance`](#axon_max_euclidean_distance) | float | no | AIBS:axon_max_euclidean_distance | Max axon euclidean distance. |
| [`axon_max_path_distance`](#axon_max_path_distance) | float | no | AIBS:axon_max_path_distance | Max axon path distance. |
| [`axon_mean_contraction`](#axon_mean_contraction) | float | no | AIBS:axon_mean_contraction | Mean axon contraction. |
| [`axon_num_branches`](#axon_num_branches) | integer | no | AIBS:axon_num_branches | Number of axon branches. |
| [`axon_soma_percentile_dorsal`](#axon_soma_percentile_dorsal) | float | no | AIBS:axon_soma_percentile_dorsal | Vertical axon soma percentile. |
| [`axon_soma_percentile_medial`](#axon_soma_percentile_medial) | float | no | AIBS:axon_soma_percentile_medial | Horizontal axon soma percentile. |
| [`axon_total_length`](#axon_total_length) | float | no | AIBS:axon_total_length | Axon total length. |
| [`basal_dendrite_bias_dorsal`](#basal_dendrite_bias_dorsal) | float | no | AIBS:basal_dendrite_bias_dorsal | Vertical basal bias. |
| [`basal_dendrite_bias_medial`](#basal_dendrite_bias_medial) | float | no | AIBS:basal_dendrite_bias_medial | Horizontal basal bias. |
| [`basal_dendrite_calculate_number_of_stems`](#basal_dendrite_calculate_number_of_stems) | integer | no | AIBS:basal_dendrite_calculate_number_of_stems | Number basal stems exiting soma. |
| [`basal_dendrite_extent_dorsal`](#basal_dendrite_extent_dorsal) | float | no | AIBS:basal_dendrite_extent_dorsal | Vertical basal extent. |
| [`basal_dendrite_extent_medial`](#basal_dendrite_extent_medial) | float | no | AIBS:basal_dendrite_extent_medial | Horizontal basal extent. |
| [`basal_dendrite_max_branch_order`](#basal_dendrite_max_branch_order) | integer | no | AIBS:basal_dendrite_max_branch_order | Max basal branch order. |
| [`basal_dendrite_max_euclidean_distance`](#basal_dendrite_max_euclidean_distance) | float | no | AIBS:basal_dendrite_max_euclidean_distance | Max basal euclidean distance. |
| [`basal_dendrite_max_path_distance`](#basal_dendrite_max_path_distance) | float | no | AIBS:basal_dendrite_max_path_distance | Max basal path distance. |
| [`basal_dendrite_mean_contraction`](#basal_dendrite_mean_contraction) | float | no | AIBS:basal_dendrite_mean_contraction | Mean basal contraction. |
| [`basal_dendrite_mean_diameter`](#basal_dendrite_mean_diameter) | float | no | AIBS:basal_dendrite_mean_diameter | Mean basal diameter. |
| [`basal_dendrite_num_branches`](#basal_dendrite_num_branches) | integer | no | AIBS:basal_dendrite_num_branches | Number of basal branches. |
| [`basal_dendrite_soma_percentile_dorsal`](#basal_dendrite_soma_percentile_dorsal) | float | no | AIBS:basal_dendrite_soma_percentile_dorsal | Vertical basal soma percentile. |
| [`basal_dendrite_soma_percentile_medial`](#basal_dendrite_soma_percentile_medial) | float | no | AIBS:basal_dendrite_soma_percentile_medial | Horizontal basal soma percentile. |
| [`basal_dendrite_stem_exit_medial_lateral`](#basal_dendrite_stem_exit_medial_lateral) | float | no | AIBS:basal_dendrite_stem_exit_MedialLateral | Basal stem exit medial/lateral. |
| [`basal_dendrite_stem_exit_dorsal`](#basal_dendrite_stem_exit_dorsal) | float | no | AIBS:basal_dendrite_stem_exit_dorsal | Basal stem exit dorsal. |
| [`basal_dendrite_stem_exit_ventral`](#basal_dendrite_stem_exit_ventral) | float | no | AIBS:basal_dendrite_stem_exit_ventral | Basal stem exit ventral. |
| [`basal_dendrite_total_length`](#basal_dendrite_total_length) | float | no | AIBS:basal_dendrite_total_length | Basal total length. |
| [`basal_dendrite_total_surface_area`](#basal_dendrite_total_surface_area) | float | no | AIBS:basal_dendrite_total_surface_area | Basal total surface area. |
| [`soma_surface_area`](#soma_surface_area) | float | no | AIBS:soma_surface_area | Soma surface area. |

#### CellTypeMapping

| Property | Type | Required | Aliases | Description |
|----------|------|----------|---------|-------------|
| [`mapping_method`](#mapping_method) | string | no | — | The MapMyCells algorithm used, e.g. hierarchical approximate nearest neighbor (HANN). |
| [`cluster_accession_id`](#cluster_accession_id) | string | no | AIBS:Cluster_label | The accession id of the cluster as given in the MMC table, e.g. CS20250428_CLUST_0949. |
| [`bootstrapping_probability`](#bootstrapping_probability) | float | no | AIBS:Cluster_bootstrapping_probability | Fraction of the bootstrap iterations that chose this cluster (probably; MapMyCells documentation, to confirm with Scott)… |
| [`aggregate_probability`](#aggregate_probability) | float | no | AIBS:Cluster_aggregate_probability | Product of the bootstrapping probabilities from the top level down to the cluster (probably; to confirm with Scott). |
| [`correlation_coefficient`](#correlation_coefficient) | float | no | AIBS:Cluster_correlation_coefficient | Correlation between the cell and the cluster, on the marker genes (probably; to confirm with Scott). |
| [`mapped_cluster`](#mapped_cluster) | Cluster | yes | — | The taxonomy cluster that the cell was mapped to (cell_taxonomy Cluster). |

### Property Details

#### PatchedCell

<div id="dissociated-cell-sample-nhash-id" class="field-detail">
<h5><code>dissociated cell sample NHash ID</code> <em>(required)</em></h5>
<ul>
<li><strong>BICAN UUID:</strong> <code>9b18ee42-7e93-44f1-a1d3-f811eb3b777b</code></li>
<li><strong>NHash ID:</strong> <code>PD-IDIDXT26</code></li>
<li><strong>Data Type:</strong> <code>string</code></li>
<li><strong>Aliases:</strong> NIMP:dissociated_cell_sample_nhash_id|AIBS:Dissociated Cell Sample NHash ID</li>
<li><strong>Example:</strong> <code>DC-IHJLHY553675</code></li>
</ul>
<p>NIMP generated globally unique identifier for a Dissociated Cell Sample</p>
</div>

<div id="dissociated-cell-sample-local-name" class="field-detail">
<h5><code>dissociated cell sample local name</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
<li><strong>Aliases:</strong> AIBS:Dissociated Cell Sample Local Name</li>
<li><strong>Example:</strong> <code>Q19.26.014.11.04.01</code></li>
</ul>
<p>The dissociated cell sample local name of the patched cell (cell_label in the feature files), e.g. QN23.26.018.14.04A.02.</p>
</div>

<div id="patched-cell-structure" class="field-detail">
<h5><code>patched cell structure</code> <em>(optional)</em></h5>
<ul>
<li><strong>BICAN UUID:</strong> <code>7636b4c8-12f6-4b33-bdc6-c2f1a3b1c953</code></li>
<li><strong>NHash ID:</strong> <code>PD-RCRCEV39</code></li>
<li><strong>Data Type:</strong> <code>string</code></li>
<li><strong>Aliases:</strong> NIMP:patched_cell_structure|AIBS:structure_dhba</li>
<li><strong>Example:</strong> <code>Pu</code></li>
</ul>
<p>Ontological structure assigned to a single patched cell.  This is typically assigned and confirmed after imaging.</p>
<p><strong>Permissible values:</strong> <code>a NIMP controlled vocabulary (to be linked)</code></p>
</div>

<div id="t_type" class="field-detail">
<h5><code>t_type</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>Cluster</code></li>
</ul>
<p>The cell&#x27;s current t-type (transcriptomic type): the taxonomy cluster of its current CellTypeMapping.</p>
</div>

#### PatchClampEphysRecording

<div id="patchclampephysrecording-content_url" class="field-detail">
<h5><code>content_url</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
<li><strong>Aliases:</strong> AIBS:dandi_file_url</li>
<li><strong>Example:</strong> <code>https://api.dandiarchive.org/api/assets/fa18d5e5-a544-452a-83bc-78c54d67d0da/download/</code></li>
</ul>
<p>Link to the NWB file on DANDI.</p>
</div>

<div id="acquisition_software" class="field-detail">
<h5><code>acquisition_software</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
</ul>
<p>The software that ran the recording, e.g. MIES (Igor Pro).</p>
</div>

<div id="acquisition_software_version" class="field-detail">
<h5><code>acquisition_software_version</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
</ul>
<p>The version of the acquisition software, e.g. Release_2.7.</p>
</div>

<div id="stimulus_set_file" class="field-detail">
<h5><code>stimulus_set_file</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
</ul>
<p>The MIES stimulus set file used in the recording, e.g. PS_Stimsets_2023_06_21.</p>
</div>

<div id="dandi_session_id" class="field-detail">
<h5><code>dandi_session_id</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
<li><strong>Aliases:</strong> AIBS:dandi_session_id</li>
<li><strong>Example:</strong> <code>ses-1216178721</code></li>
</ul>
<p>The session id of the NWB file on DANDI.</p>
</div>

<div id="dandi_participant_id" class="field-detail">
<h5><code>dandi_participant_id</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
<li><strong>Aliases:</strong> AIBS:dandi_participant_id</li>
<li><strong>Example:</strong> <code>sub-1216132605</code></li>
</ul>
<p>The participant (subject) id of the NWB file on DANDI.</p>
</div>

#### ImageStack

<div id="imagestack-content_url" class="field-detail">
<h5><code>content_url</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
<li><strong>Aliases:</strong> AIBS:bil_url_tiff</li>
<li><strong>Example:</strong> <code>https://download.brainimagelibrary.org/76/31/7631c79a47494092/965504639</code></li>
</ul>
<p>Link to the TIF image stack on BIL.</p>
</div>

<div id="magnification" class="field-detail">
<h5><code>magnification</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>The magnification of the objective the stack was taken with, e.g. 10 or 63.</p>
</div>

<div id="cell_specimen_id" class="field-detail">
<h5><code>cell_specimen_id</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
<li><strong>Aliases:</strong> AIBS:cell_specimen_id (BIL Sample Local ID)</li>
<li><strong>Example:</strong> <code>965161048</code></li>
</ul>
<p>The Allen Institute LIMS specimen id of the cell, used as the sample id on BIL, e.g. 965161048.</p>
</div>

#### NeuronReconstruction

<div id="neuronreconstruction-content_url" class="field-detail">
<h5><code>content_url</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
<li><strong>Aliases:</strong> AIBS:bil_url_swc</li>
<li><strong>Example:</strong> <code>https://download.brainimagelibrary.org/08/14/08144a6de83c1d31/1258207116</code></li>
</ul>
<p>Link to the SWC file on BIL.</p>
</div>

#### StimulusSet

<div id="stimulusset-name" class="field-detail">
<h5><code>name</code> <em>(required)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
</ul>
<p>Name of the stimulus set, e.g. Long Square, Short Square, Ramp, Chirp.</p>
</div>

<div id="stimulusset-description" class="field-detail">
<h5><code>description</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
</ul>
<p>What the stimulus is and what it is used for.</p>
</div>

<div id="stimulus_type" class="field-detail">
<h5><code>stimulus_type</code> <em>(required)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>StimulusType</code></li>
</ul>
<p>The kind of stimulus.</p>
<p><strong>Permissible values:</strong> <code>long_square</code>, <code>short_square</code>, <code>ramp</code>, <code>chirp</code></p>
</div>

<div id="pulse_duration" class="field-detail">
<h5><code>pulse_duration</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Unit:</strong> s</li>
</ul>
<p>Duration of one current injection (e.g. 1 s for long square, 3 ms for short square, 20 s for chirp).</p>
</div>

<div id="amplitude_description" class="field-detail">
<h5><code>amplitude_description</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
</ul>
<p>The current amplitudes used, e.g. for long square (macaque, paper) &#x27;-30 to -110 pA in 20 pA steps; rheobase within 10 pA; 30-130 pA above rheobase in 20 pA steps&#x27;.</p>
</div>

<div id="ramp_rate" class="field-detail">
<h5><code>ramp_rate</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Unit:</strong> pA/s</li>
</ul>
<p>How fast the current increases. Ramp only.</p>
</div>

<div id="start_frequency" class="field-detail">
<h5><code>start_frequency</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Unit:</strong> Hz</li>
</ul>
<p>The frequency at the start of the stimulus. Chirp only.</p>
</div>

<div id="end_frequency" class="field-detail">
<h5><code>end_frequency</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Unit:</strong> Hz</li>
</ul>
<p>The frequency at the end of the stimulus. Chirp only.</p>
</div>

<div id="stimulus_protocols" class="field-detail">
<h5><code>stimulus_protocols</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>StimulusProtocol</code> (multivalued)</li>
</ul>
<p>The MIES protocols that apply this stimulus set.</p>
</div>

#### StimulusProtocol

<div id="stimulusprotocol-name" class="field-detail">
<h5><code>name</code> <em>(required)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
</ul>
<p>The MIES stimulus code, e.g. X3LP_Rheo, X6SP_Rheo, C2CHIRPA180503.</p>
</div>

<div id="stimulusprotocol-description" class="field-detail">
<h5><code>description</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
</ul>
<p>What the protocol does, e.g. &#x27;1 s steps, 10 pA apart, to find the rheobase&#x27;.</p>
</div>

<div id="analysis_function" class="field-detail">
<h5><code>analysis_function</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
</ul>
<p>The MIES analysis function that runs the protocol and decides the amplitudes, e.g. PSQ_Rheobase, PSQ_DAScale, PSQ_Chirp.</p>
</div>

#### FeatureSet

<div id="software" class="field-detail">
<h5><code>software</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
</ul>
<p>The software used to compute the features (e.g. IPFX for electrophysiology).</p>
</div>

<div id="software_version" class="field-detail">
<h5><code>software_version</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
</ul>
<p>The version of the software.</p>
</div>

#### EphysFeatureSet

<div id="stimulus_set" class="field-detail">
<h5><code>stimulus_set</code> <em>(required)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>StimulusSet</code></li>
</ul>
<p>The stimulus set whose sweeps the features were computed from. It must match the feature set class: a LongSquareFeatureSet points to the long square StimulusSet, a ShortSquareFeatureSet to short square, a RampFeatureSet to ramp and a ChirpFeatureSet to chirp. Not enforced by the schema yet.</p>
</div>

#### LongSquareFeatureSet

<div id="adp_v_last_rheo" class="field-detail">
<h5><code>adp_v_last_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:adp_v_last_rheo</li>
<li><strong>Example:</strong> <code>-55.00000381</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Spike Selection:</strong> last</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>ADP voltage (only if true ADP exists (dV/dt &gt; 0.5 within 5 ms after spike, followed by further dip)). Sweeps: rheobase. Spike: Value for last spike in sweep.</p>
</div>

<div id="ahp_delay_5spike" class="field-detail">
<h5><code>ahp_delay_5spike</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:ahp_delay_5spike</li>
<li><strong>Example:</strong> <code>0.02187</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> 5spike</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP trough time (time to AHP relative to start of spike). Sweeps: smallest input producing &gt;=5 spikes. Spike: first spike in the sweep.</p>
</div>

<div id="ahp_delay_hero" class="field-detail">
<h5><code>ahp_delay_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:ahp_delay_hero</li>
<li><strong>Example:</strong> <code>0.00098</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP trough time (time to AHP relative to start of spike). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="ahp_delay_ratio_5spike" class="field-detail">
<h5><code>ahp_delay_ratio_5spike</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:ahp_delay_ratio_5spike</li>
<li><strong>Example:</strong> <code>0.191146266</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> 5spike</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AHP delay ratio (time to AHP/trough (as ratio of ISI, on last ISI)). Sweeps: smallest input producing &gt;=5 spikes. Spike: first spike in the sweep.</p>
</div>

<div id="ahp_delay_ratio_hero" class="field-detail">
<h5><code>ahp_delay_ratio_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:ahp_delay_ratio_hero</li>
<li><strong>Example:</strong> <code>0.034788782</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AHP delay ratio (time to AHP/trough (as ratio of ISI, on last ISI)). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="downstroke_adapt_ratio" class="field-detail">
<h5><code>downstroke_adapt_ratio</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:downstroke_adapt_ratio</li>
<li><strong>Example:</strong> <code>0.879895508</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Spike Selection:</strong> adapt_ratio</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP downstroke rate (min dV/dt). Spike: Feature value for 4th spike relative to 1st spike.</p>
</div>

<div id="downstroke_hero" class="field-detail">
<h5><code>downstroke_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:downstroke_hero</li>
<li><strong>Example:</strong> <code>-267.8100156</code></li>
<li><strong>Unit:</strong> mV/ms</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP downstroke rate (min dV/dt). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="downstroke_rheo" class="field-detail">
<h5><code>downstroke_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:downstroke_rheo</li>
<li><strong>Example:</strong> <code>-84.02582299</code></li>
<li><strong>Unit:</strong> mV/ms</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP downstroke rate (min dV/dt). Sweeps: rheobase. Spike: first spike in the sweep.</p>
</div>

<div id="fast_trough_v_hero" class="field-detail">
<h5><code>fast_trough_v_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:fast_trough_v_hero</li>
<li><strong>Example:</strong> <code>-58.87500381</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP fast AHP (spike offset, end of fast downstroke). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="fast_trough_v_last_rheo" class="field-detail">
<h5><code>fast_trough_v_last_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:fast_trough_v_last_rheo</li>
<li><strong>Example:</strong> <code>-57.46875381</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Spike Selection:</strong> last</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP fast AHP (spike offset, end of fast downstroke). Sweeps: rheobase. Spike: Value for last spike in sweep.</p>
</div>

<div id="fast_trough_v_rheo" class="field-detail">
<h5><code>fast_trough_v_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:fast_trough_v_rheo</li>
<li><strong>Example:</strong> <code>-58.5</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP fast AHP (spike offset, end of fast downstroke). Sweeps: rheobase. Spike: first spike in the sweep.</p>
</div>

<div id="peak_deltav_5th_adapt_ratio" class="field-detail">
<h5><code>peak_deltav_5th_adapt_ratio</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:peak_deltav_5th_adapt_ratio</li>
<li><strong>Example:</strong> <code>0.955298055</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Spike Selection:</strong> 5th_adapt_ratio</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP height. Spike: Feature value for 5th spike relative to 1st spike.</p>
</div>

<div id="peak_deltav_adapt_ratio" class="field-detail">
<h5><code>peak_deltav_adapt_ratio</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:peak_deltav_adapt_ratio</li>
<li><strong>Example:</strong> <code>0.94701989</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Spike Selection:</strong> adapt_ratio</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP height. Spike: Feature value for 4th spike relative to 1st spike.</p>
</div>

<div id="peak_deltav_hero" class="field-detail">
<h5><code>peak_deltav_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:peak_deltav_hero</li>
<li><strong>Example:</strong> <code>85.59375</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP height. Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="peak_deltav_rheo" class="field-detail">
<h5><code>peak_deltav_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:peak_deltav_rheo</li>
<li><strong>Example:</strong> <code>96.56874847</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP height. Sweeps: rheobase. Spike: first spike in the sweep.</p>
</div>

<div id="peak_v_adapt_ratio" class="field-detail">
<h5><code>peak_v_adapt_ratio</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:peak_v_adapt_ratio</li>
<li><strong>Example:</strong> <code>0.898936224</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Spike Selection:</strong> adapt_ratio</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Peak of AP. Spike: Feature value for 4th spike relative to 1st spike.</p>
</div>

<div id="peak_v_hero" class="field-detail">
<h5><code>peak_v_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:peak_v_hero</li>
<li><strong>Example:</strong> <code>38.28125</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Peak of AP. Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="peak_v_rheo" class="field-detail">
<h5><code>peak_v_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:peak_v_rheo</li>
<li><strong>Example:</strong> <code>49.53749847</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Peak of AP. Sweeps: rheobase. Spike: first spike in the sweep.</p>
</div>

<div id="postap_slope_hero" class="field-detail">
<h5><code>postap_slope_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:postap_slope_hero</li>
<li><strong>Example:</strong> <code>3.007518213</code></li>
<li><strong>Unit:</strong> mV/ms</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>ADP rate (dV/dt 0.5 ms after spike offset). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="postap_slope_rheo" class="field-detail">
<h5><code>postap_slope_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:postap_slope_rheo</li>
<li><strong>Example:</strong> <code>2.416143269</code></li>
<li><strong>Unit:</strong> mV/ms</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>ADP rate (dV/dt 0.5 ms after spike offset). Sweeps: rheobase. Spike: first spike in the sweep.</p>
</div>

<div id="threshold_v_adapt_ratio" class="field-detail">
<h5><code>threshold_v_adapt_ratio</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:threshold_v_adapt_ratio</li>
<li><strong>Example:</strong> <code>0.957621684</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Spike Selection:</strong> adapt_ratio</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP threshold. Spike: Feature value for 4th spike relative to 1st spike.</p>
</div>

<div id="threshold_v_hero" class="field-detail">
<h5><code>threshold_v_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:threshold_v_hero</li>
<li><strong>Example:</strong> <code>-47.3125</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP threshold. Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="threshold_v_rheo" class="field-detail">
<h5><code>threshold_v_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:threshold_v_rheo</li>
<li><strong>Example:</strong> <code>-47.03125</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP threshold. Sweeps: rheobase. Spike: first spike in the sweep.</p>
</div>

<div id="trough_t_hero" class="field-detail">
<h5><code>trough_t_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:trough_t_hero</li>
<li><strong>Example:</strong> <code>0.13695</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP trough absolute time. Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="trough_t_rheo" class="field-detail">
<h5><code>trough_t_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:trough_t_rheo</li>
<li><strong>Example:</strong> <code>0.00266</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP trough absolute time. Sweeps: rheobase. Spike: first spike in the sweep.</p>
</div>

<div id="trough_v_hero" class="field-detail">
<h5><code>trough_v_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:trough_v_hero</li>
<li><strong>Example:</strong> <code>-59.00000381</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP trough (minimum voltage during ISI). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="trough_v_rheo" class="field-detail">
<h5><code>trough_v_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:trough_v_rheo</li>
<li><strong>Example:</strong> <code>-58.59375</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP trough (minimum voltage during ISI). Sweeps: rheobase. Spike: first spike in the sweep.</p>
</div>

<div id="upstroke_adapt_ratio" class="field-detail">
<h5><code>upstroke_adapt_ratio</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:upstroke_adapt_ratio</li>
<li><strong>Example:</strong> <code>0.84158807</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Spike Selection:</strong> adapt_ratio</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP upstroke rate (max dV/dt). Spike: Feature value for 4th spike relative to 1st spike.</p>
</div>

<div id="upstroke_downstroke_ratio_hero" class="field-detail">
<h5><code>upstroke_downstroke_ratio_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:upstroke_downstroke_ratio_hero</li>
<li><strong>Example:</strong> <code>1.758736315</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP upstroke/downstroke ratio (If not specified, spike features are for first spike in sweep). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="upstroke_downstroke_ratio_rheo" class="field-detail">
<h5><code>upstroke_downstroke_ratio_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:upstroke_downstroke_ratio_rheo</li>
<li><strong>Example:</strong> <code>4.979018565</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP upstroke/downstroke ratio (If not specified, spike features are for first spike in sweep). Sweeps: rheobase. Spike: first spike in the sweep.</p>
</div>

<div id="upstroke_hero" class="field-detail">
<h5><code>upstroke_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:upstroke_hero</li>
<li><strong>Example:</strong> <code>471.0071999</code></li>
<li><strong>Unit:</strong> mV/ms</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP upstroke rate (max dV/dt). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="upstroke_rheo" class="field-detail">
<h5><code>upstroke_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:upstroke_rheo</li>
<li><strong>Example:</strong> <code>418.3661326</code></li>
<li><strong>Unit:</strong> mV/ms</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP upstroke rate (max dV/dt). Sweeps: rheobase. Spike: first spike in the sweep.</p>
</div>

<div id="width_adapt_ratio" class="field-detail">
<h5><code>width_adapt_ratio</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:width_adapt_ratio</li>
<li><strong>Example:</strong> <code>1.090909091</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Spike Selection:</strong> adapt_ratio</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP width (FWHM, half-height measured from trough). Spike: Feature value for 4th spike relative to 1st spike.</p>
</div>

<div id="width_hero" class="field-detail">
<h5><code>width_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:width_hero</li>
<li><strong>Example:</strong> <code>0.000375</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP width (FWHM, half-height measured from trough). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="width_rheo" class="field-detail">
<h5><code>width_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:width_rheo</li>
<li><strong>Example:</strong> <code>0.00114</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP width (FWHM, half-height measured from trough). Sweeps: rheobase. Spike: first spike in the sweep.</p>
</div>

<div id="width_rheo_ms" class="field-detail">
<h5><code>width_rheo_ms</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:width_rheo_ms</li>
<li><strong>Example:</strong> <code>1.14</code></li>
<li><strong>Unit:</strong> ms</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP width (FWHM, half-height measured from trough). Sweeps: rheobase. Spike: first spike in the sweep. In ms.</p>
</div>

<div id="width_suprathresh_hero" class="field-detail">
<h5><code>width_suprathresh_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:width_suprathresh_hero</li>
<li><strong>Example:</strong> <code>0.000345</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP width (at half-height measured from threshold). Sweeps: rheobase +40pA or closest. Spike: first spike in the sweep.</p>
</div>

<div id="width_suprathresh_rheo" class="field-detail">
<h5><code>width_suprathresh_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:width_suprathresh_rheo</li>
<li><strong>Example:</strong> <code>0.000355</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>AP width (at half-height measured from threshold). Sweeps: rheobase. Spike: first spike in the sweep.</p>
</div>

<div id="adapt_hero" class="field-detail">
<h5><code>adapt_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:adapt_hero</li>
<li><strong>Example:</strong> <code>0.007471957</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Adaptation index (mean relative change in consecutive ISIs (ordered)). Sweeps: rheobase +40pA or closest.</p>
</div>

<div id="adapt_mean" class="field-detail">
<h5><code>adapt_mean</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:adapt_mean</li>
<li><strong>Example:</strong> <code>0.128136494</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> mean</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>Adaptation index (mean relative change in consecutive ISIs (ordered)). Sweeps: mean (probably across sweeps; the lookup lists _mean without a description).</p>
</div>

<div id="avg_rate_hero" class="field-detail">
<h5><code>avg_rate_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:avg_rate_hero</li>
<li><strong>Example:</strong> <code>41</code></li>
<li><strong>Unit:</strong> Hz</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Mean firing rate. Sweeps: rheobase +40pA or closest.</p>
</div>

<div id="avg_rate_max" class="field-detail">
<h5><code>avg_rate_max</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:avg_rate_max</li>
<li><strong>Example:</strong> <code>53</code></li>
<li><strong>Unit:</strong> Hz</li>
<li><strong>Sweep Selection:</strong> max</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>Mean firing rate. Sweeps: maximum (probably across sweeps; the lookup lists _max without a description).</p>
</div>

<div id="avg_rate_rheo" class="field-detail">
<h5><code>avg_rate_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:avg_rate_rheo</li>
<li><strong>Example:</strong> <code>8</code></li>
<li><strong>Unit:</strong> Hz</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Mean firing rate. Sweeps: rheobase.</p>
</div>

<div id="first_isi_inv_hero" class="field-detail">
<h5><code>first_isi_inv_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:first_isi_inv_hero</li>
<li><strong>Example:</strong> <code>63.59300477</code></li>
<li><strong>Unit:</strong> Hz</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Initial firing rate (inverse of first ISI). Sweeps: rheobase +40pA or closest.</p>
</div>

<div id="first_isi_inv_rheo" class="field-detail">
<h5><code>first_isi_inv_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:first_isi_inv_rheo</li>
<li><strong>Example:</strong> <code>56.6893424</code></li>
<li><strong>Unit:</strong> Hz</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Initial firing rate (inverse of first ISI). Sweeps: rheobase.</p>
</div>

<div id="first_isi_rheo" class="field-detail">
<h5><code>first_isi_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:first_isi_rheo</li>
<li><strong>Example:</strong> <code>0.24486</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>First interspike interval. Sweeps: rheobase.</p>
</div>

<div id="ir_late_hero" class="field-detail">
<h5><code>ir_late_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:ir_late_hero</li>
<li><strong>Example:</strong> <code>0.122406995</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Irregularity ratio (largest relative change in consecutive ISIs (unordered, last 500 ms only)). Sweeps: rheobase +40pA or closest.</p>
</div>

<div id="ir_late_mean" class="field-detail">
<h5><code>ir_late_mean</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:ir_late_mean</li>
<li><strong>Example:</strong> <code>0.125672196</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> mean</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>Irregularity ratio (largest relative change in consecutive ISIs (unordered, last 500 ms only)). Sweeps: mean (probably across sweeps; the lookup lists _mean without a description).</p>
</div>

<div id="isi_cv_hero" class="field-detail">
<h5><code>isi_cv_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:isi_cv_hero</li>
<li><strong>Example:</strong> <code>0.157875488</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>ISI coefficient of variation. Sweeps: rheobase +40pA or closest.</p>
</div>

<div id="isi_cv_mean" class="field-detail">
<h5><code>isi_cv_mean</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:isi_cv_mean</li>
<li><strong>Example:</strong> <code>0.337538337</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> mean</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>ISI coefficient of variation. Sweeps: mean (probably across sweeps; the lookup lists _mean without a description).</p>
</div>

<div id="last_spike_t_hero" class="field-detail">
<h5><code>last_spike_t_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:last_spike_t_hero</li>
<li><strong>Example:</strong> <code>0.984975</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Time of last spike in 1s step. Sweeps: rheobase +40pA or closest.</p>
</div>

<div id="latency_hero" class="field-detail">
<h5><code>latency_hero</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:latency_hero</li>
<li><strong>Example:</strong> <code>0.02564</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> hero</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Latency (stimulus onset to first spike threshold). Sweeps: rheobase +40pA or closest.</p>
</div>

<div id="latency_rheo" class="field-detail">
<h5><code>latency_rheo</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:latency_rheo</li>
<li><strong>Example:</strong> <code>0.138355</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> rheo</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Latency (stimulus onset to first spike threshold). Sweeps: rheobase.</p>
</div>

<div id="fi_fit_slope" class="field-detail">
<h5><code>fi_fit_slope</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:fi_fit_slope</li>
<li><strong>Example:</strong> <code>0.761085943</code></li>
<li><strong>Unit:</strong> Hz/pA</li>
<li><strong>Aggregation:</strong> fit across sweeps</li>
</ul>
<p>F-I slope.</p>
</div>

<div id="input_resistance" class="field-detail">
<h5><code>input_resistance</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:input_resistance</li>
<li><strong>Example:</strong> <code>71.74078508</code></li>
<li><strong>Unit:</strong> MΩ</li>
<li><strong>Aggregation:</strong> fit across sweeps</li>
</ul>
<p>Input resistance (calculated from peak hyperpolarization).</p>
</div>

<div id="input_resistance_mohm_qc" class="field-detail">
<h5><code>input_resistance_mohm_qc</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:input_resistance_mohm_qc</li>
<li><strong>Example:</strong> <code>150.095664</code></li>
<li><strong>Unit:</strong> MΩ</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>Input resistance from QC. Not in the lookup.</p>
</div>

<div id="input_resistance_ss" class="field-detail">
<h5><code>input_resistance_ss</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:input_resistance_ss</li>
<li><strong>Example:</strong> <code>63.64516172</code></li>
<li><strong>Unit:</strong> MΩ</li>
<li><strong>Aggregation:</strong> fit across sweeps</li>
</ul>
<p>Input resistance (calculated from steady-state hyperpolarization).</p>
</div>

<div id="rheobase_i" class="field-detail">
<h5><code>rheobase_i</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:rheobase_i</li>
<li><strong>Example:</strong> <code>200</code></li>
<li><strong>Unit:</strong> pA</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Rheobase.</p>
</div>

<div id="sag" class="field-detail">
<h5><code>sag</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:sag</li>
<li><strong>Example:</strong> <code>0.024653289</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>Sag fraction.</p>
</div>

<div id="sag_area" class="field-detail">
<h5><code>sag_area</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:sag_area</li>
<li><strong>Example:</strong> <code>0</code></li>
<li><strong>Unit:</strong> mV·s</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>Sag integral (integrated area of sag peak (below steady-state)).</p>
</div>

<div id="sag_area_depol" class="field-detail">
<h5><code>sag_area_depol</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:sag_area_depol</li>
<li><strong>Example:</strong> <code>1.050004453</code></li>
<li><strong>Unit:</strong> mV·s</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>Sag integral for a depolarizing step (probably). Not in the lookup.</p>
</div>

<div id="sag_depol" class="field-detail">
<h5><code>sag_depol</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:sag_depol</li>
<li><strong>Example:</strong> <code>0.152784348</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>Sag fraction for a depolarizing step (probably). Not in the lookup.</p>
</div>

<div id="sag_ratio" class="field-detail">
<h5><code>sag_ratio</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:sag_ratio</li>
<li><strong>Example:</strong> <code>1.127199353</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>Sag ratio. Not in the lookup.</p>
</div>

<div id="sag_tau" class="field-detail">
<h5><code>sag_tau</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:sag_tau</li>
<li><strong>Example:</strong> <code>-0.230524343</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>Sag time constant (exponential fit of relaxation to steady-state after sag peak).</p>
</div>

<div id="sag_tau_depol" class="field-detail">
<h5><code>sag_tau_depol</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:sag_tau_depol</li>
<li><strong>Example:</strong> <code>0.152991611</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>Sag time constant for a depolarizing step (probably). Not in the lookup.</p>
</div>

<div id="tau" class="field-detail">
<h5><code>tau</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:tau</li>
<li><strong>Example:</strong> <code>0.036669593</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>Membrane time constant.</p>
</div>

<div id="v_baseline" class="field-detail">
<h5><code>v_baseline</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:v_baseline</li>
<li><strong>Example:</strong> <code>-78.5439682</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>Resting membrane potential.</p>
</div>

<div id="v_baseline_fi" class="field-detail">
<h5><code>v_baseline_fi</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:v_baseline_FI</li>
<li><strong>Example:</strong> <code>-75.74804688</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>Baseline membrane potential of the f-I (long square) sweeps (probably). Not in the lookup.</p>
</div>

<div id="vm_for_sag" class="field-detail">
<h5><code>vm_for_sag</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:vm_for_sag</li>
<li><strong>Example:</strong> <code>-85.93750763</code></li>
<li><strong>Aggregation:</strong> single sweep</li>
</ul>
<p>N/A (not really a cell feature) (peak response of sweep chosen for sag analysis (closest to -100 mV)).</p>
</div>

#### ShortSquareFeatureSet

<div id="downstroke_short_square" class="field-detail">
<h5><code>downstroke_short_square</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:downstroke_short_square</li>
<li><strong>Example:</strong> <code>-277.2953189</code></li>
<li><strong>Unit:</strong> mV/ms</li>
<li><strong>Sweep Selection:</strong> short_square</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP downstroke rate (min dV/dt). Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep.</p>
</div>

<div id="peak_deltav_short_square" class="field-detail">
<h5><code>peak_deltav_short_square</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:peak_deltav_short_square</li>
<li><strong>Example:</strong> <code>87.50000763</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> short_square</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP height. Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep.</p>
</div>

<div id="threshold_v_short_square" class="field-detail">
<h5><code>threshold_v_short_square</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:threshold_v_short_square</li>
<li><strong>Example:</strong> <code>-48.31250381</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> short_square</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP threshold. Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep.</p>
</div>

<div id="upstroke_downstroke_ratio_short_square" class="field-detail">
<h5><code>upstroke_downstroke_ratio_short_square</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:upstroke_downstroke_ratio_short_square</li>
<li><strong>Example:</strong> <code>1.794752297</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> short_square</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP upstroke/downstroke ratio (If not specified, spike features are for first spike in sweep). Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep.</p>
</div>

<div id="upstroke_short_square" class="field-detail">
<h5><code>upstroke_short_square</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:upstroke_short_square</li>
<li><strong>Example:</strong> <code>497.6764107</code></li>
<li><strong>Unit:</strong> mV/ms</li>
<li><strong>Sweep Selection:</strong> short_square</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP upstroke rate (max dV/dt). Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep.</p>
</div>

<div id="width_short_square" class="field-detail">
<h5><code>width_short_square</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:width_short_square</li>
<li><strong>Example:</strong> <code>0.00037</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> short_square</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP width (FWHM, half-height measured from trough). Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep.</p>
</div>

<div id="width_suprathresh_short_square" class="field-detail">
<h5><code>width_suprathresh_short_square</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:width_suprathresh_short_square</li>
<li><strong>Example:</strong> <code>0.000335</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> short_square</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP width (at half-height measured from threshold). Sweeps: mean across short square sweeps at minimum spiking current. Spike: first spike in the sweep.</p>
</div>

#### RampFeatureSet

<div id="downstroke_ramp" class="field-detail">
<h5><code>downstroke_ramp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:downstroke_ramp</li>
<li><strong>Example:</strong> <code>-96.35969886</code></li>
<li><strong>Unit:</strong> mV/ms</li>
<li><strong>Sweep Selection:</strong> ramp</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP downstroke rate (min dV/dt). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep.</p>
</div>

<div id="peak_deltav_ramp" class="field-detail">
<h5><code>peak_deltav_ramp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:peak_deltav_ramp</li>
<li><strong>Example:</strong> <code>84.92500432</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> ramp</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP height. Sweeps: mean across ramp sweeps. Spike: first spike in the sweep.</p>
</div>

<div id="postap_slope_ramp" class="field-detail">
<h5><code>postap_slope_ramp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:postap_slope_ramp</li>
<li><strong>Example:</strong> <code>1.004320316</code></li>
<li><strong>Unit:</strong> mV/ms</li>
<li><strong>Sweep Selection:</strong> ramp</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>ADP rate (dV/dt 0.5 ms after spike offset). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep.</p>
</div>

<div id="threshold_v_ramp" class="field-detail">
<h5><code>threshold_v_ramp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:threshold_v_ramp</li>
<li><strong>Example:</strong> <code>-42.91875076</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> ramp</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP threshold. Sweeps: mean across ramp sweeps. Spike: first spike in the sweep.</p>
</div>

<div id="trough_v_ramp" class="field-detail">
<h5><code>trough_v_ramp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:trough_v_ramp</li>
<li><strong>Example:</strong> <code>-62.18124898</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Sweep Selection:</strong> ramp</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP trough (minimum voltage during ISI). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep.</p>
</div>

<div id="upstroke_downstroke_ratio_ramp" class="field-detail">
<h5><code>upstroke_downstroke_ratio_ramp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:upstroke_downstroke_ratio_ramp</li>
<li><strong>Example:</strong> <code>3.405431057</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> ramp</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP upstroke/downstroke ratio (If not specified, spike features are for first spike in sweep). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep.</p>
</div>

<div id="upstroke_ramp" class="field-detail">
<h5><code>upstroke_ramp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:upstroke_ramp</li>
<li><strong>Example:</strong> <code>327.895001</code></li>
<li><strong>Unit:</strong> mV/ms</li>
<li><strong>Sweep Selection:</strong> ramp</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP upstroke rate (max dV/dt). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep.</p>
</div>

<div id="width_ramp" class="field-detail">
<h5><code>width_ramp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:width_ramp</li>
<li><strong>Example:</strong> <code>0.000951667</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> ramp</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP width (FWHM, half-height measured from trough). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep.</p>
</div>

<div id="width_suprathresh_ramp" class="field-detail">
<h5><code>width_suprathresh_ramp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:width_suprathresh_ramp</li>
<li><strong>Example:</strong> <code>0.000886667</code></li>
<li><strong>Unit:</strong> s</li>
<li><strong>Sweep Selection:</strong> ramp</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>AP width (at half-height measured from threshold). Sweeps: mean across ramp sweeps. Spike: first spike in the sweep.</p>
</div>

<div id="threshold_i_ramp" class="field-detail">
<h5><code>threshold_i_ramp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:threshold_i_ramp</li>
<li><strong>Example:</strong> <code>348.2916667</code></li>
<li><strong>Unit:</strong> pA</li>
<li><strong>Sweep Selection:</strong> ramp</li>
<li><strong>Aggregation:</strong> mean over sweeps</li>
</ul>
<p>Slow ramp rheobase (current at spike onset (only for ramp sweeps)). Sweeps: mean across ramp sweeps.</p>
</div>

#### ChirpFeatureSet

<div id="v_baseline_chirp" class="field-detail">
<h5><code>v_baseline_chirp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:v_baseline_chirp</li>
<li><strong>Example:</strong> <code>-66.10440456</code></li>
<li><strong>Unit:</strong> mV</li>
<li><strong>Aggregation:</strong> unknown</li>
</ul>
<p>Baseline membrane potential of the chirp sweeps (probably). Not in the lookup.</p>
</div>

<div id="freq_3db_chirp" class="field-detail">
<h5><code>freq_3db_chirp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:3db_freq_chirp</li>
<li><strong>Example:</strong> <code>8.452518851</code></li>
<li><strong>Unit:</strong> Hz</li>
<li><strong>Sweep Selection:</strong> chirp</li>
<li><strong>Aggregation:</strong> average of the signal</li>
</ul>
<p>Frequency where Z is 3dB less than at 0 freq. Sweeps: mean across chirp sweeps.</p>
</div>

<div id="low_freq_impedance_chirp" class="field-detail">
<h5><code>low_freq_impedance_chirp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:low_freq_impedance_chirp</li>
<li><strong>Example:</strong> <code>104.7474468</code></li>
<li><strong>Sweep Selection:</strong> chirp</li>
<li><strong>Aggregation:</strong> average of the signal</li>
</ul>
<p>Low freq impedance. Sweeps: mean across chirp sweeps.</p>
</div>

<div id="peak_freq_chirp" class="field-detail">
<h5><code>peak_freq_chirp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:peak_freq_chirp</li>
<li><strong>Example:</strong> <code>0.400119236</code></li>
<li><strong>Unit:</strong> Hz</li>
<li><strong>Sweep Selection:</strong> chirp</li>
<li><strong>Aggregation:</strong> average of the signal</li>
</ul>
<p>Frequency for maximum impedance (Z) response. Sweeps: mean across chirp sweeps.</p>
</div>

<div id="peak_impedance_chirp" class="field-detail">
<h5><code>peak_impedance_chirp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:peak_impedance_chirp</li>
<li><strong>Example:</strong> <code>104.7474468</code></li>
<li><strong>Sweep Selection:</strong> chirp</li>
<li><strong>Aggregation:</strong> average of the signal</li>
</ul>
<p>Peak impedance. Sweeps: mean across chirp sweeps.</p>
</div>

<div id="peak_ratio_chirp" class="field-detail">
<h5><code>peak_ratio_chirp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:peak_ratio_chirp</li>
<li><strong>Example:</strong> <code>1</code></li>
<li><strong>Unit:</strong> 1</li>
<li><strong>Sweep Selection:</strong> chirp</li>
<li><strong>Aggregation:</strong> average of the signal</li>
</ul>
<p>Max Z relative to 0-frequency Z. Sweeps: mean across chirp sweeps.</p>
</div>

<div id="phase_low_chirp" class="field-detail">
<h5><code>phase_low_chirp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:phase_low_chirp</li>
<li><strong>Example:</strong> <code>-0.032009781</code></li>
<li><strong>Sweep Selection:</strong> chirp</li>
<li><strong>Aggregation:</strong> average of the signal</li>
</ul>
<p>Phase response at 0 freq. Sweeps: mean across chirp sweeps.</p>
</div>

<div id="phase_peak_chirp" class="field-detail">
<h5><code>phase_peak_chirp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:phase_peak_chirp</li>
<li><strong>Example:</strong> <code>-0.032009781</code></li>
<li><strong>Sweep Selection:</strong> chirp</li>
<li><strong>Aggregation:</strong> average of the signal</li>
</ul>
<p>Phase response at maximum impedance frequency. Sweeps: mean across chirp sweeps.</p>
</div>

<div id="sync_freq_chirp" class="field-detail">
<h5><code>sync_freq_chirp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:sync_freq_chirp</li>
<li><strong>Example:</strong> <code>0.400119236</code></li>
<li><strong>Unit:</strong> Hz</li>
<li><strong>Sweep Selection:</strong> chirp</li>
<li><strong>Aggregation:</strong> average of the signal</li>
</ul>
<p>Frequency where phase response crosses 0. Sweeps: mean across chirp sweeps.</p>
</div>

<div id="total_inductive_phase_chirp" class="field-detail">
<h5><code>total_inductive_phase_chirp</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:total_inductive_phase_chirp</li>
<li><strong>Example:</strong> <code>0</code></li>
<li><strong>Sweep Selection:</strong> chirp</li>
<li><strong>Aggregation:</strong> average of the signal</li>
</ul>
<p>Integrated area of positive phase response region (at low frequencies if it exists). Sweeps: mean across chirp sweeps.</p>
</div>

#### MorphologyFeatureSet

<div id="neurite_sholl_pc0" class="field-detail">
<h5><code>neurite_sholl_pc0</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:23_Sholl_PC0</li>
<li><strong>Example:</strong> <code>-1033.423624</code></li>
</ul>
<p>Neurite Sholl pc 0.</p>
</div>

<div id="neurite_sholl_pc1" class="field-detail">
<h5><code>neurite_sholl_pc1</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:23_Sholl_PC1</li>
<li><strong>Example:</strong> <code>30.2625697</code></li>
</ul>
<p>Neurite Sholl pc 1.</p>
</div>

<div id="axon_sholl_pc0" class="field-detail">
<h5><code>axon_sholl_pc0</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:2_Sholl_PC0</li>
<li><strong>Example:</strong> <code>-704.5111597</code></li>
</ul>
<p>Axon Sholl pc 0.</p>
</div>

<div id="axon_sholl_pc1" class="field-detail">
<h5><code>axon_sholl_pc1</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:2_Sholl_PC1</li>
<li><strong>Example:</strong> <code>77.48328372</code></li>
</ul>
<p>Axon Sholl pc 1.</p>
</div>

<div id="dendrite_sholl_pc0" class="field-detail">
<h5><code>dendrite_sholl_pc0</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:3_Sholl_PC0</li>
<li><strong>Example:</strong> <code>137.0229967</code></li>
</ul>
<p>Dendrite Sholl pc 0.</p>
</div>

<div id="dendrite_sholl_pc1" class="field-detail">
<h5><code>dendrite_sholl_pc1</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:3_Sholl_PC1</li>
<li><strong>Example:</strong> <code>77.58262821</code></li>
</ul>
<p>Dendrite Sholl pc 1.</p>
</div>

<div id="axon_bias_dorsal" class="field-detail">
<h5><code>axon_bias_dorsal</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:axon_bias_dorsal</li>
<li><strong>Example:</strong> <code>20.13057822</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Vertical axon bias.</p>
</div>

<div id="axon_bias_medial" class="field-detail">
<h5><code>axon_bias_medial</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:axon_bias_medial</li>
<li><strong>Example:</strong> <code>113.3714562</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Horizontal axon bias.</p>
</div>

<div id="axon_exit_distance" class="field-detail">
<h5><code>axon_exit_distance</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:axon_exit_distance</li>
<li><strong>Example:</strong> <code>0</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Axon exit distance.</p>
</div>

<div id="axon_exit_theta_coronal" class="field-detail">
<h5><code>axon_exit_theta_coronal</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:axon_exit_theta_coronal</li>
<li><strong>Example:</strong> <code>0.648689492</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Axon exit theta.</p>
</div>

<div id="axon_extent_dorsal" class="field-detail">
<h5><code>axon_extent_dorsal</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:axon_extent_dorsal</li>
<li><strong>Example:</strong> <code>457.7830089</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Vertical axon extent.</p>
</div>

<div id="axon_extent_medial" class="field-detail">
<h5><code>axon_extent_medial</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:axon_extent_medial</li>
<li><strong>Example:</strong> <code>451.1430314</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Horizontal axon extent.</p>
</div>

<div id="axon_max_branch_order" class="field-detail">
<h5><code>axon_max_branch_order</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>integer</code></li>
<li><strong>Aliases:</strong> AIBS:axon_max_branch_order</li>
<li><strong>Example:</strong> <code>19</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Max axon branch order.</p>
</div>

<div id="axon_max_euclidean_distance" class="field-detail">
<h5><code>axon_max_euclidean_distance</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:axon_max_euclidean_distance</li>
<li><strong>Example:</strong> <code>342.0546446</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Max axon euclidean distance.</p>
</div>

<div id="axon_max_path_distance" class="field-detail">
<h5><code>axon_max_path_distance</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:axon_max_path_distance</li>
<li><strong>Example:</strong> <code>742.8441283</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Max axon path distance.</p>
</div>

<div id="axon_mean_contraction" class="field-detail">
<h5><code>axon_mean_contraction</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:axon_mean_contraction</li>
<li><strong>Example:</strong> <code>0.758238665</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Mean axon contraction.</p>
</div>

<div id="axon_num_branches" class="field-detail">
<h5><code>axon_num_branches</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>integer</code></li>
<li><strong>Aliases:</strong> AIBS:axon_num_branches</li>
<li><strong>Example:</strong> <code>229</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Number of axon branches.</p>
</div>

<div id="axon_soma_percentile_dorsal" class="field-detail">
<h5><code>axon_soma_percentile_dorsal</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:axon_soma_percentile_dorsal</li>
<li><strong>Example:</strong> <code>0.494701987</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Vertical axon soma percentile.</p>
</div>

<div id="axon_soma_percentile_medial" class="field-detail">
<h5><code>axon_soma_percentile_medial</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:axon_soma_percentile_medial</li>
<li><strong>Example:</strong> <code>0.377105014</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Horizontal axon soma percentile.</p>
</div>

<div id="axon_total_length" class="field-detail">
<h5><code>axon_total_length</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:axon_total_length</li>
<li><strong>Example:</strong> <code>18862.32489</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Axon total length.</p>
</div>

<div id="basal_dendrite_bias_dorsal" class="field-detail">
<h5><code>basal_dendrite_bias_dorsal</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_bias_dorsal</li>
<li><strong>Example:</strong> <code>1.6405</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Vertical basal bias.</p>
</div>

<div id="basal_dendrite_bias_medial" class="field-detail">
<h5><code>basal_dendrite_bias_medial</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_bias_medial</li>
<li><strong>Example:</strong> <code>99.8324</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Horizontal basal bias.</p>
</div>

<div id="basal_dendrite_calculate_number_of_stems" class="field-detail">
<h5><code>basal_dendrite_calculate_number_of_stems</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>integer</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_calculate_number_of_stems</li>
<li><strong>Example:</strong> <code>8</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Number basal stems exiting soma.</p>
</div>

<div id="basal_dendrite_extent_dorsal" class="field-detail">
<h5><code>basal_dendrite_extent_dorsal</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_extent_dorsal</li>
<li><strong>Example:</strong> <code>439.2045</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Vertical basal extent.</p>
</div>

<div id="basal_dendrite_extent_medial" class="field-detail">
<h5><code>basal_dendrite_extent_medial</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_extent_medial</li>
<li><strong>Example:</strong> <code>367.4872</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Horizontal basal extent.</p>
</div>

<div id="basal_dendrite_max_branch_order" class="field-detail">
<h5><code>basal_dendrite_max_branch_order</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>integer</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_max_branch_order</li>
<li><strong>Example:</strong> <code>5</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Max basal branch order.</p>
</div>

<div id="basal_dendrite_max_euclidean_distance" class="field-detail">
<h5><code>basal_dendrite_max_euclidean_distance</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_max_euclidean_distance</li>
<li><strong>Example:</strong> <code>275.5878309</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Max basal euclidean distance.</p>
</div>

<div id="basal_dendrite_max_path_distance" class="field-detail">
<h5><code>basal_dendrite_max_path_distance</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_max_path_distance</li>
<li><strong>Example:</strong> <code>316.4428408</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Max basal path distance.</p>
</div>

<div id="basal_dendrite_mean_contraction" class="field-detail">
<h5><code>basal_dendrite_mean_contraction</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_mean_contraction</li>
<li><strong>Example:</strong> <code>0.836143027</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Mean basal contraction.</p>
</div>

<div id="basal_dendrite_mean_diameter" class="field-detail">
<h5><code>basal_dendrite_mean_diameter</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_mean_diameter</li>
<li><strong>Example:</strong> <code>0.716483854</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Mean basal diameter.</p>
</div>

<div id="basal_dendrite_num_branches" class="field-detail">
<h5><code>basal_dendrite_num_branches</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>integer</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_num_branches</li>
<li><strong>Example:</strong> <code>56</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Number of basal branches.</p>
</div>

<div id="basal_dendrite_soma_percentile_dorsal" class="field-detail">
<h5><code>basal_dendrite_soma_percentile_dorsal</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_soma_percentile_dorsal</li>
<li><strong>Example:</strong> <code>0.468694494</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Vertical basal soma percentile.</p>
</div>

<div id="basal_dendrite_soma_percentile_medial" class="field-detail">
<h5><code>basal_dendrite_soma_percentile_medial</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_soma_percentile_medial</li>
<li><strong>Example:</strong> <code>0.334369449</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Horizontal basal soma percentile.</p>
</div>

<div id="basal_dendrite_stem_exit_medial_lateral" class="field-detail">
<h5><code>basal_dendrite_stem_exit_medial_lateral</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_stem_exit_MedialLateral</li>
<li><strong>Example:</strong> <code>0.625</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Basal stem exit medial/lateral.</p>
</div>

<div id="basal_dendrite_stem_exit_dorsal" class="field-detail">
<h5><code>basal_dendrite_stem_exit_dorsal</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_stem_exit_dorsal</li>
<li><strong>Example:</strong> <code>0.125</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Basal stem exit dorsal.</p>
</div>

<div id="basal_dendrite_stem_exit_ventral" class="field-detail">
<h5><code>basal_dendrite_stem_exit_ventral</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_stem_exit_ventral</li>
<li><strong>Example:</strong> <code>0.25</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Basal stem exit ventral.</p>
</div>

<div id="basal_dendrite_total_length" class="field-detail">
<h5><code>basal_dendrite_total_length</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_total_length</li>
<li><strong>Example:</strong> <code>5870.50561</code></li>
<li><strong>Unit:</strong> µm</li>
</ul>
<p>Basal total length.</p>
</div>

<div id="basal_dendrite_total_surface_area" class="field-detail">
<h5><code>basal_dendrite_total_surface_area</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:basal_dendrite_total_surface_area</li>
<li><strong>Example:</strong> <code>13216.46641</code></li>
<li><strong>Unit:</strong> µm²</li>
</ul>
<p>Basal total surface area.</p>
</div>

<div id="soma_surface_area" class="field-detail">
<h5><code>soma_surface_area</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:soma_surface_area</li>
<li><strong>Example:</strong> <code>856.909955</code></li>
<li><strong>Unit:</strong> µm²</li>
</ul>
<p>Soma surface area.</p>
</div>

#### CellTypeMapping

<div id="mapping_method" class="field-detail">
<h5><code>mapping_method</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
</ul>
<p>The MapMyCells algorithm used, e.g. hierarchical approximate nearest neighbor (HANN).</p>
</div>

<div id="cluster_accession_id" class="field-detail">
<h5><code>cluster_accession_id</code> <em>(recommended)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>string</code></li>
<li><strong>Aliases:</strong> AIBS:Cluster_label</li>
<li><strong>Example:</strong> <code>CS20250428_CLUST_0982</code></li>
</ul>
<p>The accession id of the cluster as given in the MMC table, e.g. CS20250428_CLUST_0949.</p>
</div>

<div id="bootstrapping_probability" class="field-detail">
<h5><code>bootstrapping_probability</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:Cluster_bootstrapping_probability</li>
<li><strong>Example:</strong> <code>0.68</code></li>
<li><strong>Range:</strong> 0 – 1 1</li>
</ul>
<p>Fraction of the bootstrap iterations that chose this cluster (probably; MapMyCells documentation, to confirm with Scott).</p>
</div>

<div id="aggregate_probability" class="field-detail">
<h5><code>aggregate_probability</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:Cluster_aggregate_probability</li>
<li><strong>Example:</strong> <code>0.6596</code></li>
<li><strong>Range:</strong> 0 – 1 1</li>
</ul>
<p>Product of the bootstrapping probabilities from the top level down to the cluster (probably; to confirm with Scott).</p>
</div>

<div id="correlation_coefficient" class="field-detail">
<h5><code>correlation_coefficient</code> <em>(optional)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>float</code></li>
<li><strong>Aliases:</strong> AIBS:Cluster_correlation_coefficient</li>
<li><strong>Example:</strong> <code>0.4366</code></li>
<li><strong>Unit:</strong> 1</li>
</ul>
<p>Correlation between the cell and the cluster, on the marker genes (probably; to confirm with Scott).</p>
</div>

<div id="mapped_cluster" class="field-detail">
<h5><code>mapped_cluster</code> <em>(required)</em></h5>
<ul>
<li><strong>Data Type:</strong> <code>Cluster</code></li>
</ul>
<p>The taxonomy cluster that the cell was mapped to (cell_taxonomy Cluster).</p>
</div>

<!-- schema-properties-end -->
