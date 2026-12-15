# Drafts

Unpublished outlines, working notes, and blog post drafts live here. This directory is excluded from Quarto site rendering in `_quarto.yml`.

## Recommended Blog Post Template

Create a folder `blog/YYYY-MM-DD-<slug>/index.qmd` when ready to publish (or draft inside `drafts/YYYY-MM-DD-<slug>/index.qmd` first):

```yaml
---
title: "Post Title"
subtitle: "One-sentence analytical hook"
date: "2026-12-15"
categories: [methods, behavioral-eval]
description: "Short summary shown on the blog listing page."
---
```

Keep article-specific figures in a sibling `figures/` directory and reference papers using Quarto citations (`[@citekey]`) matching `bibliography/references.bib` or `bibliography/inbox.bib`.
