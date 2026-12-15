# Labs

Standalone reproducible experiments, helper Python modules, and exploratory notebooks live here. This directory is excluded from automatic Quarto site rendering so heavy experiments stay cleanly separated from published articles.

## Conventions

- Create one self-contained folder per experiment: `labs/YYYY-MM-<slug>/`.
- Use the repository's `uv`-managed Python environment (`pyproject.toml`) by default; add per-lab dependencies only when needed.
- Store exported tables/figures in `outputs/` and document the exact command to reproduce results in each lab's `README.md`.
- When specialized statistical modeling (e.g., `lme4` or `brms`) genuinely benefits from R, place a focused `.R` script inside the relevant lab directory reading the Python-generated CSV/Parquet dataset.
