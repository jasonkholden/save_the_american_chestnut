---
title: Genomic selection
summary: How breeders predict a seedling's genetic worth from its DNA, how accurate those predictions are in chestnut, and how the same method is being used against Phytophthora root rot.
order: 4
references:
  - text: "Meuwissen, T. H. E., Hayes, B. J., & Goddard, M. E. (2001). Prediction of total genetic value using genome-wide dense marker maps. Genetics, 157(4), 1819–1829."
    url: https://doi.org/10.1093/genetics/157.4.1819
  - text: "VanRaden, P. M. (2008). Efficient methods to compute genomic predictions. Journal of Dairy Science, 91(11), 4414–4423."
    url: https://doi.org/10.3168/jds.2007-0980
  - text: "Westbrook, J. W., Zhang, Q., Mandal, M. K., Jenkins, E. V., Barth, L. E., Jenkins, J. W., Grimwood, J., Schmutz, J., & Holliday, J. A. (2020). Optimizing genomic selection for blight resistance in American chestnut backcross populations: A trade-off with American chestnut ancestry implies resistance is polygenic. Evolutionary Applications, 13(1), 31–47."
    url: https://doi.org/10.1111/eva.12886
  - text: "Westbrook, J. W., Malukiewicz, J., Zhang, Q., ... Holliday, J. A., & Lovell, J. T. (2026). Genomic approaches to accelerate American chestnut restoration. Science, 391, 730–735."
    url: https://doi.org/10.1126/science.adw3225
  - text: "Westbrook, J. W., James, J. B., Sisco, P. H., Frampton, J., Lucas, S., & Jeffers, S. N. (2019). Resistance to Phytophthora cinnamomi in American chestnut (Castanea dentata) backcross populations that descended from two Chinese chestnut (Castanea mollissima) sources of resistance. Plant Disease, 103(7), 1631–1641."
    url: https://doi.org/10.1094/PDIS-11-18-1976-RE
  - text: "Zhebentyayeva, T. N., Sisco, P. H., Georgi, L. L., Jeffers, S. N., Perkins, M. T., James, J. B., Hebard, F. V., Saski, C., Nelson, C. D., & Abbott, A. G. (2019). Dissecting resistance to Phytophthora cinnamomi in interspecific hybrid chestnut crosses using sequence-based genotyping and QTL mapping. Phytopathology, 109(9), 1594–1604."
    url: https://doi.org/10.1094/PHYTO-11-18-0425-R
  - text: "Sandercock, A. M., Westbrook, J. W., Zhang, Q., & Holliday, J. A. (2024). A genome-guided strategy for climate resilience in American chestnut restoration populations. Proceedings of the National Academy of Sciences, 121, e2403505121."
    url: https://doi.org/10.1073/pnas.2403505121
---
When a trait is controlled by many genes of small effect, there is no short list of genes to
track. Genomic selection gets around this by not trying to find the genes at all. It uses
thousands of markers spread across the genome to predict how good a tree's genes are overall.

## The idea

The method was proposed for livestock in 2001. Meuwissen, Hayes and Goddard showed by
simulation that if markers are dense enough, every gene affecting a trait will sit near some
marker. By estimating effects for all markers at once in a population of measured animals, you
can predict the genetic value of new animals from their DNA alone.[@1]

A few terms make the rest of this chapter easier:

- **Breeding value.** The part of an individual's trait value that it passes on to offspring
  through additive gene effects. A tree with a high breeding value for resistance tends to have
  resistant offspring, even if the tree itself was lucky or unlucky in the field.
- **Training population.** Trees that have been both genotyped and measured (*phenotyped*). The
  model learns from them.
- **Selection candidates.** Trees, often seedlings, that have been genotyped but not yet measured.
  The model predicts their breeding values.
- **GEBV.** Genomic estimated breeding value, the model's prediction.
- **Accuracy.** The correlation between predicted and true breeding values. An accuracy of 1 would
  be perfect; 0 would be useless.

## GBLUP in plain terms

The version TACF uses is GBLUP, genomic best linear unbiased prediction. Instead of estimating
each marker's effect directly, it uses markers to measure how genetically similar every pair of
trees is. That table of similarities is the *genomic relationship matrix*.[@2]

A pedigree says two half-siblings share, on average, a quarter of their genes. Markers show what
they actually share, which can be more or less than that. GBLUP then predicts a candidate's
breeding value from the measured trees it most resembles genetically. If a seedling shares a lot
of DNA with trees that resisted blight, its prediction goes up.[@2]

*Single-step* GBLUP blends pedigree and marker relationships, so trees that were measured but
never genotyped can still contribute.[@4]

This approach assumes many small effects, which suits chestnut. In 2020, TACF found that a
GBLUP-type model predicted the offspring canker severity of BC3F2 trees as accurately as a model
built for a few large-effect genes, and both beat pedigree-only prediction.[@3]

## Why breeders want it

Phenotyping blight resistance is slow. Trees must reach an age where they can be inoculated, and
some symptoms only appear in trees five years or older.[@3] Root rot resistance is measured by
inoculating a tree's offspring. A DNA test on a seedling can be done in its first year.

In the 2020 study, genomic relationships improved predictions for young BC3F2 trees compared with
pedigrees, by an average of 1.3-fold in the 'Clapper' population and 2.5-fold in the 'Graves'
population. Markers revealed hidden relationships that the pedigree records missed.[@3]

## How accurate it is in chestnut

The 2026 *Science* study tested accuracy by hiding the phenotypes of a random 20% of trees with
more than 70% American ancestry, predicting them from the rest, and repeating five times
(*cross-validation*).[@4]

| Trait | Genomic accuracy | Gain over pedigree alone |
|---|---|---|
| Blight resistance | 0.61 ± 0.05 | 1.20× |
| Root rot survival | 0.62 ± 0.08 | 1.16× |
| Height growth | 0.57 ± 0.07 | 1.07× |

These numbers used about 25,000 SNPs. Cutting to about 6,000 SNPs reduced accuracy by less than
2%, so cheaper medium-density genotyping should be enough.[@4]

Genomic prediction is not the most accurate option. Breeding values estimated from a tree's own
and its relatives' phenotypes reached 0.83 to 0.97 for blight resistance.[@4] Its advantage is
speed and cost: it can screen many seedlings before any of them is inoculated.

## How TACF now uses it

TACF's plan uses each method where it works best (a *recurrent genomic selection* cycle):[@4]

1. Make controlled crosses among the best parents.
2. Genotype the seedlings and use genomic prediction to choose which to plant in open-pollinated
   seed orchards.
3. Phenotype trees in replicated field trials and choose the next generation's parents from those
   measurements.
4. Repeat.

To choose parents for the next cycle, the team estimated single-step breeding values for blight
resistance in 4,219 inoculated trees, about 700 of them not yet genotyped, and root rot breeding
values for 1,307 trees.[@4]

They then simulated crosses among parents with above-average resistance (an index above 70) and
height growth (above the 70th percentile), followed by genomic selection of the top 20% of
offspring. Across three simulation replicates of 30 crosses each, average blight resistance rose
from the current population mean of 22 to 65 to 68, and height increased by 1.15 to 1.17
times.[@4] To limit inbreeding, the simulation skipped pairs of closely related parents
(co-ancestry above 0.0625), and it kept only offspring with more than 70% American ancestry.[@4]

## A second target: Phytophthora root rot

*Phytophthora cinnamomi* is a soil-borne water mould (an oomycete, not a true fungus) that rots
chestnut roots. It arrived before the blight. It is limited to poorly drained soils and warmer
climates of the southeastern United States, but it is predicted to spread north as winters warm.
No root rot resistance has been found in American chestnut, so Chinese chestnut is the main
source.[@4]

Earlier work showed that the two TACF lineages differ. The most resistant 5% of 'Graves' BC3F3
families survived inoculation at rates of 75% to 100%, while 'Clapper' descendants had only low to
intermediate resistance. Root rot survival was not genetically correlated with blight canker
severity, which suggested the two resistances are controlled by different genes.[@5] A QTL study
of 957 hybrid plants from 'Mahogany' and 'Nanking' crosses found 17 QTLs on four linkage groups,
including two consistent large- and medium-effect QTLs on one of them.[@6]

The 2026 study genotyped 484 hybrid mothers whose root rot resistance was measured by inoculating
their offspring. Key results:[@4]

- Survival was highly heritable (h² = 0.62 ± 0.08).
- 36 mothers with more than 70% American ancestry had root rot breeding values above 50, on a
  0 (American) to 100 (Chinese) scale. The hybrids had gained substantial root rot resistance even
  though they had only been selected for blight resistance.
- A large-effect locus on chromosome 5 raised survival by about 16% in 'Graves' descendants.
- GWAS found three QTLs that together explained 21% of the variation in survival and 34% of the
  heritable variation.

Selecting for both diseases at once costs some blight gain. Simulated crosses among parents above
60 for blight, above 40 for root rot, and above the 70th percentile for height predicted
population means of 60 to 65 for blight resistance, 46 to 49 for root rot resistance, and
1.20 to 1.21 times the height.[@4]

## Keeping diversity

Selection narrows genetic diversity, and restoration trees will need to grow across a range that
once ran from Maine to Mississippi.[@4] Genome-environment analysis of 384 wild trees divided the range into three seed zones and
estimated that 21 to 29 trees per zone would capture most adaptive diversity.[@7] TACF is
crossing hybrids within three wild subpopulations and aims to include 20 to 50 wild American
parents in each, to capture more than 95% of climate-adaptive variation.[@4]
