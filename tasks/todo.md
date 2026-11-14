# American Chestnut Project — Plan

Mission: help save the American chestnut (*Castanea dentata*) by teaching people about it and
doing reproducible analysis of public genomic data.

Stack: **Python backend** (FastAPI) · **React frontend** (Vite + TypeScript) · analysis in Python
(pandas, Biopython, pysam/cyvcf2, scikit-allel) with Snakemake for pipelines.

---

## Phase 0 — Foundation
- [x] Repo layout:
  ```
  backend/     FastAPI app (content API + analysis results API)
  frontend/    React app (Vite, TS, React Router)
  content/     Educational pages as MDX/Markdown (kept apart from code so it's easy to edit)
  analysis/    Pipelines, notebooks, scripts (Snakemake + Python)
  data/        gitignored: raw downloads + processed outputs (manifest is committed)
  tasks/       todo.md, lessons.md
  ```
- [x] Tooling: venv + pip (uv not installed), pytest + ruff, vitest + oxlint, Makefile. *(pre-commit, CI still to do)*
- [ ] ~~Tooling: `uv` for Python, `npm` for frontend, ruff + pytest, eslint + vitest, pre-commit~~
- [ ] `docker-compose` (or a Makefile) for local dev; a GitHub Actions CI skeleton
- [ ] First commit on `main` (the repo currently sits on an empty `master` branch)

## Phase 1 — Website skeleton (thin slice through every layer)
- [x] FastAPI: `/api/health`, `/api/pages/{slug}` (serves content/ Markdown), `/api/datasets`
- [x] React: layout, nav, Markdown/MDX renderer, pages for the 3 learning tracks + an "Analysis" section
- [x] Visual design pass (chestnut-forest palette, readable long-form typography, mobile-friendly)
- [x] Verify: backend tests, frontend tests, run in a browser and check with Playwright

## Phase 2 — Content: Intro to the American Chestnut
- [x] Ecology and history: about 4 billion trees, about 25% of eastern hardwoods, uses for people and wildlife
- [x] The blight: *Cryphonectria parasitica*, arrived around 1904 (Bronx Zoo), how it kills (girdling cankers, oxalic acid)
- [x] Why it isn't extinct: root collars resprout, but the sprouts get reinfected
- [x] Restoration strategies at a glance: backcross breeding, transgenics (OxO / Darling lines),
      biocontrol (hypovirulence), conservation of surviving trees
- [x] How readers can help (TACF chapters, reporting surviving trees, citizen science)

## Phase 3 — Content: Basic Genetics
- [x] DNA → genes → proteins; genotype and phenotype
- [x] Mendelian inheritance; dominance; polygenic traits (why blight resistance is *not* one gene)
- [x] Backcross widget (`{{widget:backcross}}`): Haldane meiosis simulation on the real genetic map
- [x] Hybridization and backcrossing, explained interactively (a widget showing the % American genome by generation)
- [x] Genetic diversity and why it matters for a restored population
- [ ] Quizzes or check-your-understanding boxes (optional)

## Phase 4 — Content: Advanced, Chestnut-Specific Genetics
- [x] *Castanea* genomes: American, Chinese, and European chestnut; genome size and ploidy (2n=24)
- [x] Blight resistance QTLs (Cbr1–Cbr3 and others) and the move to polygenic/genomic selection
- [x] TACF backcross program (BC3F3) results and the shift to genomic prediction
- [x] Transgenic OxO (wheat oxalate oxidase): Darling 58, the Darling 54 mix-up (2023), regulatory status
- [ ] *Phytophthora cinnamomi* (root rot) resistance; climate and range considerations
- [x] Citations to primary literature for every claim (verify each before publishing)

## Phase 5 — Data source discovery ✅ (see `data/MANIFEST.md`)
> Key correction: the *C. dentata* reference is **Ellis-1, Cdentata v1.0** (NCBI GCA_047496805.1),
> published by Westbrook…Lovell, *Science* 2026, doi:10.1126/science.adw3225 (spot-checked via Crossref and NCBI).
> Its Dryad dataset (doi:10.5061/dryad.4xgxd25mj, CC0, 292 MB) is the best place to start.
> hardwoodgenomics.org is offline; there is no public Darling 54/58 sequence data; prefer NCBI over login-gated JGI.
Find each candidate, confirm it, and record URL, license, size, and format in `data/MANIFEST.md`:
- [ ] *C. dentata* reference genome (Ellis 1 / Sandercock et al.), JGI Phytozome
- [ ] *C. mollissima* reference genome(s), Phytozome / Hardwood Genomics Project / NCBI
- [ ] *C. sativa*, *C. crenata* genomes (for comparative work)
- [ ] Population resequencing / GBS data (NCBI SRA BioProjects; TACF / SUNY-ESF / Virginia Tech)
- [ ] RNA-seq from blight inoculation experiments (resistant vs susceptible, time series)
- [ ] *Cryphonectria parasitica* genome (JGI MycoCosm)
- [ ] Phenotype data for resistance (canker ratings), if public
- [ ] Hardwood Genomics Project (hardwoodgenomics.org) catalog
- Output: a ranked list of datasets ordered by how feasible they are (size, access, tractable on a laptop)

## Phase 6 — Genomic analysis (start small, then grow)
Revised order based on the Phase 5 findings (all pandas-first):
- [x] 1. **Phenotype × ancestry exploration**: done as `resistance-tradeoff` (SIData28 breeding values vs ancestry): canker and blight phenotypes for about 5,500 trees (Dryad, ~3 MB)
- [ ] 2. **QTL interval × gene model table**: blocked on gene function annotation (NCBI Ellis annotation is all 'hypothetical protein'; installing DIAMOND via brew was denied; ask the owner): QTL/GWAS intervals (Dryad SIData26) joined to Ellis gene annotations (NCBI)
- [x] 3. **Reproduce resistant vs susceptible differential expression**: done as `blight-response` (PyDESeq2; r = 0.95–0.99 vs authors) from the Dryad count matrices (pydeseq2)
- [x] 4. **Genomic prediction**: done as `genomic-prediction` (h² 0.41; CV r 0.56 random / 0.51 by family; r 0.97 vs published): re-run GBLUP on the 93k-SNP × 5k-tree VCF (105 MB)
- [x] 5. Climate-adaptation SNPs (Zenodo 10676843): done as `climate-snps` (PCA, strip plot by state). Done early because Zenodo allows scripted downloads.
- [ ] Later: raw-read reanalysis; later, raw-read reanalysis (TB-scale, AWS)
- Caution: Westbrook 2020 uses pre-release v0.5 coordinates, which don't match Ellis v1.0.

Original ideas (still valid, lower priority):
- [x] A. **Genome stats dashboard**: done as `genome-assemblies` (13 assemblies, NCBI metadata, chromosome dot plot): assembly stats, gene counts, GC content, chromosome ideograms (American vs Chinese)
- [ ] B. **Comparative genomics**: synteny between American and Chinese chestnut, gene family
      expansions (NLR / disease-resistance genes) using existing annotations
- [ ] C. **Resistance QTL region explorer**: genes inside published QTL intervals, with GO/function annotation
- [ ] D. **RNA-seq differential expression**: resistant vs susceptible response to blight (salmon + DESeq2/pydeseq2)
- [ ] E. **Population genetics**: diversity, structure (PCA/ADMIXTURE), and ancestry along backcross lines
      (scikit-allel; this needs VCF access, so it may run on a cloud instance)
- [ ] Each analysis is a reproducible Snakemake rule. Results are exported as JSON/Parquet and served by the API
- [ ] Interactive viz on the site (genome browser via JBrowse 2 or igv.js; charts via a chart lib)

## Phase 7 — Deploy
- [ ] Hosting decision (static frontend + small API; AWS needs confirmation per global rules)
- [ ] Domain, HTTPS, basic analytics

---

## Decisions (2026-11-13)
1. **Audience**: the website is for the general public first. The project's deeper purpose is real
   computational research, and the owner (a software engineer) contributes on the computational side.
   So the analysis code must be research-grade: reproducible, tested, documented.
2. **Compute**: local first. Move to AWS when ready (confirm every AWS operation).
3. **Hosting**: AWS, later.
4. **Authorship**: Claude writes all content and code. Every scientific claim needs a citation.

## Review

### 2026-11-13 (evening): content complete
- 17 chapters: intro 4, basics 6, advanced 7. Written by subagents with every DOI checked on
  Crossref; I reviewed the transgenic chapter in full and spot-checked the rest.
- `backend/tests/test_content_integrity.py` checks that every [@N] resolves, every reference is
  cited, and widgets are known.
- Darling 54 was deregulated by APHIS on 2026-08-28 (FR 2026-17596, verified). EPA review is pending.
- tacf.org returns 403 to automated requests, so TACF pages aren't cited directly.

### 2026-11-13 (later): first analyses
- `analysis/` package (pandas): cached fetchers (`data/raw/`), JSON results in `analysis/results/`,
  served at `/api/analyses`. Run with `make analyses`.
- ~~**Blocker: Dryad**~~ Resolved: the owner downloaded the zip; `dryad.py` extracts it, rejecting unsafe paths, or uses DRYAD_TOKEN.
- (was) Dryad (Westbrook 2026 data). Scripted downloads return 401/403 without an API token.
  Need the owner to choose: a Dryad API token, or a manual browser download into
  `data/raw/dryad_4xgxd25mj/`.
- The analysis pipeline uses plain Python modules, not Snakemake. That's simpler at this scale;
  revisit when raw-read steps arrive.
- Charts: palette validated with the dataviz validator (light and dark, all pairs); the dark set
  is in the CVD warn band, so shapes are added as a second cue.

### 2026-11-13: Phases 0–1 done, Phase 2 started
- Ports: web **3009**, API **8009** (Vite proxies `/api`). Port 8000 is taken by a local Docker container.
- Backend: content API reads `content/<track>/*.md` (YAML frontmatter). Slugs are checked against a
  regex, which blocks path traversal. 10 pytest tests.
- Frontend: Home page with the "ghost forest" hero (400 marks × about 10M trees, blight spreading NE→SW,
  1904–1950; respects reduced motion), track pages, article pages with `[@N]` citations linked to one
  Sources list, research and datasets page. 10 vitest tests. Checked in Playwright at desktop, mobile
  and dark mode: no horizontal scroll, no console errors.
- Content: 2 cited intro chapters (the tree, the blight).
- Not yet: pre-commit, CI, first git commit (waiting for the go-ahead).
