your mission is to save the American Chestnut.  We're going to build a website with intro to the chestnut, genetics (basic), genetics (advanced, chestnut specific).  Then we are going to build scientific analysis of genomic data (find existing sources for raw data here).  Use python on the backend and react on the frontend for any websites.  I'm an expert in pandas, use that whereever it makes sense for data science and the backend api stuff

develop SW like staff engineer and commit regularly

## Quick-reference sheets

`docs/reference/` holds four 2–3 page PDFs (beginner, intermediate, advanced, professional), each building on the last. They teach the life-science knowledge this project needs, tied to our own code and results. When we learn something worth knowing (a new method, a data trap, a lesson), add it to the matching sheet in `docs/reference/sheets/*.tex`.

- Build: `make refs` (or `python3 docs/reference/build.py 2` for one sheet). Needs `lualatex`; the script uses only the Python standard library.
- Live numbers come from `analysis/results/*.json` as LaTeX macros (`\numHtwo`, ...), so run `make analyses` first if the results changed.
- The build fails if a sheet goes over 3 pages. Commit the regenerated PDFs in `docs/reference/pdf/`.
