---
title: DNA sequencing and genomes
summary: What a reference genome is, how scientists read chestnut DNA and compare it to the reference, and how that leads to the advanced track.
order: 6
references:
  - text: "National Human Genome Research Institute. DNA sequencing fact sheet."
    url: https://www.genome.gov/about-genomics/fact-sheets/DNA-Sequencing-Fact-Sheet
  - text: "National Human Genome Research Institute. Talking Glossary of Genomic and Genetic Terms: Genome."
    url: https://www.genome.gov/genetics-glossary/Genome
  - text: "NCBI Datasets. Castanea dentata genome assembly Cdentata v1.0 (GCA_047496805.1), HudsonAlpha Institute for Biotechnology, 2025."
    url: https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047496805.1/
  - text: "Westbrook, J. W., Malukiewicz, J., Zhang, Q., et al. (2026). Genomic approaches to accelerate American chestnut restoration. Science, 391(6786), 730–735."
    url: https://doi.org/10.1126/science.adw3225
  - text: "Li, H., & Durbin, R. (2009). Fast and accurate short read alignment with Burrows–Wheeler transform. Bioinformatics, 25(14), 1754–1760."
    url: https://doi.org/10.1093/bioinformatics/btp324
  - text: "National Human Genome Research Institute. Talking Glossary of Genomic and Genetic Terms: Single nucleotide polymorphism (SNP)."
    url: https://www.genome.gov/genetics-glossary/Single-Nucleotide-Polymorphisms-SNPs
  - text: "Sandercock, A. M., Westbrook, J. W., Zhang, Q., Johnson, H. A., Saielli, T. M., Scrivani, J. A., et al. (2022). Frozen in time: rangewide genomic diversity, structure, and demographic history of relict American chestnut populations. Molecular Ecology, 31(18), 4640–4655."
    url: https://doi.org/10.1111/mec.16629
  - text: "Sandercock, A. M., Westbrook, J. W., Zhang, Q., & Holliday, J. A. (2024). A genome-guided strategy for climate resilience in American chestnut restoration populations. Proceedings of the National Academy of Sciences, 121(30), e2403505121."
    url: https://doi.org/10.1073/pnas.2403505121
  - text: "SUNY College of Environmental Science and Forestry (2023). ESF Darling science update, Dec. 15, 2023."
    url: https://www.esf.edu/chestnut/science-update/index.php
  - text: "Westbrook, J. W., Zhang, Q., Mandal, M. K., et al. (2020). Optimizing genomic selection for blight resistance in American chestnut backcross populations: a trade-off with American chestnut ancestry implies resistance is polygenic. Evolutionary Applications, 13(1), 31–47."
    url: https://doi.org/10.1111/eva.12886
---
The earlier chapters talked about genes, alleles and ancestry as if we could see them. Today we
can. DNA sequencing lets researchers read a chestnut's DNA letter by letter and compare trees with
one another. This chapter explains how, and sets up the advanced track.

## Reading DNA

Sequencing DNA means working out the order of its four bases, A, C, G and T. The sequence shows
which stretches contain genes and which carry instructions that switch genes on and off, and it can
reveal changes in a gene that may cause disease.[@1] Since the Human Genome Project, sequencing has
become fast and cheap enough that whole genomes are sequenced routinely.[@1]

Most sequencing machines cannot read a whole chromosome in one go. They break DNA into many small
pieces and read each one. Each piece of sequence is called a read. Widely used machines produce
huge numbers of short reads,[@5] while newer technologies read long single DNA molecules, for
example by threading them through tiny pores.[@1]

## What a reference genome is

A genome is the complete set of DNA instructions in a cell.[@2] A reference genome is a carefully
assembled, high-quality sequence of one individual's genome that other researchers use as a
standard map.

Building one is like rebuilding a shredded book from millions of overlapping strips. Computers find
reads that overlap and join them into longer and longer stretches, ideally until each chromosome is
one continuous sequence. Researchers then mark where the genes are, a step called annotation.

The current public American chestnut reference genome comes from a tree called Ellis, sampled as
leaves in Syracuse, New York. The assembly is about 703 million bases long, arranged on 12
chromosomes, and it is annotated with about 31,000 protein-coding genes. It was released in 2025 by
the HudsonAlpha Institute for Biotechnology.[@3] A 2026 study described this and new Chinese
chestnut reference genomes, and compared them to look for differences linked to blight
resistance.[@4]

## Comparing a tree to the reference

Once a reference exists, scientists don't need to assemble every tree's genome from scratch.
Instead they sequence a new tree, then use software to find where each short read best matches the
reference. This is called alignment or mapping.[@5]

Where a tree's reads differ from the reference at one letter, that position may be a SNP (single
nucleotide polymorphism, pronounced "snip"): a place where genomes vary at a single base.[@6]
Because each tree has two copies of every chromosome, reads at a given position can show the same
letter (the tree is homozygous there) or two different letters (heterozygous).

Here is a simplified example. The reference reads `...GATTACA...`. A tree's reads at that spot
show `GATTACA` in some reads and `GATCACA` in others. The tree carries two alleles at that position:
one matching the reference (T) and one different (C).

## What this has revealed about chestnut

Comparing many trees to the reference turns abstract ideas from earlier chapters into
measurements.

- **Diversity and populations.** Sequencing 384 wild American chestnuts across the range revealed
  three genetic populations and a north-to-south gradient in diversity.[@7]
- **Local adaptation.** Linking SNPs to local climate defined three seed zones, and sequencing 269
  backcross trees showed how much wild adaptive diversity the breeding program had captured.[@8]
- **Ancestry in hybrids.** By comparing backcross trees with reference panels of pure Chinese and
  pure American chestnut, researchers estimated how much of each tree's genome came from each
  species, and found that selected trees averaged 83% American.[@10]
- **Genomic selection.** DNA markers from thousands of hybrid trees, combined with their blight
  scores, let breeders predict resistance from DNA.[@4,10]
- **Where a transgene landed.** Sequencing showed that the OxO gene in the Darling 54 line sits on
  chromosome 4, inside a gene similar to one called *SAL1* in other plants. SUNY-ESF stated that this
  location warranted further study of the resulting trees.[@9]

## From basic to advanced

You now have the core vocabulary: DNA, genes, alleles, dominance, polygenic traits, backcrossing,
diversity, reference genomes and SNPs. The advanced track uses these to look at chestnut-specific
research in detail: how blight-resistance regions are mapped, how genomic selection models work,
and how the public chestnut data sets can be analysed.
