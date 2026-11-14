# Lessons

_(Patterns learned from corrections; reviewed at session start.)_

- **Ports are 3009 (web) and 8009 (API).** Don't use framework defaults (5173/8000). Port 8000 is
  taken by a Docker container on this machine, so `localhost:8000` silently reached the wrong
  service. Before starting a server, check the port with `lsof -iTCP:<port> -sTCP:LISTEN`.
- **macOS filenames are case-insensitive.** Never create two files whose names differ only in
  case (e.g. `GhostForest.tsx` and `ghostForest.ts`).
- **Check the numbers in visualizations.** The legend "each mark is about 10M trees" has to multiply out
  to the headline (4 billion means 400 marks).
- Prefer **pandas** for data science and API data handling (owner is a pandas expert).
- **Every analysis page links to its code and says how to rerun it.** Pass `source=__file__` and
  `inputs=[...]` to `write_result`; the site renders "Run it yourself" from the `reproduce` block,
  and `backend/tests/test_source.py` fails if a result has no reproduce block or a dead code link.
- **Commit after each completed unit of work** (owner's instruction in CLAUDE.md).
- **Verify joins before trusting a summary.** The authors' 10 dpi table had '.v1.1.1' gene IDs, so
  the join silently matched 0 genes, and a finding claimed "all four comparisons" from two. Report
  the count actually compared, and raise an error when a comparison comes back empty.
- **Installing packages can change other dependencies.** pydeseq2 downgraded pandas 3.1 → 2.3, which
  exposed object-dtype columns. After any dependency change, rerun all analyses and diff the results.
