# Quick-reference sheets

Four PDFs, each building on the one before:

| Sheet | Covers |
|---|---|
| `pdf/1-beginner.pdf` | DNA, genes, inheritance, hybrids and backcrosses, the species involved |
| `pdf/2-intermediate.pdf` | Sequencing, reference genomes, coordinates, file formats, genotyping, RNA-seq, databases, pandas recipes |
| `pdf/3-advanced.pdf` | Population and quantitative genetics, GBLUP, QTL/GWAS, differential expression, comparative genomics, statistical traps |
| `pdf/4-professional.pdf` | Reproducibility, data rights, study design, reading papers, scaling to the cloud, the restoration landscape, regulation |

## Rebuild

```sh
make refs                          # all four
python3 docs/reference/build.py 3  # just sheet 3
```

Needs `lualatex` (TeX Live, even the "basic" scheme) and the macOS fonts Charter, Avenir Next
Condensed and Menlo. The build script uses only the Python standard library.

## Edit

- Content: `sheets/<n>-<level>.tex`. Each sheet is two columns of sections, lists, tables and boxes.
- Shared look: `chestnutref.sty`. Colours, fonts, header and footer, and these helpers:

  | Helper | Use |
  |---|---|
  | `\section{..}`, `\subsection{..}` | Headings in the level colour |
  | `itemize`, `enumerate` | Compact lists |
  | `\begin{reftable}{lL} \hd{A} & \hd{B} \\ \midrule ... \end{reftable}` | Striped full-width table (`L` = wrapping column) |
  | `\begin{inproject}`, `\begin{watchout}`, `\begin{keybox}{Title}` | Tinted call-out boxes |
  | `\begin{code} ... \end{code}` | Code listing |
  | `\term{..}`, `\file{..}`, `\spp{..}` | Defined term, file or path, species name |

- Live numbers: `build.py` writes `generated/numbers.tex` from `analysis/results/*.json`, so the
  sheets quote current results (e.g. `\numHtwo` for GBLUP heritability). Add a macro there when a
  sheet needs a new figure, and rerun `make analyses` then `make refs` after analyses change.
- Page budget: the build fails if a sheet goes over 3 pages.
