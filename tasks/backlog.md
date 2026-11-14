# Backlog

Work that's deferred: waiting on the owner, on access, or on compute. `todo.md` tracks the
active plan.

## Waiting on access

- [ ] **Official Ellis-1 functional annotation (JGI Phytozome).** Needs a free JGI account
  (deferred by the owner on 2026-11-13).
  - Portal: https://data.jgi.doe.gov/refine-download/phytozome → search "Cdentata" →
    *Castanea dentata* v1.1 (genome ID 673). Overview: https://phytozome-next.jgi.doe.gov/info/Cdentata_v1_1
  - Files: `Cdentata_673_v1.1.P14.analysis.tsv.gz` (7.8 MB; or `annotation_info.txt`), optionally
    `Cdentata_673_v1.1.gene.gff3.gz`.
  - Also *C. mollissima* Mahogany hap1 (genome ID 733), to name genes in the Chinese RNA-seq side.
  - Save to `data/raw/phytozome/`. Some files may be on tape ("PURGED") and need a restore request.
  - Skip the Ellis HAP1/HAP2 v3.2 assemblies (restricted release policy).
  - When available: make it the primary annotation, keep the DIAMOND/C. sativa names
    (`analysis/chestnut_analysis/annotate.py`) as the open fallback, and report where the two disagree.

## Needs more compute (AWS, confirm before any AWS operation)

- [ ] Raw-read reanalysis: TACF GBS (PRJNA507748, ~1.6 TB), range-wide wild WGS
  (PRJNA804196, ~1.8 TB), backcross WGS (PRJNA1070245, ~1.1 TB).
- [ ] Re-derive climate SNPs from wild WGS, so the climate analysis isn't limited to
  pre-selected SNPs.

## Analysis ideas

- [ ] Per-tree coordinates and elevation for the wild trees, to test the elevation hypothesis in
  `climate-snps` (not in the public Zenodo file; may need to ask the authors).
- [ ] Map the two species' responsive genes onto each other via orthogroups (Dryad SIData10)
  to find genes induced in Chinese but not American chestnut.
- [ ] Root-rot (Phytophthora) resistance: same trade-off and GBLUP analyses using SIData21/22/28.
- [ ] Darling 54 phenotypes (SIData9, Dryad ht76hdrvt): an independent look at OxO effects.
