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
