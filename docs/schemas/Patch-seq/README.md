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
