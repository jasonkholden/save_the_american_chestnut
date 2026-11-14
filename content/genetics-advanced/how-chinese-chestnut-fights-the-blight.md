---
title: How Chinese chestnut fights the blight
summary: What gene expression, gene family sizes and bark chemistry reveal about why Chinese chestnut resists the blight fungus and American chestnut does not.
order: 5
references:
  - text: "Westbrook, J. W., Malukiewicz, J., Zhang, Q., ... Holliday, J. A., & Lovell, J. T. (2026). Genomic approaches to accelerate American chestnut restoration. Science, 391, 730–735."
    url: https://doi.org/10.1126/science.adw3225
  - text: "Westbrook, J. W., et al. (2026). Data from: Genomic approaches to accelerate American chestnut restoration. Dryad (CC0)."
    url: https://doi.org/10.5061/dryad.4xgxd25mj
  - text: "Rigling, D., & Prospero, S. (2018). Cryphonectria parasitica, the causal agent of chestnut blight: invasion history, population biology and disease control. Molecular Plant Pathology, 19(1), 7–20."
    url: https://doi.org/10.1111/mpp.12542
  - text: "Fan, S., Georgi, L. L., Hebard, F. V., Zhebentyayeva, T., ... Nelson, C. D. (2024). Mapping QTLs for blight resistance and morpho-phenological traits in inter-species hybrid families of chestnut (Castanea spp.). Frontiers in Plant Science, 15, 1365951."
    url: https://doi.org/10.3389/fpls.2024.1365951
---
Mapping tells you *where* resistance genes are. It does not tell you what they do. To get at
mechanism, the 2026 *Science* study compared the two species directly: which genes switch on
when the fungus attacks, which gene families are larger in Chinese chestnut, and which chemicals
are already in the bark before any infection.[@1]

## How the fungus attacks

*Cryphonectria parasitica* is a *necrotroph*: it kills host cells and feeds on the dead tissue.
Its mycelial fans advance through the bark, killing cells with toxins and cell-wall-degrading
enzymes. Oxalic acid, secreted at the advancing edge of the infection, is thought to poison host
cells and help break down cell walls.[@3] In susceptible trees, this keeps the tree from forming
the layer of wound tissue that would otherwise seal the infection off.[@3]

A resistant tree has to do two things: slow the fungus down early, and then wall it off.

## The experiment

The team grew grafted copies of two Chinese chestnuts ('Mahogany' and 'Nanking') and two American
genotypes ('Ellis-1' and a family from Tennessee), plus F1 hybrids, in an outdoor nursery. Each
stem got a small scalpel wound, 1 cm by 2 mm. Half the wounds were inoculated with the virulent
EP155 strain of the fungus; the other half were left as wound-only controls. Stem segments around
the wound were collected 3 and 10 days later, with six biological replicates per treatment.[@1]

Comparing inoculated stems with wound-only stems separates the response to the *fungus* from
the response to the *wound*. The team then used RNA sequencing (RNA-seq), which counts the
messenger RNA copies of each gene to measure how strongly it is expressed. A gene was called
*differentially expressed* if its expression changed at least two-fold with a false discovery rate
below 5%.[@1]

To compare the species fairly, the analysis focused on *single-copy orthologs*: genes present
exactly once in each species' genome and descended from the same ancestral gene, so each American
gene has one clear Chinese counterpart.[@1]

## Two very different responses

Of 17,959 single-copy orthologs expressed in stems, 6,033 (33.6%) responded to the fungus. Most of
these responses were not shared:[@1]

| Response category | Genes |
|---|---|
| Responded to the fungus in either species | 6,033 |
| Responded in only one species | 4,073 (67%) |
| Responded only in American chestnut | 3,025 |
| Switched on only in Chinese chestnut | 548 |

So the two species do not mount the same defence at different strengths. They respond in largely
different ways.[@1]

**In susceptible American chestnut,** the genes that responded only in that species were enriched
for general stress responses, including responses to low oxygen. The authors link this to
the low-oxygen conditions created as the pathogen grows.[@1] One reading is that much of the
American response reflects tissue under attack rather than an effective defence.

**In resistant Chinese chestnut,** the 548 genes switched on only in that species were
over-represented in three kinds of pathway:[@1]

- **Lipid signalling.** Plants use lipid-derived signals to coordinate defence.
- **Secondary metabolism.** Pathways that make defensive chemicals rather than the basic molecules
  of growth.
- **Cell wall strengthening.** Reinforcing walls helps contain a pathogen that digests them.

## Extra gene copies in Chinese chestnut

Gene families can grow or shrink over evolution. Having more copies of a defence gene can mean a
bigger response when it is needed. The team tested this idea using *copy number variation* (CNV),
differences in how many copies of a gene each genome carries.[@1]

They found 1,401 gene families with more copies in all four Chinese chestnut haplotypes than in
American chestnut. In 128 of them, total expression rose significantly more in inoculated Chinese
stems than in inoculated American stems.[@1] Examples include:

- **Phospholipase A2**, an enzyme in lipid signalling.[@1]
- **Phenazine biosynthesis** genes, part of secondary metabolism.[@1]
- **Hydroxyproline-rich glycoproteins**, structural cell wall proteins. Several such families
  appear in the top 20, including one with a copy in Chinese chestnut and none in American.[@1]
- **Beta-1,3-glucanase**, an enzyme that can break down glucans, a component of fungal cell
  walls.[@1]
- **Elicitor-activated gene 3-2**, with about 5.5 copies on average across the Chinese
  haplotypes and none in American chestnut.[@1]

The authors say this supports the hypothesis that gene family expansion has contributed to blight
resistance in *Castanea*.[@1] The full list of 128 families is in the open data.[@2]

## Defences already in place

Some defences do not wait for infection. The team measured 99 compounds in uninfected stems of
8 Chinese and 11 American chestnut trees. Chinese chestnut had higher levels of 41 of them.[@1]

| Compound | Type | Times higher in Chinese chestnut |
|---|---|---|
| Homogentisic acid-2-*O*-glucoside | aromatic | about 227× |
| Lupeol | triterpene | about 22× |
| Betulin | triterpene | about 22× |
| Homogentisic acid | aromatic | about 20× |
| Erythrodiol | triterpene | about 20× |
| β-phenyllactic acid | aromatic | about 9× |

(The paper's main text and its supplementary table give slightly different fold changes for
homogentisic acid and erythrodiol, 18× to 21×, so they are rounded here.)[@1]

The team then grew the fungus on agar containing each compound. **Lupeol completely suppressed
fungal growth.** Erythrodiol partly inhibited it. Betulin had no significant effect. β-phenyllactic
acid, surprisingly, *stimulated* growth.[@1] These are lab-dish results, not proof of what happens
in bark, but they point to a specific target. The authors suggest that boosting triterpene
production, especially lupeol, through breeding or gene editing could improve resistance in
American chestnut.[@1]

The metabolite table has one more notable result. Salicylic acid, a well-known plant defence
hormone, was about four times *lower* in uninfected Chinese chestnut stems than in American
ones.[@1] The paper does not interpret this, and a single snapshot of uninfected tissue cannot say
how the hormone behaves after infection.

## Linking mechanism back to the map

Expression and mapping studies are starting to meet. A 2024 QTL study pointed to a gene that is
up-regulated in Chinese chestnut and encodes a CAP superfamily protein (the family that includes
pathogenesis-related PR-1 proteins), inside a QTL on chromosome 2 that overlaps the classic *Cbr1* region.[@4] Since the 2026
genomes and expression data are public, candidate genes inside every mapped QTL can now be checked
for differences in expression or copy number between species.[@2]

## What is not known yet

Some limits are worth stating plainly.

- The experiment covers two time points in young grafted stems in a nursery, not mature trees in
  a forest.[@1]
- The pathway results are statistical enrichments. They show which kinds of genes respond, not
  which individual genes cause resistance.[@1]
- The study did not directly test whether Chinese chestnut tolerates or breaks down oxalic acid
  better than American chestnut. Oxalate is the target of the transgenic approach in the next
  chapter, but the RNA-seq comparison did not single out oxalate-related genes in its main
  findings.[@1]
- Lignin, a cell-wall polymer often linked to disease resistance, is not among the main findings.
  The cell-wall result rests on structural proteins such as hydroxyproline-rich glycoproteins.[@1]

The overall picture fits the genetics. Resistance looks like the sum of many processes: signalling,
chemical defence, constitutive antifungal compounds and cell wall reinforcement. That is
consistent with the many small-effect loci found by mapping.
