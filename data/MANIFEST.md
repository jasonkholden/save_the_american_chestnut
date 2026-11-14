# Chestnut Public Genomic Data Manifest

Compiled 2026-11-13. Every entry marked **VERIFIED** was checked live against a primary source on that date: NCBI Datasets/E-utilities API, JGI Data Portal search API, Dryad API, Zenodo API, Crossref, TreeGenes FTP listing, or the article text. Anything not confirmed is marked **UNVERIFIED**. No data files were downloaded.

Size conventions: "GB (SRA)" is the sum of NCBI SRA `size_MB` (compressed .sra). FASTQ from ENA will be about 1.5-3x larger.

---

## 1. Summary table

| # | Dataset | Accession / ID | Host | Access | License | Approx. size | Status |
|---|---------|----------------|------|--------|---------|--------------|--------|
| A1 | *C. dentata* 'Ellis-1' reference genome (assembly v1.0 / annotation v1.1) | NCBI **GCA_047496805.1** ("Cdentata v1.0"); Phytozome **Cdentata v1.1** (genome id 673) | NCBI, JGI Phytozome | NCBI: open. Phytozome: JGI login | NCBI: no restrictions. Phytozome: "unrestricted" release policy | 703 Mb assembly; ~209 MB fa.gz; gff3 ~5.5 MB | VERIFIED |
| A2 | *C. dentata* 'Ellis' HAP1 / HAP2 v3.2 (phased) | Phytozome genome ids 1062 / 1063 | JGI Phytozome | JGI login | **"restricted"** release policy (pre-publication) | ~212 / 207 MB fa.gz each | VERIFIED (listing only) |
| A3 | *C. mollissima* 'Mahogany' HAP1/HAP2 v1.0 (annot. v1.1) | **GCA_053895485.1** / **GCA_053895495.1**; Phytozome 733 / 729 | NCBI, Phytozome | open / JGI login | unrestricted | 720 / 708 Mb | VERIFIED |
| A4 | *C. mollissima* 'Nanking' HAP1/HAP2 v1.0 (annot. v1.1) | **GCA_053895295.1** / **GCA_053895285.1**; Phytozome 732 / 731 | NCBI, Phytozome | open / JGI login | unrestricted | 718 / 707 Mb | VERIFIED |
| A5 | *C. mollissima* 'Vanuxem' (Staton 2020) | **GCA_000763605.2** (ASM76360v2, scaffold-level) | NCBI | open | NCBI | 725 Mb, scaffold N50 ~102 kb | VERIFIED |
| A6 | *C. mollissima* 'N11-1' (Wang 2020, G3) | **GCA_014183005.1** | NCBI | open | NCBI | 689 Mb | VERIFIED |
| A7 | *C. mollissima* HBY-2 (Xing 2019 GigaScience; v2 2025) | **GCA_048127415.1** (Cmv2); TreeGenes `Camo/v1.1` (785 Mb v1) | NCBI, TreeGenes, figshare | open | NCBI; GigaScience CC-BY | 755 Mb (v2) | VERIFIED |
| A8 | *C. sativa* 'Marrone di Chiusa Pesio' (2 haplotypes) | **GCF_040712315.1** (RefSeq-annotated), GCA_040712295.1 | NCBI | open | paper CC-BY 4.0 | 716 / 713 Mb | VERIFIED |
| A9 | *C. sativa* Darwin Tree of Life dhCasSati1 | **GCA_965637475.2** (hap1), GCA_965637385.2 (hap2) | NCBI/ENA | open | ToL open | 697 / 702 Mb | VERIFIED |
| A10 | *C. crenata* 'Ginyose' (Shirasawa 2021) | **GCA_019972055.1** (contigs); DRA012289 | NCBI/DDBJ | open | paper CC-BY-NC 4.0 | 721 Mb | VERIFIED |
| A11 | *C. crenata* Korean National Monument 498 | **GCA_020976635.1** | NCBI | open | NCBI | 765 Mb | VERIFIED |
| B1 | **Westbrook et al. 2026 Science** supplementary data (phenotypes, GBS VCF, QTL, RNA-seq counts, BLUPs) | Dryad **doi:10.5061/dryad.4xgxd25mj** | Dryad | **open, no login** | **CC0** | 292.5 MB total (VCF 105 MB) | VERIFIED |
| B2 | TACF GBS raw reads (Westbrook 2026) | SRA **PRJNA507748** | NCBI SRA | open | NCBI | 3,277 runs; ~1.56 TB (SRA) | VERIFIED |
| B3 | Ellis-1 / Mahogany / Nanking genome raw reads + RNA-seq (incl. blight-inoculated stems) | Umbrella **PRJNA1147634** -> PRJNA1148431, PRJNA1148435, PRJNA1148437 (+ JGI HAP2 PRJNA1190967/1190970) | NCBI SRA | open | NCBI | 546 GB / 193 GB / 192 GB (SRA) | VERIFIED |
| B4 | Westbrook et al. 2020 Evol Appl genomic selection data (B3F2 VCFs + phenotypes) | Dryad **doi:10.5061/dryad.8w9ghx3gn** | Dryad | open | CC0 | 1.02 GB (imputed VCF 18 MB) | VERIFIED |
| B5 | Backcross genomic-selection reads (likely Westbrook 2020) | SRA **PRJNA507747** | NCBI SRA | open | NCBI | 365 runs, 241 GB | VERIFIED (paper link UNVERIFIED) |
| C1 | Range-wide WGS of wild *C. dentata* (Sandercock 2022 Mol Ecol) | SRA **PRJNA804196** | NCBI SRA | open | NCBI | 386 runs, ~1.8 TB (SRA), 5.5 Tbases | VERIFIED (paper link from Ag Data Commons) |
| C2 | WGS of TACF backcross + large surviving trees (Sandercock 2024 PNAS, probable) | SRA **PRJNA1070245** | NCBI SRA | open | NCBI | 371 runs, ~1.14 TB | VERIFIED (paper link UNVERIFIED) |
| C3 | Sandercock 2024 PNAS climate-SNP VCF + genetic map + seed zones | Zenodo **10.5281/zenodo.10676843** | Zenodo | open | CC-BY 4.0 | ~1.6 MB | VERIFIED |
| C4 | RADseq of North American *Castanea* (Fertakos/Spriggs 2022 AJB) | SRA **PRJNA720697**; Dryad doi:10.5061/dryad.3xsj3txff | NCBI, Dryad | open | CC0 | 50 runs 16 GB; Dryad 339 MB | VERIFIED |
| C5 | GBS North American *Castanea* incl. *C. alabamensis* (Perkins et al.) | SRA **PRJNA541592**; Dryad doi:10.5061/dryad.s5d698d | NCBI, Dryad | open | CC0 | 40 runs 5.7 GB; Dryad 376 MB | VERIFIED |
| C6 | Phytophthora-resistance RAD-seq hybrid families (Clemson) | SRA **PRJNA478429** | NCBI SRA | open | NCBI | 979 runs, 376 GB | VERIFIED |
| C7 | Fan et al. 2024 blight QTL/GWAS (Mahogany, Nanking, M16 families) | TreeGenes **TGDR1224** + Frontiers suppl. | TreeGenes, Frontiers | open (TreeGenes page loads; file-level login UNVERIFIED) | CC-BY 4.0 (article) | Data Sheet 1 zip 14.7 MB | VERIFIED |
| D1 | *C. dentata* blight-inoculation RNA-seq (Ellis-1 and others, 3 d / 10 d, inoculated vs wound) | within **PRJNA1148431** (74 RNA-seq runs) + count matrix Dryad SIData14 | NCBI, Dryad | open | NCBI / CC0 | counts 11.8 MB; raw ~hundreds of GB | VERIFIED |
| D2 | *C. mollissima* blight-inoculation RNA-seq (Mahogany, Nanking) | within **PRJNA1148435 / PRJNA1148437** + Dryad SIData15 | NCBI, Dryad | open | NCBI / CC0 | counts 10.3 MB | VERIFIED |
| D3 | *C. mollissima* early blight-infection transcriptome (Beijing Univ. Agric.) | BioProjects **PRJNA827655**, **PRJNA826977** | NCBI | **no public SRA runs found** | n/a | n/a | VERIFIED (empty) |
| D4 | *C. dentata* RNA-seq (Clemson / Guangxi, 2026) | **PRJNA1354874** | NCBI SRA | open | NCBI | 15 runs, 29 GB | VERIFIED (topic: "Transcriptomic analysis" only) |
| E1 | Darling 54 field/growth phenotypes (Wegner et al. 2025 For. Ecol. Manage.) | Dryad **doi:10.5061/dryad.ht76hdrvt** | Dryad | open | CC0 | 0.4 MB | VERIFIED |
| E2 | Darling 54 blight/height phenotypes + canker photos | Dryad 4xgxd25mj SIData9 + JPGs | Dryad | open | CC0 | 42 KB + ~45 MB jpg | VERIFIED |
| F1 | *Cryphonectria parasitica* EP155 v2.0 (Crypa2) | NCBI **GCF_011745365.1** / GCA_011745365.1; JGI MycoCosm "Crypa2" | NCBI, JGI | NCBI open; MycoCosm JGI login | JGI "Unrestricted" | 43.9 Mb, 26 scaffolds | VERIFIED |
| F2 | *C. parasitica* ES15 chromosome-level | **GCA_018104285.1** | NCBI | open | NCBI | 43.2 Mb | VERIFIED |
| F3 | *C. parasitica* population genomes (WSL, ~40+ isolates; INRAE; ESE) | PRJNA644891, PRJNA492223, PRJNA1198726 | NCBI | open | NCBI | ~43 Mb each | VERIFIED |
| G1 | Castanea Genome Database + curated datasets (Fan et al. 2025 Sci Data) | castaneadb.net; figshare 10.6084/m9.figshare.27060067 | CGD, figshare | open | **CC BY-NC-ND 4.0** (article) | UNVERIFIED | VERIFIED (site up) |
| G2 | Hardwood Genomics Project | hardwoodgenomics.org | — | **offline (DNS does not resolve)** | — | — | VERIFIED offline |

---

## 2. Per-dataset details

### Target 1: *Castanea dentata* reference genomes

#### A1. 'Ellis-1' *C. dentata* v1.0 assembly / v1.1 annotation (current public reference)
- **Tree:** 'Ellis-1' is the wild-type tree that was transformed with the OxO construct to create 'Darling 54' (stated in the Westbrook et al. 2026 manuscript).
- **NCBI:** GCA_047496805.1, assembly name "Cdentata v1.0". Chromosome level, 703,352,433 bp, scaffold N50 59.2 Mb. Released 2025-02-07 by HudsonAlpha. BioProject PRJNA1148431. Annotation was submitted with the assembly.
  - Landing page: https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047496805.1/
  - Download: `datasets download genome accession GCA_047496805.1 --include genome,gff3,protein,cds`, or https://api.ncbi.nlm.nih.gov/datasets/v2/genome/accession/GCA_047496805.1/download
- **Phytozome:** "Castanea dentata v1.1", genome id 673, portal id `Cdentata_v1_1`, in Phytozome 13/14. data_release_policy = **unrestricted**.
  - Files and sizes (JGI Data Portal): `Cdentata_673_v1.0.fa.gz` 209 MB, `.softmasked.fa.gz` 222 MB, `.hardmasked.fa.gz` 126 MB, `Cdentata_673_v1.1.gene.gff3.gz` 5.5 MB, `gene_exons.gff3.gz` 7.7 MB, `protein.fa.gz` 9.4 MB, `cds.fa.gz` 14.4 MB, `transcript.fa.gz` 20.7 MB, `P14.analysis.tsv.gz` (functional annotation) 7.8 MB, `readme.txt`.
  - Landing page: https://phytozome-next.jgi.doe.gov/info/Cdentata_v1_1
  - Download: https://data.jgi.doe.gov/refine-download/phytozome (search "Cdentata")
  - Access: **JGI SSO login required**. Some files showed status "PURGED" or "RESTORED" (tape) on the portal, so a restore request may be needed.
- **Gene IDs:** `Caden.##G######` (for example SAL1 = Caden.04G062600, cited in the APHIS docket).
- **Publication:** the genome is described in Westbrook, J.W., Malukiewicz, J., Zhang, Q., ... Holliday, J.A., Lovell, J.T. (2026) "Genomic approaches to accelerate American chestnut restoration", *Science*, published 2026-02-12, **doi:10.1126/science.adw3225**. Preprint: bioRxiv 10.1101/2025.01.30.635736 (2025, CC-BY 4.0, titled "Improving American chestnut resistance to two invasive pathogens through genome-enabled breeding"). Author manuscript on OSTI: https://www.osti.gov/pages/servlets/purl/3019925
  - Correction to the brief: the author is **not Sandercock as lead**. Sandercock is a co-author. The genome is in the Westbrook/Lovell 2026 Science paper. Sandercock's papers (2022, 2024) used earlier pre-release *C. dentata* assemblies.
- **Format:** FASTA, GFF3. Earlier work (Westbrook 2020 VCF names) refers to a pre-release "Cdentata 0.5" alignment, so coordinates are **not** interchangeable across versions.

#### A2. 'Ellis' HAP1 / HAP2 v3.2 (haplotype-resolved)
- Phytozome genome ids **1062** (HAP1) and **1063** (HAP2), portal ids `CdentatavarEllisHAP1_v3_2` and `CdentatavarEllisHAP2_v3_2`. Added Aug/Sep 2026. Files include fa.gz (~212/207 MB), gene.gff3, protein, cds, and repeatmasked gff3.
- **Release policy: "restricted"**. Under JGI policy this usually means a pre-publication reserved-analysis period, so genome-wide analyses should not be published without contacting the data producers. Read the genome's Data Release Policy file before use.
- No NCBI accession found. Publication: **UNVERIFIED**.

### Target 2: *C. mollissima* (Chinese chestnut)

| Assembly | NCBI | Level / size | Publication | Notes |
|---|---|---|---|---|
| **Mahogany HAP1 / HAP2** | GCA_053895485.1 (PRJNA1148435) / GCA_053895495.1 (PRJNA1190967) | Chromosome; 720 / 708 Mb; N50 ~60 Mb | Westbrook et al. 2026 Science | Phytozome 733/729, unrestricted, JGI login. Mahogany is a TACF resistance founder. |
| **Nanking HAP1 / HAP2** | GCA_053895295.1 (PRJNA1148437) / GCA_053895285.1 (PRJNA1190970) | Chromosome; 718 / 707 Mb | Westbrook et al. 2026 Science | Phytozome 732/731. Some HAP2 files show "PURGED" (tape). |
| **Vanuxem** | GCA_000763605.2 (ASM76360v2, PRJNA46687, Clemson CUGI) | Scaffold; 725 Mb; N50 ~102 kb | Staton, M.E. et al. 2020, *Tree Genetics & Genomes* 16:57, doi:10.1007/s11295-020-01454-y | v1.1 was first released on Hardwood Genomics (2014). Pseudomolecule versions v3.2 / v4.x (Fan 2024 uses **v4.3**) were hosted on Hardwood Genomics, which is now offline. Current download location for v4.3: **UNVERIFIED**. |
| **N11-1** | GCA_014183005.1 (PRJNA559042, Shandong Acad. Agric. Sci.) | Scaffold in NCBI (paper: 99.75% anchored to 12 chr); 689 Mb | Wang, J. et al. 2020, *G3* 10(10), doi:10.1534/g3.120.401532 | |
| **HBY-2 (wild)** v1 | TreeGenes FTP `https://treegenesdb.org/FTP/Genomes/Camo/v1.1/` (Camo.1_1.fa.gz 220 MB, 785.5 Mb, 2,707 contigs; gff, pep, cds, EnTAP annotation) | Contig; 785.5 Mb | Xing, Y. et al. 2019, *GigaScience* 8(9) giz112, doi:10.1093/gigascience/giz112 (CC-BY 4.0) | TreeGenes labels this "Camo v1.1". The QUAST stats match the HBY-2 GigaScience assembly, not Vanuxem. |
| **HBY-2 v2 (Cmv2)** | GCA_048127415.1 (PRJNA527178) | Chromosome; 755 Mb | Fan et al. 2025 Sci Data (see G1); figshare https://figshare.com/articles/dataset/Wild_Chinese_chestnut_genome_V2_/28098758 | |
| Others (T2T 'Lan You', Frontiers Plant Sci 2024; Guangxi T2T PRJNA912750; H7/ZS/YH; 'Sun' PRJNA540917) | Not in NCBI Assembly as of 2026-11-13 | — | — | Probably in CNGB / GWH. **UNVERIFIED**. |

### Target 3: *C. sativa* and *C. crenata*

- **C. sativa 'Marrone di Chiusa Pesio'**: GCF_040712315.1 / GCA_040712315.1 (hap, PRJNA1095813) and GCA_040712295.1 (PRJNA1095812). Chromosome level, 716/713 Mb. Fondazione Edmund Mach. RefSeq annotation GCF_040712315.1-RS_2025_07. Paper: Bianco, L. et al. 2024, *BMC Genomic Data* 25, doi:10.1186/s12863-024-01245-7 (CC-BY 4.0).
- **C. sativa dhCasSati1 (Wellcome Sanger / Darwin Tree of Life)**: GCA_965637475.2 (hap1, chromosome, 697 Mb, PRJEB91628) and GCA_965637385.2 (hap2). Released 2026-04-04. Genome note publication: **UNVERIFIED**.
- **C. sativa mtDNA**: GCA_965250345.1 (403 kb).
- **C. crenata 'Ginyose'**: GCA_019972055.1 (CCR_r1.0, contig level in NCBI, 721 Mb, PRJDB11900, Kazusa). Paper: Shirasawa, K. et al. 2021, *DNA Research* 28(5) dsab016, doi:10.1093/dnares/dsab016 (CC-BY-NC 4.0). Pseudomolecules are described in the paper. Their availability (possibly at Kazusa's Plant GARDEN) is **UNVERIFIED**.
- **C. crenata Korean National Monument 498**: GCA_020976635.1 (scaffold, 765 Mb, NIFoS, PRJNA694372). Publication **UNVERIFIED**.
- **C. crenata 'Tsukuba'**: Wang, S. et al. 2022, *Front. Plant Sci.* 13:1049253, doi:10.3389/fpls.2022.1049253. A 718 Mb assembly on 12 pseudochromosomes. **Not found in NCBI Assembly**. Accession (probably CNGB/GWH) **UNVERIFIED**.

### Target 4: Population resequencing, GBS, and genotyping (American chestnut and TACF backcross)

All counts below come from NCBI SRA runinfo on 2026-11-13.

| BioProject | Title (NCBI) | Runs / BioSamples | Strategy / platform | Size (SRA) | Submitter | Linked paper |
|---|---|---|---|---|---|---|
| **PRJNA804196** | Whole-genome resequencing of *Castanea* species | 386 / 386 (all labeled *C. dentata* in SRA) | WGS, NovaSeq 6000 | 1,816 GB; 5.5 Tbases | Virginia Tech | Sandercock, A.M. et al. 2022 "Frozen in time...", *Mol. Ecol.* 31(18):4640-4655, doi:10.1111/mec.16629 (384 wild trees). The link is via the Ag Data Commons record. The BioProject description also lists other *Castanea* species. |
| **PRJNA1070245** | Whole genome sequencing of chestnut | 371 / 371 | WGS, NovaSeq 6000 | 1,142 GB | Virginia Tech | Probably Sandercock, A.M., Westbrook, J.W., Zhang, Q., Holliday, J.A. 2024 *PNAS* 121, doi:10.1073/pnas.2403505121 (269 backcross trees, CC-BY 4.0). Link **UNVERIFIED**. |
| **PRJNA507748** | American and Chinese chestnut sequencing | 3,277 / 3,277 | GBS 3,221 (NovaSeq) + 56 OTHER (HiSeq 4000) | 1,560 GB | Virginia Tech | Westbrook et al. 2026 *Science* (stated in the paper's data availability) |
| **PRJNA507747** | American chestnut sequencing (genomic selection for *C. parasitica* resistance) | 365 / 365 (*C. dentata* x *C. mollissima*) | OTHER (GBS-like), HiSeq 4000 | 241 GB | Virginia Tech | Probably Westbrook, J.W. et al. 2020 *Evol. Appl.* 13(1):31-47, doi:10.1111/eva.12886. Link **UNVERIFIED**. |
| PRJNA478429 | Castanea raw reads: genetics of resistance to *Phytophthora cinnamomi* | 979 (975 hybrids) | RAD-seq, HiSeq 2500 | 376 GB | Clemson | Phytophthora QTL (Zhebentyayeva et al. 2019 *Phytopathology* 109:1594, as cited by Westbrook 2026). Link **UNVERIFIED**. |
| PRJNA720697 | Evolution of *Castanea* in North America: RADseq | 50 | ddRAD, NovaSeq | 16 GB | Harvard | Fertakos/Spriggs et al. 2022 *Am. J. Bot.*, doi:10.1002/ajb2.1726. Dryad doi:10.5061/dryad.3xsj3txff (CC0, 339 MB). |
| PRJNA541592 | Genetic diversity of North American chestnut species (GBS) | 40 | RAD-seq, HiSeq 2500 | 5.7 GB | UT Chattanooga | Perkins et al. (*C. alabamensis*, Systematic Botany, doi:10.1600/036364421X16370109698524). Dryad doi:10.5061/dryad.s5d698d (CC0, 376 MB). |
| PRJNA474773 | Pooled WGS of hybrids (fox squirrel caching) | 3 | WGS pools | 12.9 GB | Purdue | — |
| PRJNA837224 | Focused-ultrasound gDNA extraction (GBS replicates, 1 tree) | 18 | GBS | 13.4 GB | Virginia Tech | — |

**Processed genotype files (open, no login):**
- Dryad 4xgxd25mj **SIData2.tacf.gbs.genotypes.imputed.filtered.vcf.gz**: 105 MB, **93,333 SNPs x 5,003 trees**, Beagle-imputed, in Ellis-1 coordinates.
- Dryad 4xgxd25mj SIData3 (hybrid/species ancestry proportions), SIData5 (ancestry tract coordinates per tree), SIData6 (TACF pedigree 2024), SIData23 (AA/AC/CC ancestry genotype matrix for QTL), SIData24 (genetic map).
- Dryad 8w9ghx3gn (Westbrook 2020): `Chestnut_B3F2_August2018_MAF01_missing10_Cdentata0.5alignment_imputed.vcf.gz` (18 MB), the not-imputed VCF (1.0 GB), and Clapper/Graves B3F2 phenotypes and pedigrees. The coordinates are **C. dentata v0.5 (pre-release)**.
- Zenodo 10676843 (Sandercock 2024 PNAS): `wild_american_chestnut_18483_climate_associated_SNPs.vcf.gz` (1.3 MB, 356 trees), `gmbigxhorn.jtl.map.2022.csv`, seed-zone shapefiles, and an R script. Code: https://github.com/alex-sandercock/castgen. CC-BY 4.0.
- Note: no full genome-wide VCF of the 384 wild trees (Sandercock 2022) was found in a public repository. Reconstructing it requires the raw reads from PRJNA804196. **UNVERIFIED** whether one exists elsewhere.

### Target 5: RNA-seq of blight (*C. parasitica*) inoculation

- **Westbrook et al. 2026 resistant vs susceptible experiment (best dataset):** blight-inoculated vs wound-only stems of *C. mollissima* (resistant) and *C. dentata* (susceptible) at 3 and 10 days, n = 6 per treatment.
  - Raw reads: SRA **PRJNA1148431** (*C. dentata*, 74 RNA-seq runs, also used for annotation), **PRJNA1148435** (Mahogany, 72 runs, 193 GB), **PRJNA1148437** (Nanking, 74 runs, 192 GB). These BioProjects mix annotation tissues with the inoculation libraries. Use Dryad **SIData13.chestnut.rnaseq.metadata.v2.txt** (54 KB) to map library -> species / genotype / tissue / timepoint / treatment / SRA read IDs.
  - Processed: **SIData14** *C. dentata* count matrix (Ellis genome, 11.8 MB), **SIData15** *C. mollissima* count matrix (Mahogany HAP1, 10.3 MB), SIData16 (within/between-species allele contrasts, 45 MB), SIData17 (CNV-expansion expression), SIData18 (DEG KEGG enrichment). All CC0 and open.
- **PRJNA827655 / PRJNA826977** (Beijing Univ. of Agriculture, 2022): "Transcriptome analysis of genes involved in chestnut blight at the early stage of infection in Chinese chestnut". The BioProjects exist, but **0 SRA runs were publicly retrievable** on 2026-11-13.
- **PRJNA1354874** (*C. dentata*, Clemson + Guangxi Forestry Research Inst., 15 runs, NextSeq 2000, 29 GB, released 2026). The description says only "Transcriptomic analysis". Whether it is blight-related is **UNVERIFIED**.
- **Phytophthora (not blight) comparison:** PRJNA1108966, *C. sativa* (susceptible) vs *C. crenata* (resistant) inoculated with *P. cinnamomi*. 36 runs, 106 GB, InnovPlantProtect, 2024.
- **Older 454 blight transcriptomes** (Barakat et al. 2009/2012, Hardwood Genomics / CUGI): SRA holds 7 *C. dentata* and 2 *C. mollissima* 454 EST runs from CUGI (2008-2009) with no BioProject. Exact run accessions and their mapping to the papers are **UNVERIFIED**. Fan et al. 2025 Sci Data says these blight transcriptome libraries moved to TreeGenes. Location **UNVERIFIED**.
- **Fungal side:** many *C. parasitica*-only RNA-seq projects exist (Guangxi Univ.: PRJNA642399, PRJNA1048655, PRJNA1158781, PRJNA1357286; WSL PRJNA982774; Carleton PRJNA666425).

### Target 6: Transgenic Darling 58 / Darling 54 (OxO)
- **No public raw WGS or RNA-seq of Darling 54 or Darling 58 was found.** NCBI BioProject, SRA, and BioSample searches for "Darling 54/58" and Castanea + "oxalate oxidase/transgenic" returned 0 hits.
- **Wild-type background:** 'Ellis-1' (the Darling 54 parent) is the *C. dentata* reference genome (A1). The OxO construct in Darling 54 is inserted in **SAL1 (Caden.04G062600)** on chromosome 4. A deletion of about 1,069 bp is reported in TACF/APHIS docket comments. The Westbrook 2026 manuscript says Caden.04G06260 is a single-copy gene, and reports that 8/99 homozygous OxO+ progeny were recovered versus the 25% expected.
- **Open phenotype data:**
  - Dryad 4xgxd25mj **SIData9.darling54.blight.height.phenotypes.purdue.txt** (OxO+ n = 259 vs WT n = 217 full sibs), plus 10 canker photos (JPG).
  - Dryad **doi:10.5061/dryad.ht76hdrvt**: Wegner, Drake, Newhouse, Satchwell et al. 2025, "Evaluating transgenic Darling 54 American chestnuts for reintroduction: survivorship, growth, and respiration in a common garden", *Forest Ecology and Management*, doi:10.1016/j.foreco.2025.123361. CC0, 0.4 MB.
- Related preprint: Klak et al. 2025 "Speed breeding transgenic American chestnut trees toward restoration", bioRxiv doi:10.1101/2025.05.19.654928 (CC-BY-NC-ND). Sequence data for it: **UNVERIFIED**.
- Context sources: SUNY-ESF science update https://www.esf.edu/chestnut/science-update/index.php and TACF https://tacf.org/darling-58/

### Target 7: *Cryphonectria parasitica* genome
- **EP155 v2.0 ("Crypa2")**: NCBI **GCF_011745365.1** (RefSeq) / GCA_011745365.1. Scaffold level, 43.87 Mb, scaffold N50 5.1 Mb, PRJNA207842, DOE JGI, released 2020-03-25, annotated.
  - NCBI landing page: https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_011745365.1/
  - JGI MycoCosm: https://mycocosm.jgi.doe.gov/Crypa2 (the page returns HTTP 403 to automated fetches, so its content was not checked directly). The JGI Data Portal lists "Cryphonectria parasitica EP155 v2.0" with 24 files (for example `Cparasiticav2.GeneCatalog20091217.proteins.fasta.gz` 3.1 MB, FrozenGeneCatalog gff3), data_utilization_status **Unrestricted**. JGI login is required to download from JGI. NCBI is open.
  - Paper: Crouch, J.A. et al. 2020, "Genome sequence of the chestnut blight fungus *Cryphonectria parasitica* EP155: a fundamental resource for an archetypical invasive plant pathogen", *Phytopathology* 110(6):1180-1188, doi:10.1094/PHYTO-12-19-0478-A. Supplementary data: USDA Ag Data Commons doi:10.15482/USDA.ADC/1518485.
- **ES15** (INRAE): GCA_018104285.1, chromosome level, 43.2 Mb (PRJNA700518).
- **Population genomes:** PRJNA644891 (WSL, ~40+ isolates, scaffold level), PRJNA492223 (INRA, western Europe), PRJNA1198726 (ESE, 2025, contig level). NCBI reports 99 *C. parasitica* assemblies in total. Also JGI "C. parasitica SG2" (the weakly virulent strain used by TACF for inoculation). Its file availability is **UNVERIFIED**.

### Target 8: Blight-resistance QTL intervals and genomic prediction

- **Westbrook et al. 2026 Science** (Dryad 4xgxd25mj, CC0) is the best source of machine-readable coordinates:
  - **SIData26.blight.prr.qtl.gwas.intervals.metadata.oct2025.v4.csv** (14 KB): blight and root-rot QTL/GWAS intervals with QTL ID, source, population, study, n, peak/start/end in **Ellis** and in **Mahogany/Nanking haplotype** coordinates, LOD/P, PVE, effect, and frequency. It also integrates intervals from previous studies (Fig. S16).
  - SIData25 (C. mollissima allele effects, 641 markers), SIData27 (GWAS P-values and effects, 12 MB), SIData28 (single-step GBLUP breeding values for blight, root rot, and height), SIData29 (genomic selection simulation outputs), SIData1 (phenotypes for 5,501 trees).
  - QTL populations: Clapper descendants n = 1,324 and Graves descendants n = 1,275.
- **Fan, S., Georgi, L.L., Hebard, F.V., Zhebentyayeva, T., ... Nelson, C.D. 2024**, "Mapping QTLs for blight resistance and morpho-phenological traits in inter-species hybrid families of chestnut (*Castanea* spp.)", *Front. Plant Sci.* 15:1365951, doi:10.3389/fpls.2024.1365951 (CC-BY 4.0).
  - Reports 29-31 blight QTL on 11 chromosomes. Positions are in **cM on *C. mollissima* Vanuxem v4.3**.
  - Supplementary Tables S4/S5 (GWAS intervals), S6 (F2 map), S8 (candidate genes), S9 (MAS markers). Data Sheet 1 is a 14.7 MB zip.
  - Data: TreeGenes **TGDR1224** https://treegenesdb.org/tpps/details/TGDR1224 (page loads, genotype + phenotype study).
  - Fan 2024 Table 1, MQM F2, from the article text (verify against the original because the HTML table is garbled): Chr2 29.9-45.9 cM; Chr5 21.4-22.2; Chr7 34.4-47.9; Chr8 6.9-23.2; Chr11 26.5-31.0; Chr12 28.0-30.7.
- **Classic Cbr1/Cbr2/Cbr3** (Kubisiak et al. 1997, *Phytopathology*; verified by Kubisiak et al. 2013, *Tree Genet. Genomes*, doi:10.1007/s11295-012-0579-3) are on linkage groups **B, F, G** (Cbr1 = LG B, Cbr3 = LG G). These are genetic-map positions only. Physical coordinates on Ellis are best taken from SIData26, which reports co-localisation with previous studies. Exact cM positions of Cbr1-3 were **UNVERIFIED** in this pass.
- **BAC sequences across the three QTL regions (Vanuxem)**: SRA PRJNA266703 (U. Tennessee, 12 runs, 6.7 GB, 454 + MiSeq).
- **Genomic prediction papers:**
  - Westbrook, J.W. et al. 2020 (online 2019-12-29), "Optimizing genomic selection for blight resistance in American chestnut backcross populations: a trade-off with American chestnut ancestry implies resistance is polygenic", *Evol. Appl.* 13:31-47, doi:10.1111/eva.12886, CC-BY 4.0. Data: Dryad doi:10.5061/dryad.8w9ghx3gn (CC0, 1.0 GB).
  - Westbrook et al. 2026 *Science* doi:10.1126/science.adw3225 (above).

### Target 9: Hardwood Genomics Project
- **hardwoodgenomics.org does not resolve in DNS** (checked 2026-11-13 from this machine, while treegenesdb.org resolved normally). It should be treated as **offline**.
- Fan et al. 2025 *Sci Data* states the Hardwood Genomics content (including the chestnut blight transcriptome libraries) moved to **TreeGenes**.
- TreeGenes FTP check: the only chestnut genome folder found is `https://treegenesdb.org/FTP/Genomes/Camo/v1.1/`. It holds the HBY-2 785 Mb assembly, not Vanuxem. Other "Ca**" codes are other genera (Casv = *Cannabis sativa* GCF_029168945, Casn = *Camellia sinensis*). The Vanuxem v3.2/v4.x pseudomolecules and the Hardwood Genomics chestnut transcriptome assemblies were **not located** (**UNVERIFIED** current host). They may be reachable through the TreeGenes web UI, or by contacting the Staton lab (Univ. Tennessee).

### Target 10: Open phenotype data (canker severity etc.)
- **Dryad 4xgxd25mj SIData1.blight.phenotypes.all.oct2025.v4.txt** (1.3 MB, CC0): 5,501 TACF hybrid and wild-type trees at 91 orchards, inoculated with SG2,3 and/or EP155. Columns cover canker length/width and morphology (mainstemalive, largecankers, blightcontained, exposedwood, sporulation, sunkenswollen), height, blight resistance index, ancestry, site/climate, and QTL/GWAS inclusion flags.
- SIData7 (progeny blight resistance validation), SIData8 (Scrivener SSA 2025), SIData9 (Darling 54), SIData21/22 (root rot raw/summary), SIData28 (BLUPs).
- **Dryad 8w9ghx3gn** (Westbrook 2020): B3F3 progeny tests 2011-2016 and Clapper/Graves B3F2 phenotypes 2018.
- **Dryad ht76hdrvt**: Darling 54 survivorship / growth / respiration.
- **TreeGenes TGDR1224**: Fan 2024 canker phenotypes (SG2-3 and EP155, early/late).
- Historical: Dryad doi:10.5061/dryad.h70rxwdrr (primary-source documents on chestnut blight in Tennessee, 1905-1950) and doi:10.5061/dryad.4b8gthtkk (floristic changes after blight).

### G1. Castanea Genome Database (CGD)
- Fan, J., Zhang, Y., ... Xing, Y. 2025, "Comprehensive curation and validation of genomic datasets for chestnut", *Scientific Data* 12:860, doi:10.1038/s41597-025-05162-x (CC BY-NC-ND 4.0).
  - Covers eight *Castanea* species, 213 RNA-seq samples, and 348 resequencing samples.
  - Data: figshare doi:10.6084/m9.figshare.27060067, GEO GSE284510/GSE284516/GSE284517/GSE284518, EVA ERP170716.
  - Portal: http://castaneadb.net (HTTP 200 on 2026-11-13). Its emphasis is Chinese chestnut.

---

## 3. Recommended first analyses (ranked for laptop feasibility)

Ranking criteria: small, open (no login), well annotated, and directly relevant to blight resistance.

1. **Blight phenotype + ancestry exploration (Dryad 4xgxd25mj SIData1, SIData3, SIData28; ~3 MB, CC0).** Look at the resistance index distribution vs *C. dentata* ancestry (the polygenic trade-off), and at site effects. Pure pandas/R and runs in seconds.
2. **QTL interval catalog and genome browser track (SIData26 + SIData25 + Ellis v1.1 GFF3 from NCBI GCA_047496805.1; ~200 MB with genome, ~10 MB without).** Build a BED of blight/root-rot QTL on Ellis coordinates and intersect it with gene models to list candidate genes. Use NCBI to avoid the JGI login. Confirm that the NCBI annotation gene IDs match the Phytozome `Caden.*` IDs before joining (**UNVERIFIED**).
3. **Resistant vs susceptible differential expression (SIData13 metadata + SIData14 / SIData15 count matrices, ~22 MB).** Reproduce the DESeq2/edgeR inoculated vs wound contrasts at 3 d / 10 d for each species, then join on orthogroups/single-copy orthologs (SIData11 pangenes, 15 MB). No alignment needed.
4. **Genomic prediction re-implementation (SIData2 VCF 105 MB + SIData1/SIData28).** 93k SNPs x 5k trees fits in laptop RAM. Run GBLUP/rrBLUP and cross-validate against the published BLUPs. A smaller warm-up is the Westbrook 2020 imputed VCF (18 MB, Dryad 8w9ghx3gn), but its coordinates are on C. dentata v0.5.
5. **Climate-adaptation SNP set (Zenodo 10676843, 1.6 MB).** PCA / seed-zone mapping on 18,483 climate-associated SNPs from 356 wild trees.
6. **Comparative genomics, Ellis vs Mahogany/Nanking vs *C. sativa* / *C. crenata* (NCBI, ~200 MB each).** Synteny with minimap2 / GENESPACE, done chromosome by chromosome. Feasible on a 16 GB laptop, with whole-genome alignment taking hours.
7. **Pathogen genomics (*C. parasitica* EP155 GCF_011745365.1, 44 Mb).** Effector/secretome prediction and comparison of the ~40 WSL isolate assemblies. Small genomes, so laptop-friendly.
8. **Raw-read reanalysis (PRJNA1148431/5/7 RNA-seq subsets; then PRJNA804196 / PRJNA1070245 / PRJNA507748).** Hundreds of GB to TB scale, so this needs a cluster or cloud. Only re-quantifying selected RNA-seq libraries with salmon is laptop-feasible.
9. **Phytozome-only resources (Ellis HAP1/HAP2 v3.2).** Lowest priority: they need a JGI login and carry a **restricted** release policy.

---

## 4. Unverified / could not find

- **Ellis v3.2 haplotype assemblies:** publication, NCBI accessions, and the exact terms of the "restricted" policy.
- **C. mollissima 'Vanuxem' pseudomolecules (v3.2, v4.2/v4.3):** current download host after Hardwood Genomics went offline. Not on the TreeGenes FTP genome tree.
- **C. crenata 'Tsukuba' (Wang 2022) and *C. mollissima* T2T assemblies ('Lan You' 2024; Guangxi PRJNA912750), plus the H7 / ZS / YH / 'Sun' assemblies:** not in NCBI Assembly. Probably in CNGB / GWH. Accessions not confirmed.
- **C. crenata 'Ginyose' pseudomolecule (chromosome-level) download location** (NCBI holds contigs only).
- **Links between BioProjects and papers:** PRJNA1070245 -> Sandercock 2024 PNAS; PRJNA507747 -> Westbrook 2020; PRJNA478429 -> Zhebentyayeva 2019. These are inferred from titles, descriptions, and dates.
- **Full genome-wide VCF for the Sandercock 2022 wild-tree resequencing:** not found in Dryad or Zenodo.
- **Darling 54 / Darling 58 transgenic sequence data:** no public WGS, RNA-seq, or insertion-site reads found. Only phenotype data and docket text exist.
- **Barakat et al. 454 blight transcriptome:** SRA run accessions and their current TreeGenes location.
- **PRJNA827655 / PRJNA826977:** blight early-infection RNA-seq in *C. mollissima* with no public SRA runs. **PRJNA1354874:** subject (blight or not).
- **Exact cM positions of Cbr1/Cbr2/Cbr3** from Kubisiak 1997/2013. Use SIData26 for physical intervals.
- **JGI MycoCosm Crypa2 portal page:** returned 403 to automated fetch. Its file listing was confirmed only through the JGI Data Portal API.
- **TreeGenes TGDR1224 file-level access** (whether login is needed for genotype/phenotype downloads).
- **Whether NCBI GCA_047496805.1 annotation gene IDs equal Phytozome `Caden.*` IDs.**
- **castaneadb.net / figshare 27060067 file sizes and per-file licenses.**

## Access notes
- **No login:** NCBI (Datasets CLI / SRA; ENA mirrors SRA as FASTQ over FTP/Aspera), Dryad (CC0; files can be downloaded through the web UI. The `/api/v2/files/*/download` endpoint returned "Unauthorized" without a token, so use the web "Download" links or the dataset zip), Zenodo, TreeGenes FTP, castaneadb.net.
- **JGI SSO login required:** Phytozome (data.jgi.doe.gov) and MycoCosm. Some Phytozome files are on tape ("PURGED" status) and need a restore request. Ellis HAP1/HAP2 v3.2 carry a **restricted** data release policy.
- **Recommended path:** use NCBI copies of the Ellis / Mahogany / Nanking assemblies (open) instead of Phytozome wherever possible.
