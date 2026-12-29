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

Install the [Quarto CLI](https://quarto.org/docs/get-started/) on the machine that runs this repository, then use the project's Python environment:

```bash
uv run quarto check jupyter
uv run quarto preview
```

To build the static site locally into `_site/`:

```bash
uv run quarto render
```

### Manual Quarto installation in Docker

Download the archive matching the **container's** operating system and architecture from the [official Quarto releases](https://github.com/quarto-dev/quarto-cli/releases). The current workspace runs Ubuntu on x86-64, so it uses `quarto-1.11.10-linux-amd64.tar.gz`. A host browser can download this Linux archive regardless of the host's operating system.

**On the Docker host**, find the running container and copy the archive into it. Replace the container name and host file path below with the actual values:

```bash
docker ps --format 'table {{.Names}}\t{{.Image}}'
CONTAINER="your-container-name"
docker cp /host/path/quarto-1.11.10-linux-amd64.tar.gz "$CONTAINER:/tmp/opencode/quarto.tar.gz"
docker exec -it --user 1001:1001 "$CONTAINER" bash
```

The UID/GID above match the current workspace user; use the configured workspace UID/GID in other deployments. **Inside the container**, install into the repository's ignored `.tools/` directory on the persistent workspace mount:

```bash
cd /home/bun/workspace/projects/LLM4psychology
INSTALL_DIR="$PWD/.tools/quarto-1.11.10"
mkdir -p "$INSTALL_DIR"
tar -xzf /tmp/opencode/quarto.tar.gz --strip-components=1 -C "$INSTALL_DIR"
export PATH="$INSTALL_DIR/bin:$PATH"
quarto --version

uv sync --frozen --group dev
uv run quarto check jupyter
uv run quarto render
```

The current deployment bind-mounts `/home/bun/workspace`; installation files therefore survive container recreation as long as that mount is retained. In each new container shell, add the installation to `PATH`:

```bash
export PATH="/home/bun/workspace/projects/LLM4psychology/.tools/quarto-1.11.10/bin:$PATH"
```

For browser preview with the current Compose configuration's host networking, run inside the container:

```bash
uv run quarto preview --host 127.0.0.1 --port 4200 --no-browser
```

Open `http://localhost:4200` on the Docker host. For a remote Docker host, forward port 4200 over SSH. Deployments using bridge networking instead require a published port and a preview server listening on `0.0.0.0` inside the container.

> **Reproducible execution:** `_quarto.yml` sets `execute: freeze: auto`. Project renders reuse frozen results for unchanged source documents. Commit the required `_freeze/` outputs alongside articles with computations; changed or unfrozen documents may execute again.

## Cross-Device Zotero Workflow

- `bibliography/references.bib` is exported from Zotero via **Better BibTeX** on the primary workstation.
- `bibliography/inbox.bib` holds newly verified entries added from machines without Zotero. Import `inbox.bib` into your Zotero `LLM4Psychology` collection when back on the primary workstation, re-export `references.bib`, and clear `inbox.bib`.
- `bibliography/papers.yaml` stores structured annotations linked by BibTeX `id` (citation key), so re-exporting from Zotero never overwrites study notes.

## Publishing Policy

Before pushing a publication update, run the validation commands above and complete `uv run quarto render` locally. Inspect the article in a browser using `uv run quarto preview`, checking citations, equations, tables, Mermaid diagrams, and navigation. Resolve local rendering issues before uploading.

CI repeats validation and rendering on pushes and pull requests to `main`. After CI passes, trigger **Publish Site** in GitHub Actions (`workflow_dispatch`) to deploy to `https://rorschachssr.github.io/LLM4psychology/`.

## License

MIT License — see [LICENSE](LICENSE).
