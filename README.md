# LLM4Psychology

A personal study space, open handbook, blog, and living literature database on using Large Language Models (LLMs) and Multimodal LLMs (MLLMs) in psychology research — spanning methods, tools, cognitive modeling, and domain applications, with a special spotlight on **language and vision**.

Maintained by **Zer0W1nd(Lin-Feng Jiang)**.

## Architecture

The project is built as a **Quarto** website backed by **Python (`uv`)** and structured into three complementary layers so that study notes accumulate into a coherent knowledge base rather than isolated posts:

1. **Study Handbook (`handbook/`)** — An evergreen, sidebar-organized curriculum covering Foundations, Methods & Tooling, and Research Domains. Distilled insights from papers, tutorials, and experiments flow back here.
2. **Blog (`blog/`)** — Flexible essays, paper dissections, methodological critiques, and executable Python (`.qmd`) tutorials. Thematic series will emerge organically as the archive grows.
3. **Living Literature Database (`bibliography/` + `literature/`)** — A single source of truth splitting bibliographic metadata (Zotero Better BibTeX `references.bib` + temporary `inbox.bib`) from structured reading annotations (`papers.yaml`), rendered into a filterable Quarto listing.

## Repository Layout

```text
LLM4psychology/
├── _quarto.yml          # Quarto site configuration, sidebar, themes, bibliography
├── pyproject.toml       # Python environment managed with uv
├── AGENTS.md            # Collaboration conventions, writing style, and workflows
├── index.qmd            # Site landing page and study roadmap
├── handbook/            # Evergreen structured study handbook
├── blog/                # Blog index and post bundles (YYYY-MM-DD-<slug>/index.qmd)
├── literature/          # Generated filterable literature database views
├── resources/           # Curated tools, datasets, benchmarks, and learning links
├── bibliography/        # Single source of truth: references.bib, inbox.bib, papers.yaml
├── labs/                # Standalone reproducible Python experiments (and occasional R scripts)
├── drafts/              # Work-in-progress outlines and unpublished drafts (excluded from render)
├── scripts/             # Literature validation and page-generation helpers
├── tests/               # Automated checks for bibliography schema and build scripts
└── .github/workflows/   # CI validation and manual/on-demand GitHub Pages publishing
```

## Local Development

### Python environment (`uv`)

```bash
uv sync --group dev
uv run python scripts/validate_literature.py
uv run python scripts/build_literature.py
uv run pytest -q
```

### Previewing the Quarto site

Install [Quarto](https://quarto.org/docs/get-started/) on your workstation, then run:

```bash
quarto preview
```

To build the static site locally into `_site/`:

```bash
quarto render
```

> **Reproducible execution:** `_quarto.yml` sets `execute: freeze: auto`. Computations (such as LLM API calls or simulation scripts) are cached in `_freeze/` so CI builds stay deterministic and cost-free.

## Cross-Device Zotero Workflow

- `bibliography/references.bib` is exported from Zotero via **Better BibTeX** on the primary workstation.
- `bibliography/inbox.bib` holds newly verified entries added from machines without Zotero. Import `inbox.bib` into your Zotero `LLM4Psychology` collection when back on the primary workstation, re-export `references.bib`, and clear `inbox.bib`.
- `bibliography/papers.yaml` stores structured annotations linked by BibTeX `id` (citation key), so re-exporting from Zotero never overwrites study notes.

## Publishing Policy

CI automatically validates the Python tooling, literature schema, and Quarto render on every push and pull request. Public deployment to GitHub Pages (`https://rorschachssr.github.io/LLM4psychology/`) is triggered explicitly via the **Publish Site** GitHub Actions workflow (`workflow_dispatch`) once ready for the first release.

## License

MIT License — see [LICENSE](LICENSE).
