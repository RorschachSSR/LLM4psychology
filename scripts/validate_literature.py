"""Validate bibliography/references.bib, bibliography/inbox.bib, and bibliography/papers.yaml."""

from __future__ import annotations

import sys
from pathlib import Path

from literature_schema import (
    ALLOWED_DOMAINS,
    ALLOWED_MODALITIES,
    ALLOWED_ROLES,
    ALLOWED_STATUSES,
    INBOX_BIB,
    PAPERS_YAML,
    REFERENCES_BIB,
    REPO_ROOT,
    is_valid_iso_date,
    load_all_bibtex,
    load_papers_yaml,
)


def validate_literature(
    references_bib: Path = REFERENCES_BIB,
    inbox_bib: Path = INBOX_BIB,
    papers_yaml: Path = PAPERS_YAML,
    repo_root: Path = REPO_ROOT,
) -> list[str]:
    """Return a list of validation error messages (empty means valid)."""
    errors: list[str] = []

    bib_entries, duplicate_bib_keys = load_all_bibtex(references_bib, inbox_bib)
    for dup in duplicate_bib_keys:
        errors.append(
            f"Duplicate BibTeX citation key '{dup}' exists in both references.bib and inbox.bib. "
            "Remove it from inbox.bib after syncing with Zotero."
        )

    try:
        papers = load_papers_yaml(papers_yaml)
    except (FileNotFoundError, TypeError, ValueError) as exc:
        return [str(exc)]

    seen_ids: set[str] = set()

    for index, paper in enumerate(papers, start=1):
        prefix = f"papers[{index}]"
        if not isinstance(paper, dict):
            errors.append(f"{prefix}: entry must be a YAML mapping.")
            continue

        paper_id = paper.get("id")
        if not isinstance(paper_id, str) or not paper_id.strip():
            errors.append(f"{prefix}: missing or invalid string field 'id'.")
            continue

        paper_id = paper_id.strip()
        prefix = f"paper '{paper_id}'"

        if paper_id in seen_ids:
            errors.append(f"{prefix}: duplicate entry in papers.yaml.")
        seen_ids.add(paper_id)

        if paper_id not in bib_entries:
            errors.append(
                f"{prefix}: citation key not found in bibliography/references.bib or inbox.bib."
            )

        roles = paper.get("roles")
        if not isinstance(roles, list) or not roles:
            errors.append(f"{prefix}: 'roles' must be a non-empty list.")
        else:
            invalid_roles = [r for r in roles if r not in ALLOWED_ROLES]
            if invalid_roles:
                errors.append(
                    f"{prefix}: invalid roles {invalid_roles}. Allowed: {sorted(ALLOWED_ROLES)}."
                )

        domains = paper.get("domains")
        if not isinstance(domains, list) or not domains:
            errors.append(f"{prefix}: 'domains' must be a non-empty list.")
        else:
            invalid_domains = [d for d in domains if d not in ALLOWED_DOMAINS]
            if invalid_domains:
                errors.append(
                    f"{prefix}: invalid domains {invalid_domains}. "
                    f"Allowed: {sorted(ALLOWED_DOMAINS)}."
                )

        modality = paper.get("modality")
        if modality not in ALLOWED_MODALITIES:
            errors.append(
                f"{prefix}: invalid modality '{modality}'. "
                f"Allowed: {sorted(ALLOWED_MODALITIES)}."
            )

        status = paper.get("status")
        if status not in ALLOWED_STATUSES:
            errors.append(
                f"{prefix}: invalid status '{status}'. Allowed: {sorted(ALLOWED_STATUSES)}."
            )

        added = paper.get("added")
        if not is_valid_iso_date(added):
            errors.append(f"{prefix}: 'added' must be a valid ISO date (YYYY-MM-DD).")

        for required_text in ("core_takeaway", "method_lesson"):
            val = paper.get(required_text)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"{prefix}: '{required_text}' must be a non-empty string.")

        subtopics = paper.get("subtopics", [])
        if subtopics is not None and (
            not isinstance(subtopics, list)
            or not all(isinstance(s, str) and s.strip() for s in subtopics)
        ):
            errors.append(f"{prefix}: 'subtopics' must be a list of non-empty strings.")

        related_pages = paper.get("related_pages", [])
        if related_pages is not None:
            if not isinstance(related_pages, list) or not all(
                isinstance(p, str) and p.strip() for p in related_pages
            ):
                errors.append(f"{prefix}: 'related_pages' must be a list of repo-relative paths.")
            else:
                for rel_path in related_pages:
                    if not (repo_root / rel_path).exists():
                        errors.append(
                            f"{prefix}: related_pages target '{rel_path}' does not exist."
                        )

    return errors


def main() -> int:
    errors = validate_literature()
    if errors:
        print("Literature validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    bib_entries, _ = load_all_bibtex()
    papers = load_papers_yaml()
    print(
        f"Literature validation passed: {len(papers)} annotated paper(s), "
        f"{len(bib_entries)} BibTeX entry/entries."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
