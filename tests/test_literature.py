"""Tests for literature database validation and Quarto page generation."""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from build_literature import build_literature
from literature_schema import format_authors_short
from validate_literature import validate_literature


def test_current_repository_literature_is_valid() -> None:
    errors = validate_literature()
    assert errors == []


def test_format_authors_short() -> None:
    assert format_authors_short("Binz, Marcel") == "Binz"
    assert format_authors_short("Binz, Marcel and Schulz, Eric") == "Binz & Schulz"
    assert (
        format_authors_short("Demszky, Dorottya and Yang, Diyi and Yeager, David S.")
        == "Demszky et al."
    )


def test_validate_catches_missing_bib_key_and_bad_fields(tmp_path: Path) -> None:
    refs = tmp_path / "references.bib"
    inbox = tmp_path / "inbox.bib"
    papers = tmp_path / "papers.yaml"

    refs.write_text("", encoding="utf-8")
    inbox.write_text("", encoding="utf-8")
    papers.write_text(
        yaml.safe_dump(
            {
                "papers": [
                    {
                        "id": "missing2025key",
                        "roles": ["invalid-role"],
                        "domains": ["language-vision"],
                        "modality": "vision-language",
                        "status": "unknown",
                        "added": "2026-13-40",
                        "core_takeaway": "",
                        "method_lesson": "Check controls.",
                    }
                ]
            }
        ),
        encoding="utf-8",
    )

    errors = validate_literature(refs, inbox, papers, repo_root=tmp_path)
    joined = "\n".join(errors)
    assert "citation key not found" in joined
    assert "invalid roles" in joined
    assert "invalid status" in joined
    assert "valid ISO date" in joined
    assert "core_takeaway" in joined


def test_validate_catches_duplicate_bib_key_across_files(tmp_path: Path) -> None:
    bib_entry = """@article{sample2024study,
  title = {Sample Study},
  author = {Doe, Jane and Smith, John},
  journal = {Psychological Science},
  year = {2024},
  doi = {10.1000/sample}
}
"""
    refs = tmp_path / "references.bib"
    inbox = tmp_path / "inbox.bib"
    papers = tmp_path / "papers.yaml"

    refs.write_text(bib_entry, encoding="utf-8")
    inbox.write_text(bib_entry, encoding="utf-8")
    papers.write_text("papers: []\n", encoding="utf-8")

    errors = validate_literature(refs, inbox, papers, repo_root=tmp_path)
    assert any("Duplicate BibTeX citation key 'sample2024study'" in err for err in errors)


def test_build_literature_populates_listing_and_switches_blog_index(tmp_path: Path) -> None:
    refs = tmp_path / "references.bib"
    inbox = tmp_path / "inbox.bib"
    papers = tmp_path / "papers.yaml"
    lit_dir = tmp_path / "literature"
    blog_dir = tmp_path / "blog"
    blog_dir.mkdir(parents=True)

    refs.write_text("", encoding="utf-8")
    inbox.write_text(
        """@article{binz2023using,
  title = {Using cognitive psychology to understand {GPT-3}},
  author = {Binz, Marcel and Schulz, Eric},
  journal = {Proceedings of the National Academy of Sciences},
  year = {2023},
  doi = {10.1073/pnas.2218523120}
}
""",
        encoding="utf-8",
    )
    papers.write_text(
        yaml.safe_dump(
            {
                "papers": [
                    {
                        "id": "binz2023using",
                        "roles": ["subject", "methodology"],
                        "domains": ["decision-making", "general"],
                        "modality": "text",
                        "status": "deep-read",
                        "added": "2026-12-15",
                        "paradigm": "Classic cognitive psychology vignettes and bandit tasks",
                        "core_takeaway": "Shows human-like heuristics alongside sharp failures in GPT-3.",
                        "method_lesson": "Use controlled behavioral paradigms and temperature checks.",
                        "critique": "Single model family; potential benchmark exposure.",
                    }
                ]
            }
        ),
        encoding="utf-8",
    )

    post_dir = blog_dir / "2026-12-15-first-post"
    post_dir.mkdir()
    (post_dir / "index.qmd").write_text("---\ntitle: First Post\n---\nHello\n", encoding="utf-8")

    rc = build_literature(
        references_bib=refs,
        inbox_bib=inbox,
        papers_yaml=papers,
        literature_dir=lit_dir,
        blog_dir=blog_dir,
        repo_root=tmp_path,
    )
    assert rc == 0

    listing_data = yaml.safe_load(
        (lit_dir / "_generated" / "papers_listing.yaml").read_text(encoding="utf-8")
    )
    assert len(listing_data) == 1
    assert listing_data[0]["title"] == "Using cognitive psychology to understand GPT-3"
    assert listing_data[0]["author"] == "Binz & Schulz"
    assert listing_data[0]["path"] == "https://doi.org/10.1073/pnas.2218523120"

    lit_index = (lit_dir / "index.qmd").read_text(encoding="utf-8")
    assert "id: literature-table" in lit_index
    assert "binz2023using" in lit_index

    blog_index = (blog_dir / "index.qmd").read_text(encoding="utf-8")
    assert 'contents: "*/index.qmd"' in blog_index
