---
title: The fungus and its viruses
summary: The genome of the chestnut blight fungus, the self-recognition system that limits how viruses spread between strains, and why virus-based biocontrol worked in Europe but not in American forests.
order: 7
references:
  - text: "Crouch, J. A., Dawe, A., Aerts, A., Barry, K., Churchill, A. C. L., Grimwood, J., Hillman, B. I., Milgroom, M. G., Pangilinan, J., Smith, M., Salamov, A., Schmutz, J., Yadav, J. S., Grigoriev, I. V., & Nuss, D. L. (2020). Genome sequence of the chestnut blight fungus Cryphonectria parasitica EP155: A fundamental resource for an archetypical invasive plant pathogen. Phytopathology, 110(6), 1180–1188."
    url: https://doi.org/10.1094/PHYTO-12-19-0478-A
  - text: "NCBI Datasets. Cryphonectria parasitica EP155, assembly v2.0 (GCF_011745365.1)."
    url: https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_011745365.1/
  - text: "Rigling, D., & Prospero, S. (2018). Cryphonectria parasitica, the causal agent of chestnut blight: invasion history, population biology and disease control. Molecular Plant Pathology, 19(1), 7–20."
    url: https://doi.org/10.1111/mpp.12542
  - text: "Choi, G. H., Dawe, A. L., Churbanov, A., Smith, M. L., Milgroom, M. G., & Nuss, D. L. (2012). Molecular characterization of vegetative incompatibility genes that restrict hypovirus transmission in the chestnut blight fungus Cryphonectria parasitica. Genetics, 190(1), 113–127."
    url: https://doi.org/10.1534/genetics.111.133983
  - text: "Nuss, D. L. (1992). Biological control of chestnut blight: an example of virus-mediated attenuation of fungal pathogenesis. Microbiological Reviews, 56(4), 561–576."
    url: https://doi.org/10.1128/mr.56.4.561-576.1992
  - text: "Westbrook, J. W., Malukiewicz, J., Zhang, Q., ... Holliday, J. A., & Lovell, J. T. (2026). Genomic approaches to accelerate American chestnut restoration. Science, 391, 730–735."
    url: https://doi.org/10.1126/science.adw3225
---
Every approach in this track so far changes the tree. There is another side to the problem: the
fungus. Its genome has been sequenced, and its biology includes a weakness, a family of viruses
that make it far less harmful. Understanding why those viruses have not saved the American
chestnut is part of understanding the whole problem.

## The pathogen in brief

*Cryphonectria parasitica* is an ascomycete fungus, in the same broad group as many yeasts and
moulds. It is native to East Asia, where it has been reported in China, Japan and Korea. After it
was found in New York City in 1904, it spread across the American chestnut's range at more than
30 km per year. Population genetic studies show that the North American population came mainly
from Japan, especially the island of Honshu, with later introductions from other parts of Asia.[@3]

The fungus can reproduce two ways. It makes asexual spores (*conidia*), mostly splashed short
distances by rain but sometimes carried farther by birds, insects or mites, and sexual spores
(*ascospores*), which are carried by wind.
Mating is controlled by a single mating-type locus.[@3]

## The genome

The reference strain is EP155, a widely used laboratory isolate. Its genome was sequenced by the
US Department of Energy Joint Genome Institute and formally published in 2020.[@1]

| Measure | EP155 v2.0 |
|---|---|
| Assembly size | 43.8 Mb in 26 scaffolds |
| Scaffold N50 | about 4 to 5 Mb |
| Predicted chromosomes | 8 |
| Gene models | 11,609 |
| Genes resembling known proteins | 85% |

The genome is about one-sixteenth the size of a chestnut genome.[@1,2] (The paper reports a
scaffold N50 of 4.0 Mb; NCBI's statistics for the current assembly give 5.1 Mb.)[@1,2] The authors
note that it has already led to a better understanding of the fungus's self-recognition system,
described below, with implications for biological control.[@1]

## Hypovirulence: a virus that weakens the fungus

In the 1950s, Italian foresters noticed chestnut stands that had been heavily infected with blight
beginning to recover. The cause turned out to be a transmissible weakness in the fungus itself,
now called *hypovirulence* (reduced virulence). The French researcher Grente recognised its
potential for biological control in 1965.[@3]

Hypovirulence is caused by viruses in the family *Hypoviridae*. They are RNA viruses that live in
the fungus's cytoplasm. They have no protein coat and are associated with membrane vesicles
made by the fungus.[@3] The best-studied, Cryphonectria
hypovirus 1 (CHV-1), reduces the fungus's growth in bark and its ability to make spores.
Infected cankers often stay superficial, and the tree can callus over them.[@3,5]

Research on CHV-1 also became a model system in molecular biology. By 1992, researchers had built
an infectious DNA copy of a hypovirus genome, making it possible to engineer hypovirulent strains
and to study how the virus changes the expression of fungal genes.[@5]

## Vegetative incompatibility: the fungus's self-recognition

Hypoviruses travel inside the fungus's asexual spores, though not its sexual ones. To move into a
different fungal individual, they need the threads (*hyphae*) of the two to fuse and share
cytoplasm. Whether that
fusion is allowed depends on a self-recognition system called *vegetative incompatibility*.[@3]

Six unlinked *vic* loci are known, each with two alleles. That gives 2⁶ = 64 possible combinations,
called vegetative compatibility (vc) types. Two strains are compatible only if they match at all
six loci. When incompatible strains meet, the cells at the contact zone undergo programmed cell
death, which blocks the virus.[@3] Virus transmission falls as the number of mismatched *vic* loci
rises, and five of the six loci affect it.[@3]

The genome made it possible to identify the genes behind this system. In 2012, Choi and colleagues
used comparative genomics to find seven candidate genes associated with four *vic* loci. When they
disrupted these genes in one of two mismatched strains, the virus passed between them more
easily.[@4] The molecular identities of all six loci have since been described.[@3] Researchers
have also engineered "super donor" strains with several *vic* genes disrupted, which can pass the
virus to strains that differ at three or more *vic* loci. In principle, such strains could carry
hypoviruses into fungal populations that are otherwise too diverse.[@3]

## Why it worked in Europe

Hypovirulence is now present in many chestnut-growing regions of Europe, either spreading naturally
or after deliberate treatments.[@3] Three things helped:

- **Low vc diversity.** Many European populations of the fungus, especially newly founded ones,
  have relatively few vc types, so the virus can spread between strains more easily.[@3]
- **A tolerant host.** European chestnut is susceptible, but its cankers expand slowly enough to
  give the virus time to infect them.[@3]
- **A widespread virus subtype.** One subtype of CHV-1, common in Italy, Switzerland and parts of
  southeastern Europe, is associated with high natural levels of hypovirulence.[@3]

## Why it has not worked in American forests

In eastern North America, biological control with released hypovirulent strains "has failed almost
completely". The main reasons given are the high diversity of vc types in American fungal
populations, which blocks the virus's spread, and the extreme susceptibility of American chestnut:
trees are often killed before a released virus can reach the canker.[@3]

CHV-1 itself does not occur naturally in North America, except at a few sites where it has been
released.[@3] Natural hypovirulence is seen only in some chestnut stands in Michigan and Ontario,
outside the tree's natural range, where strains carrying a different virus, CHV-3, have been
found.[@3]

Hypovirulence still has local value. At one Virginia site in the 2026 study, the introduction of
hypovirulent strains had reduced blight severity enough that pure American chestnuts there grew
taller than backcross hybrids or Chinese chestnuts.[@6] The study used that site to show what
blight-free growth looks like. The long-term answer still has to come mostly from the tree.

## How the pieces fit

The fungus genome supports work on both sides of the problem. On the pathogen side, it supports
work on vc types, engineered donor strains and the virus. On the host side, oxalic acid, which the
fungus secretes at the edge of its advance, is the target of the OxO transgene, and the chemicals
in Chinese chestnut bark that slow the fungus in the lab are candidates for breeding or
engineering.[@3,6]

The approaches are not alternatives. By the logic that explains Europe's success, a partly
resistant tree whose cankers grow slowly should give a hypovirus more time to work.[@3] The most likely path to restoration combines
better trees with whatever help the fungus's own biology can offer.
