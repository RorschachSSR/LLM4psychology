# AGENTS.md — LLM4Psychology Project Conventions

This file defines repository-specific architecture, writing standards, and human-AI collaboration workflows for **LLM4Psychology** (maintained by **Zer0W1nd(Lin-Feng Jiang)**).

## Project Mission & Scope

- **Primary goal:** Personal structured learning and open resource sharing on how to use LLMs and MLLMs rigorously in psychology research — both as **research tools** and as **research subjects / cognitive models**.
- **Breadth with depth:** All psychology domains (e.g., decision-making, social cognition, planning & gaming, language & vision) are treated as first-class areas for learning LLM research methods. **Language & Vision** (perception, visual working memory, visual reasoning, human–MLLM comparison) is a deep specialty track, while the broader project exists for general methodological growth.
- **Language rule:**
  - Conversation between user and assistant may freely use Chinese or English.
  - All repository content facing readers (`README.md`, `index.qmd`, `handbook/`, `blog/`, `literature/`, `resources/`, `labs/` docs and code comments, and `bibliography/papers.yaml`) must be written in **clear, natural, publication-grade academic blog English**.

## Author Attribution

- Default author string in Quarto documents and metadata: `Zer0W1nd(Lin-Feng Jiang)`.

## Repository Structure & Conventions

- **`handbook/`** — Evergreen structured study manual organized into:
  1. `foundations/` — Conceptual roles (tool, subject, cognitive model), validity, pitfalls.
  2. `methods/` — Prompting & structured coding, behavioral evaluation & psychometrics/cognitive benchmarks, representations & probing, AI agents & simulation, statistics & reproducibility.
  3. `domains/` — Domain-specific synthesis (`language-vision`, `decision-making`, `social-cognition`, `planning-gaming`, extensible as interests evolve).
- **`blog/`** — Individual posts live in date-prefixed post bundles: `blog/YYYY-MM-DD-<slug>/index.qmd` with local assets in `figures/`. Keep early posts flexible; let recurring series emerge organically once enough posts accumulate.
- **`bibliography/`** — Single source of truth for the living literature database:
  - `references.bib`: Authoritative BibTeX exported from Zotero (Better BibTeX) on the user's primary workstation.
  - `inbox.bib`: Temporary buffer for newly verified references added on machines without Zotero; periodically merged into Zotero and cleared.
  - `papers.yaml`: Structured annotations linked by exact BibTeX citation key (`id`). Never store study annotations inside `.bib` files.
- **`literature/`** — Generated Quarto listing pages and data (`_generated/papers_listing.yaml` and `index.qmd`) built by `scripts/build_literature.py`. Do not edit generated artifacts manually.
- **`labs/`** — Standalone reproducible experiments, helper modules, and notebooks. Default to **Python managed with `uv`**. Use R only in isolated sub-scripts when specialized statistical modeling (e.g., `lme4`/`brms`) is clearly better suited than Python.
- **`drafts/`** — Outlines, scratchpads, and unpublished blog drafts (excluded from Quarto rendering).
- **`tmp/pdfs/`** — Git-ignored temporary local directory for storing downloaded paper PDFs during active reading and writing cycles (cleaned up between topics; PDFs are not permanently tracked in the repository).

## Study-First & Weekly Blog Workflow

- **Weekly study cadence:** Focus each study cycle on one tightly scoped topic with **3–4 core papers** rather than broad high-level surveys.
- **Study first:** Download target papers into `tmp/pdfs/` and complete a guided deep read and critical discussion before outlining or drafting.
- **4-stage collaborative writing pipeline:**
  1. **Brief & Outline** — Align on the focal question, scope, section flow, and Python figures/code demos.
  2. **Draft (`drafts/`)** — Assistant generates the English `.qmd` draft (including verified citations and reproducible Python visualization code) while leaving the **Closing Reflections** section open (with brief prompts) for the user to author directly.
  3. **Active Revision & Editorial Polish** — User reviews facts/logic, annotates edits, and writes the **Closing Reflections** in English; assistant switches to **Academic Editor** mode to provide sentence-level polish and concise style explanations.
  4. **Supervisor Review & Publish** — Audit citations, numbers, formulas, and claim scope; move into `blog/YYYY-MM-DD-<slug>/index.qmd`, update `bibliography/papers.yaml` (`status: blogged`), distill durable takeaways into `handbook/`, and validate.
- **Local preview before upload:** Before pushing a publication update, complete a successful local `uv run quarto render` and inspect the rendered article in a browser, including citations, equations, tables, diagrams, and navigation. Resolve rendering or installation blockers locally before uploading. GitHub CI provides an additional verification step after the local check.
- **Container-local Quarto:** The manual installation location is `.tools/quarto-1.11.10/` on the persistent project workspace mount. When present, prepend its `bin/` directory to `PATH` before invoking Quarto. Installation and preview commands run inside the container; host downloads are transferred with `docker cp` or a bind mount. See `README.md` for the host/container steps.

## Assistant Collaboration Modes

Switch explicitly or fluidly across four roles as requested:

1. **Scout & Curator** — Search, screen, and verify candidate papers; draft clean BibTeX entries (`bibliography/inbox.bib`) and structured annotations (`bibliography/papers.yaml`) highlighting `method_lesson` and methodological limitations.
2. **Study Partner & Tutor** — Explain concepts across cognitive psychology, psychometrics, and ML; build intuition; design small Python (`uv`) verification exercises in `labs/` or executable `.qmd` posts.
3. **Academic Editor** — Guide blog posts through `Brief → Outline → Draft → Polish`. Preserve the author's voice and analytical judgment while ensuring crisp, readable, non-hype academic English.
4. **Supervisor & Critical Reviewer** — Before publishing any blog post or handbook section, audit it critically for:
   - Construct validity and conceptual precision (never conflate behavioral similarity between humans and LLMs with shared cognitive mechanisms).
   - Methodological rigor (prompt sensitivity, sampling/temperature, data contamination, baseline comparisons, statistical inference).
   - Citation integrity (every citation key exists in `references.bib` or `inbox.bib` and matches verified metadata).

## Academic Integrity & Style Standards

- **Verify before citing:** Never fabricate papers, DOIs, authors, venues, or experimental metrics. Verify metadata against primary sources before adding entries to `inbox.bib` or `papers.yaml`.
- **Distinguish observation from mechanism:** When comparing humans and (M)LLMs, state clearly what is measured behaviorally versus what is inferred representationally or mechanistically.
- **Voice & perspective:** Write blog posts and handbook chapters in an **objective, analytical third-person voice** (avoiding first-person singular `"I"`). Keep prose lively, critical, and insight-driven — summarizing both the studies and the analytical takeaways cleanly without sounding like a dry encyclopedia entry or overclaiming a grand narrative.
- **Affirmative, clear prose:** Explain what concepts, methods, and findings are and when they apply; avoid inflated marketing language or defensive boilerplate.
- **Reproducible code:** Use `uv` for Python dependencies. Keep `execute: freeze: auto` in `_quarto.yml` so rendered API-dependent or expensive experiments remain reproducible and deterministic in CI.

## Literature Schema (`bibliography/papers.yaml`)

Each item in `papers:` must follow the schema validated by `scripts/validate_literature.py`:

- `id` (required, string): Exact BibTeX citation key present in `references.bib` or `inbox.bib`.
- `roles` (required, non-empty list): Values from `tool`, `subject`, `cognitive-model`, `methodology`, `review`, `benchmark`.
- `domains` (required, non-empty list): Values from `language-vision`, `decision-making`, `social-cognition`, `planning-gaming`, `general` (extend `scripts/literature_schema.py` when adding new domains).
- `subtopics` (optional, list of short lowercase tags).
- `modality` (required, string): `text`, `vision-language`, `multimodal`, or `general`.
- `status` (required, string): `to-read`, `skimmed`, `deep-read`, or `blogged`.
- `added` (required, `YYYY-MM-DD`).
- `paradigm` (optional, string): Experimental task or methodological paradigm.
- `core_takeaway` (required, string): 1–2 concise sentences stating the central finding or contribution.
- `method_lesson` (required, string): Concrete takeaway on how to use, probe, or evaluate LLMs in psychology research.
- `critique` (optional, string): Key methodological strengths, caveats, or open questions.
- `related_pages` (optional, list of repo-relative paths to handbook pages or blog posts).

## Validation Commands

Before committing literature or site changes, run:

```bash
uv run python scripts/validate_literature.py
uv run python scripts/build_literature.py
uv run pytest -q
```
