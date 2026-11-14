---
title: Finding resistance in the genome
summary: How QTL mapping and genome-wide association studies have searched for blight resistance genes, and why the answer turned out to be "many genes, each with a modest effect."
order: 2
references:
  - text: "Kubisiak, T. L., Hebard, F. V., Nelson, C. D., Zhang, J., Bernatzky, R., Huang, H., Anagnostakis, S. L., & Doudrick, R. L. (1997). Molecular mapping of resistance to blight in an interspecific cross in the genus Castanea. Phytopathology, 87(7), 751–759."
    url: https://doi.org/10.1094/PHYTO.1997.87.7.751
  - text: "Kubisiak, T. L., Nelson, C. D., Staton, M. E., ... (2013). A transcriptome-based genetic map of Chinese chestnut (Castanea mollissima) and identification of regions of segmental homology with peach (Prunus persica). Tree Genetics & Genomes, 9, 557–571."
    url: https://doi.org/10.1007/s11295-012-0579-3
  - text: "Fan, S., Georgi, L. L., Hebard, F. V., Zhebentyayeva, T., ... Nelson, C. D. (2024). Mapping QTLs for blight resistance and morpho-phenological traits in inter-species hybrid families of chestnut (Castanea spp.). Frontiers in Plant Science, 15, 1365951."
    url: https://doi.org/10.3389/fpls.2024.1365951
  - text: "Westbrook, J. W., Zhang, Q., Mandal, M. K., Jenkins, E. V., Barth, L. E., Jenkins, J. W., Grimwood, J., Schmutz, J., & Holliday, J. A. (2020). Optimizing genomic selection for blight resistance in American chestnut backcross populations: A trade-off with American chestnut ancestry implies resistance is polygenic. Evolutionary Applications, 13(1), 31–47."
    url: https://doi.org/10.1111/eva.12886
  - text: "Westbrook, J. W., Malukiewicz, J., Zhang, Q., ... Holliday, J. A., & Lovell, J. T. (2026). Genomic approaches to accelerate American chestnut restoration. Science, 391, 730–735."
    url: https://doi.org/10.1126/science.adw3225
  - text: "Westbrook, J. W., et al. (2026). Data from: Genomic approaches to accelerate American chestnut restoration. Dryad (CC0)."
    url: https://doi.org/10.5061/dryad.4xgxd25mj
---
If blight resistance came from one or two genes, breeding it into American chestnut would be
fairly simple: find the genes, follow them with DNA markers, and backcross. For decades that was
the working assumption. The genome studies of the last ten years have tested it, and it has not
held up.

## The tools: QTL mapping and GWAS

A trait like resistance varies by degree, from trees that die quickly to trees that wall the
fungus off. Traits that vary continuously are called *quantitative*. A *quantitative trait
locus*, or QTL, is a stretch of chromosome where the DNA a tree inherits measurably shifts the
trait.

**QTL mapping** works in a family of known parents. If the parents are a Chinese and an American
chestnut, every offspring inherits a patchwork of Chinese and American chromosome segments.
Researchers measure resistance in each offspring, determine which segments it inherited, and ask
where inheriting the Chinese version goes with smaller cankers. The strength of that link is often
reported as a LOD score (the logarithm of the odds that the link is real rather than chance).

**A genome-wide association study (GWAS)** does a similar test across a large, mixed population
rather than one family. It checks thousands of single-letter DNA differences (*SNPs*, single
nucleotide polymorphisms) one by one for association with the trait, while correcting for the
fact that related trees share both DNA and traits.

Both methods have the same weakness. Small studies tend to overestimate the effect of the loci
they find and miss loci with smaller effects.[@4]

## The first map: Cbr1, Cbr2, Cbr3

The first genetic map of chestnut blight resistance came from Thomas Kubisiak and colleagues in
1997. They used an F2 family of 102 trees from a three-generation American × Chinese pedigree,
scored 241 markers, and built a map with 12 linkage groups. They inoculated the trees with two
fungal isolates and measured canker growth over three and a half months.[@1]

Seven regions showed some effect. In models that tested regions together, three stood out and
together explained up to 42.2% of the variation in canker size. At all three, the allele from the
Chinese grandparent went with smaller cankers.[@1] These regions became known as *Cbr1*, *Cbr2* and
*Cbr3* (Castanea blight resistance) and were later placed on a gene-based genetic map of Chinese
chestnut.[@2,3]

Three loci with large effects would have been good news for backcross breeding, and the TACF
program was planned with a small number of resistance genes in mind.[@4]

## Larger studies, more loci

Later studies used more trees and more markers. A 2024 study combined a QTL study in a
'Mahogany'-derived F2 family with GWAS in families descended from three unrelated Chinese trees
('Mahogany', 'Nanking' and 'M16'). Across all analyses it found 31 QTLs on all 12 chromosomes.
It confirmed Cbr1 (on chromosome 2 in that study's numbering) and found QTLs near Cbr3
(chromosome 7), but did not detect Cbr2 (chromosome 6).[@3] The authors described the
architecture as "moderately complex" and suggested using markers for the larger-effect regions
early in breeding and genomic selection for the rest.[@3]

A 2020 analysis of TACF's backcross trees reached a similar conclusion from a different
direction. If a few large genes controlled resistance, some backcross trees should be both highly
resistant and more than 90% American. Instead, resistance fell steadily as American ancestry rose.
A prediction method that assumes many small effects was just as accurate as one designed for a
few large ones. The authors concluded that resistance is polygenic, controlled by many genes.[@4]

## What the 2026 study found

The 2026 *Science* paper by Westbrook and colleagues is the largest test so far. It measured
blight resistance as a single index built from seven canker size and shape traits, scaled from 0
(the average susceptible American chestnut) to 100 (the average resistant Chinese chestnut), after
adjusting for tree age, soil and climate. Trees were genotyped at about 93,000 SNPs.[@5]

**Heritability.** Within the hybrid populations, resistance was moderately heritable
(h² = 0.41 ± 0.03). Heritability is the share of variation in a trait that is passed on through
additive genetic effects.[@5]

**Ancestry.** Resistance was negatively correlated with American ancestry (genetic correlation
r = −0.65). Put simply, more Chinese DNA generally meant more resistance.[@5]

**QTL mapping.** The team mapped QTLs in the two largest backcross populations, descendants of the
'Clapper' tree (1,324 trees) and the 'Graves' tree (1,275 trees). They found four loci in total.
The effects were modest:[@5]

| Locus type | Number | Effect of inheriting Chinese ancestry |
|---|---|---|
| Resistance from the Chinese side | 3 | +9 to +11 index units each |
| Resistance from the American side | 1 | −11 index units |

The fourth locus is a surprise. At that spot, trees with two American copies were *more* resistant.
The authors read this as evidence that useful resistance variants exist in both species, not only
in Chinese chestnut.[@5]

**GWAS.** To gain power, the team ran a GWAS on 3,365 trees with more than 40% American
ancestry, descended from 28 Chinese resistance sources and 406 wild American parents. After
correcting for population structure, 17 SNPs were significantly associated with resistance.
Together they explained 10% of the total variation in resistance and about 25% of the heritable
variation.[@5]

That last number is the key result. Even with thousands of trees, the detectable loci account
for about a quarter of the genetic variation. The rest is spread across many loci too small to
detect one at a time. None of the blight loci the paper found had a large effect.[@5]

## Root rot is different

The same study mapped resistance to *Phytophthora* root rot, a second disease (covered in the
genomic selection chapter). There the picture was different. A single locus on chromosome 5 in
'Graves' descendants raised survival by an estimated 16% when a Chinese allele was inherited, and
it matched a locus found in an earlier study.[@5] Root rot resistance appears to have at least one
large-effect locus. Blight resistance does not.

## Why it matters for breeding

Breeding strategy follows from genetic architecture. Backcrossing works best when a few large
genes control a trait: you can track them and discard everything else. When many small-effect
loci are involved, the better approach is *recurrent selection*: intercross the best trees,
select the best offspring, and repeat, accumulating small gains each generation.[@5]

The 2026 paper concludes that blight resistance needs recurrent selection, ideally guided by
genome-wide markers rather than a handful of known genes.[@5] The next two chapters describe how
the backcross program reached that point and how genomic selection works.

## Open data

The 2026 study released its phenotypes, genotypes, QTL and GWAS intervals, and breeding values as
open (CC0) data on Dryad. The QTL interval table gives positions in both the American 'Ellis' and
the Chinese 'Mahogany' and 'Nanking' genome coordinates, which lets the mapped regions be
compared across studies.[@6]
