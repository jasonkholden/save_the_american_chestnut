# American Chestnut

Teaching the public about the American chestnut (*Castanea dentata*), and running reproducible
computational analyses of public chestnut genomic data to support its restoration.

| Folder      | What's in it                                                        |
|-------------|----------------------------------------------------------------------|
| `content/`  | Educational chapters as Markdown with YAML frontmatter, one folder per track |
| `backend/`  | FastAPI service that serves content and analysis results (port 8009) |
| `frontend/` | React + Vite site (port 3009)                                        |
| `analysis/` | Genomic analysis pipelines (pandas, Snakemake)                       |
| `data/`     | Downloaded data (gitignored) and `MANIFEST.md`, the catalog of sources |
| `tasks/`    | Project plan and lessons learned                                     |

## Run it

```sh
make setup        # once
make api          # terminal 1
make web          # terminal 2, then open http://localhost:3009
make test lint
```

## Writing content

Each chapter is `content/<track>/<slug>.md`:

```markdown
---
title: The blight
summary: One sentence shown in chapter lists.
order: 2
references:
  - text: "Author (Year). Title. Journal."
    url: https://doi.org/...
---
A claim that needs a source.[@1] A claim backed by two.[@1,2]
```

`[@N]` points to the Nth entry in `references`. Every factual claim should carry one.

## License

| Part | License |
|---|---|
| Code (`backend/`, `frontend/`, `analysis/` code, build scripts) | [MIT](LICENSE) |
| Content (`content/`, `docs/`, `analysis/results/`) | [CC BY 4.0](LICENSE-content) |

Third-party datasets keep their original licenses (see `LICENSE-content` and `data/MANIFEST.md`).
They are downloaded into `data/raw/` and are not redistributed with this repository.
