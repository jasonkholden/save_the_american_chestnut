---
title: The chestnut genomes
summary: What the reference genomes of American and Chinese chestnut contain, how they were built, and what they make possible.
order: 1
references:
  - text: "Westbrook, J. W., Malukiewicz, J., Zhang, Q., ... Holliday, J. A., & Lovell, J. T. (2026). Genomic approaches to accelerate American chestnut restoration. Science, 391, 730–735."
    url: https://doi.org/10.1126/science.adw3225
  - text: "NCBI Datasets. Castanea dentata 'Ellis', assembly Cdentata v1.0 (GCA_047496805.1)."
    url: https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047496805.1/
  - text: "NCBI Datasets. Castanea mollissima 'Mahogany' HAP1 v1.0 (GCA_053895485.1)."
    url: https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053895485.1/
  - text: "NCBI Datasets. Castanea mollissima 'Nanking' HAP1 v1.0 (GCA_053895295.1)."
    url: https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053895295.1/
  - text: "Staton, M., Addo-Quaye, C., Cannon, N., ... Carlson, J. E. (2020). A reference genome assembly and adaptive trait analysis of Castanea mollissima 'Vanuxem,' a source of resistance to chestnut blight in restoration breeding. Tree Genetics & Genomes, 16, 57."
    url: https://doi.org/10.1007/s11295-020-01454-y
  - text: "NCBI Datasets. Castanea mollissima 'Vanuxem', assembly ASM76360v2 (GCA_000763605.2)."
    url: https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000763605.2/
  - text: "Wang, J., Tian, S., Sun, X., ... (2020). Construction of pseudomolecules for the Chinese chestnut (Castanea mollissima) genome. G3: Genes|Genomes|Genetics, 10, 3565–3574."
    url: https://doi.org/10.1534/g3.120.401532
  - text: "Xing, Y., Liu, Y., Zhang, Q., ... Qin, L. (2019). Hybrid de novo genome assembly of Chinese chestnut (Castanea mollissima). GigaScience, 8(9), giz112."
    url: https://doi.org/10.1093/gigascience/giz112
  - text: "Shirasawa, K., Nishio, S., Terakami, S., Botta, R., Marinoni, D. T., & Isobe, S. (2021). Chromosome-level genome assembly of Japanese chestnut (Castanea crenata Sieb. et Zucc.) reveals conserved chromosomal segments in woody rosids. DNA Research, 28(5), dsab016."
    url: https://doi.org/10.1093/dnares/dsab016
  - text: "Bianco, L., Fontana, P., Marchesini, A., ... Palmieri, L. (2024). The de novo, chromosome-level genome assembly of the sweet chestnut (Castanea sativa Mill.) Cv. Marrone Di Chiusa Pesio. BMC Genomic Data, 25, 64."
    url: https://doi.org/10.1186/s12863-024-01245-7
  - text: "Rigling, D., & Prospero, S. (2018). Cryphonectria parasitica, the causal agent of chestnut blight: invasion history, population biology and disease control. Molecular Plant Pathology, 19(1), 7–20."
    url: https://doi.org/10.1111/mpp.12542
  - text: "Sandercock, A. M., Westbrook, J. W., Zhang, Q., ... Holliday, J. A. (2022). Frozen in time: Rangewide genomic diversity, structure, and demographic history of relict American chestnut populations. Molecular Ecology, 31(18), 4640–4655."
    url: https://doi.org/10.1111/mec.16629
  - text: "Sandercock, A. M., Westbrook, J. W., Zhang, Q., & Holliday, J. A. (2024). A genome-guided strategy for climate resilience in American chestnut restoration populations. Proceedings of the National Academy of Sciences, 121, e2403505121."
    url: https://doi.org/10.1073/pnas.2403505121
---
A genome is the full DNA sequence of an organism. A *reference genome* is one carefully
assembled copy that researchers use as a shared map: they line up new DNA reads against it to
find where genes sit and where individual trees differ. Until recently the American chestnut had
no good one. That gap has now closed, and most of the work described in this track depends on it.

## The genus and its chromosomes

Chestnuts belong to the genus *Castanea* in the beech and oak family, the Fagaceae. The genus
includes the American chestnut (*C. dentata*), the Chinese chestnut (*C. mollissima*), the
Japanese chestnut (*C. crenata*), the European chestnut (*C. sativa*) and the North American
chinquapins such as *C. pumila*. All of them can be infected by the blight fungus, but they
differ widely in how much damage it does.[@11]

Chestnut genomes are organised into 12 chromosomes. Each tree carries two copies of each, one
from each parent, so a body cell holds 24 chromosomes (written 2n = 24). Assemblies of every
species sequenced so far place almost all of their sequence on these 12 chromosomes, and they
come out at roughly 690 to 790 million base pairs (Mb) per copy.[@1,7,8,9,10] For comparison,
the human genome is about four times larger.

The species are also built alike. When the American and Chinese reference genomes were aligned,
about 662 Mb, or 94.7% of the American genome, lined up in the same order in both
(*collinearity*). The two copies of the Chinese 'Nanking' tree differed by only one 110,000-base
inversion.[@1] That similarity matters: a gene found on chromosome 4 in one species can usually
be found in the same place in another.

## The American chestnut reference: 'Ellis-1'

The current public reference for *C. dentata* comes from a wild-type tree from New York called
'Ellis-1'. It was chosen for a specific reason: it is the tree whose tissue was genetically
engineered to create the transgenic line 'Darling 54' (see the chapter on transgenic OxO). Having
its genome makes it possible to see exactly where the transgene landed.[@1]

The team sequenced Ellis-1 with PacBio long reads at about 119-fold coverage (each base read
about 119 times on average), joined the pieces into chromosomes using Hi-C data (a method that
captures which parts of the DNA sit near each other inside the nucleus), and corrected errors with
short Illumina reads.[@1] The result, released in NCBI as assembly GCA_047496805.1, has these
properties:[@2]

| Measure | Ellis-1 (Cdentata v1.0) |
|---|---|
| Total length | 703.4 Mb |
| Level | 12 chromosomes |
| Contig N50 | 12.8 Mb |
| Scaffold N50 | 59.2 Mb |
| Protein-coding genes (annotated) | 31,254 |

*N50* is a measure of how unbroken an assembly is. A contig N50 of 12.8 Mb means half the genome
sits in continuous stretches of sequence at least 12.8 million bases long. Earlier Chinese chestnut
assemblies had contig N50 values of 0.1 to 1 Mb.[@6,8]

Gene names in this annotation take the form `Caden.04G062600`, where `04` is the chromosome. The
genes were found using matches to known proteins from other plants, computer gene prediction, and
RNA sequencing from flowers, catkins, leaves, bark, and stems that had been wounded or infected
with the blight fungus.[@1]

## The Chinese chestnut genomes

Chinese chestnut is the main source of blight resistance in breeding, so its genome is the other
half of the comparison. Several assemblies now exist.

| Tree | Published | Assembly size | Notes |
|---|---|---|---|
| 'Vanuxem' | Staton et al. 2020[@5] | 725 Mb[@6] | A resistance source used in restoration breeding; scaffold-level in NCBI, scaffold N50 about 0.1 Mb |
| N11-1 | Wang et al. 2020[@7] | 689 Mb | 99.75% of sequence anchored to 12 chromosomes; 33,638 genes |
| HBY-2 (wild) | Xing et al. 2019[@8] | 786 Mb | Contig N50 944 kb; 36,479 genes |
| 'Mahogany' | Westbrook et al. 2026[@1] | 720 / 708 Mb[@3] | Two haplotypes, chromosome-level |
| 'Nanking' | Westbrook et al. 2026[@1] | 718 / 707 Mb[@4] | Two haplotypes, chromosome-level |

'Mahogany' and 'Nanking' are especially useful because they are founder trees that contributed
resistance to The American Chestnut Foundation's (TACF) breeding program. The new assemblies of
these two trees have contig N50 values around 50 Mb.[@1,3,4] Across all five new assemblies
(Ellis-1 plus two copies each of Mahogany and Nanking), base-level accuracy was Q48 to Q58, meaning
roughly one error per 60,000 to 600,000 bases, and 97.7% to 98.3% of a standard set of conserved
plant genes (BUSCO) were complete.[@1]

Chromosome-level genomes also exist for Japanese chestnut (683.8 Mb anchored to chromosomes) and
European chestnut.[@9,10]

## What "haplotype-resolved" means

A diploid tree has two versions of each chromosome, one from its mother and one from its father.
Each version is a *haplotype*. Older methods mixed the two into a single consensus sequence, which
blurs differences between them. A haplotype-resolved assembly keeps them apart.[@1]

For Mahogany and Nanking, the team used PacBio HiFi reads, which are both long and accurate, so
they could build each haplotype separately. Ellis-1 was sequenced with an older long-read
technology, so it was assembled as a single combined haplotype.[@1] Haplotype-resolved Ellis
assemblies have been listed on JGI's Phytozome portal, but at the time of writing they carry a
restricted, pre-publication data policy.

This matters for resistance research. A resistance allele may sit on only one of a Chinese tree's
two chromosome copies. With both haplotypes assembled, researchers can see which version a
backcross tree inherited.

## What the genomes make possible

**Gene family comparisons.** Sorting genes from all five assemblies into families (*orthogroups*)
showed that 90.7% of genes fall in families shared by every genome. The families still differ in
size: 1,401 gene families had more copies in all four Chinese haplotypes than in the American
genome. Some of these expanded families are linked to blight defence, as the chapter on how
Chinese chestnut fights the blight explains.[@1]

**Tracking ancestry in hybrids.** Breeders cross Chinese and American trees, then backcross to
American trees. With reference genomes and about 93,000 genetic markers, researchers can tell for
each stretch of a hybrid's chromosomes whether it came from the Chinese or American side.[@1] That
is the basis for the mapping and selection methods in the next chapters.

**Locating the transgene.** The Ellis-1 genome showed that in Darling 54 the transgene is inserted
inside a single-copy chestnut gene, `Caden.04G062600`, on chromosome 4.[@1]

**Wild diversity.** Whole-genome resequencing of 384 wild American chestnuts showed three main genetic populations, northeast, central and southwest, with the
highest diversity in the southwest.[@12] Pairing those data with climate records divided the range
into three seed zones and estimated that 21 to 29 trees per zone would need to be conserved to keep
most of the climate-adaptive variation.[@13] Restoration populations need that diversity as well
as resistance.

One practical caution: some earlier datasets, such as the 2020 genomic selection data, were aligned
to a pre-release American chestnut assembly. Positions from different genome versions are not
interchangeable, so coordinates need to be converted before results are compared.
