"""Shared schema definitions and loaders for the LLM4Psychology literature database."""

from __future__ import annotations

import datetime as dt
import re
from pathlib import Path
from typing import Any

import bibtexparser
import yaml
from bibtexparser.bparser import BibTexParser
from bibtexparser.customization import convert_to_unicode

REPO_ROOT = Path(__file__).resolve().parent.parent
BIBLIOGRAPHY_DIR = REPO_ROOT / "bibliography"
REFERENCES_BIB = BIBLIOGRAPHY_DIR / "references.bib"
INBOX_BIB = BIBLIOGRAPHY_DIR / "inbox.bib"
PAPERS_YAML = BIBLIOGRAPHY_DIR / "papers.yaml"

ALLOWED_ROLES = frozenset(
    {
        "tool",
        "subject",
        "cognitive-model",
        "methodology",
        "review",
        "benchmark",
    }
)

ALLOWED_DOMAINS = frozenset(
    {
        "language-vision",
        "decision-making",
        "social-cognition",
        "planning-gaming",
        "general",
    }
)

ALLOWED_MODALITIES = frozenset(
    {
        "text",
        "vision-language",
        "multimodal",
        "general",
    }
)

ALLOWED_STATUSES = frozenset(
    {
        "to-read",
        "skimmed",
        "deep-read",
        "blogged",
    }
)

DOMAIN_LABELS: dict[str, str] = {
    "language-vision": "Language & Vision",
    "decision-making": "Decision-Making",
    "social-cognition": "Social Cognition",
    "planning-gaming": "Planning & Gaming",
    "general": "General / Cross-Domain",
}

ROLE_LABELS: dict[str, str] = {
    "tool": "Tool",
    "subject": "Subject",
    "cognitive-model": "Cognitive Model",
    "methodology": "Methodology",
    "review": "Review",
    "benchmark": "Benchmark",
}

STATUS_LABELS: dict[str, str] = {
    "to-read": "To Read",
    "skimmed": "Skimmed",
    "deep-read": "Deep Read",
    "blogged": "Blogged",
}

DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def parse_bib_file(path: Path) -> dict[str, dict[str, Any]]:
    """Parse a BibTeX file into a dict keyed by citation ID."""
    if not path.exists():
        return {}
    raw = path.read_text(encoding="utf-8")
    if not raw.strip():
        return {}
    parser = BibTexParser(common_strings=True)
    parser.customization = convert_to_unicode
    db = bibtexparser.loads(raw, parser=parser)
    entries: dict[str, dict[str, Any]] = {}
    for entry in db.entries:
        entry_id = entry.get("ID", "").strip()
        if not entry_id:
            continue
        entries[entry_id] = entry
    return entries


def load_all_bibtex(
    references_bib: Path = REFERENCES_BIB,
    inbox_bib: Path = INBOX_BIB,
) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """Load references.bib and inbox.bib, reporting duplicate keys across files."""
    ref_entries = parse_bib_file(references_bib)
    inbox_entries = parse_bib_file(inbox_bib)

    duplicates = sorted(set(ref_entries).intersection(inbox_entries))
    merged = dict(ref_entries)
    merged.update(inbox_entries)
    return merged, duplicates


def load_papers_yaml(papers_yaml: Path = PAPERS_YAML) -> list[dict[str, Any]]:
    """Load structured paper annotations from papers.yaml."""
    if not papers_yaml.exists():
        raise FileNotFoundError(f"Missing papers annotation file: {papers_yaml}")
    data = yaml.safe_load(papers_yaml.read_text(encoding="utf-8"))
    if data is None:
        return []
    if not isinstance(data, dict) or "papers" not in data:
        raise ValueError(f"{papers_yaml} must be a YAML mapping with a top-level 'papers' key.")
    papers = data["papers"]
    if papers is None:
        return []
    if not isinstance(papers, list):
        raise TypeError(f"'papers' in {papers_yaml} must be a list.")
    return papers


def clean_bib_text(value: str) -> str:
    """Strip BibTeX protective braces and collapse whitespace."""
    cleaned = value.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", cleaned).strip()


def format_authors_short(author_field: str) -> str:
    """Format BibTeX author field into a concise academic citation string."""
    cleaned = clean_bib_text(author_field)
    if not cleaned:
        return "Unknown"
    authors = [part.strip() for part in re.split(r"\s+and\s+", cleaned) if part.strip()]
    if not authors:
        return "Unknown"

    def surname(name: str) -> str:
        if "," in name:
            return name.split(",", 1)[0].strip()
        tokens = name.split()
        return tokens[-1] if tokens else name

    if len(authors) == 1:
        return surname(authors[0])
    if len(authors) == 2:
        return f"{surname(authors[0])} & {surname(authors[1])}"
    return f"{surname(authors[0])} et al."


def extract_paper_url(bib_entry: dict[str, Any]) -> str | None:
    """Return the best external link (DOI or URL) for a BibTeX entry."""
    url = clean_bib_text(str(bib_entry.get("url", "")))
    if url:
        return url
    doi = clean_bib_text(str(bib_entry.get("doi", "")))
    if doi:
        if doi.startswith(("http://", "https://")):
            return doi
        return f"https://doi.org/{doi}"
    return None


def is_valid_iso_date(value: Any) -> bool:
    """Return True if value is a valid YYYY-MM-DD date string or datetime.date."""
    if isinstance(value, dt.date) and not isinstance(value, dt.datetime):
        return True
    if not isinstance(value, str) or not DATE_PATTERN.match(value):
        return False
    try:
        dt.date.fromisoformat(value)
        return True
    except ValueError:
        return False
