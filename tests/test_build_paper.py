"""The final DOCX is exactly what the builder produces from the Markdown source."""
from __future__ import annotations

import re
import zipfile

from src import build_paper, paper_figures, word_count


def test_docx_matches_its_markdown_source(tmp_path):
    rebuilt = build_paper.build(out=tmp_path / "paper.docx")
    committed = zipfile.ZipFile(build_paper.OUT)
    fresh = zipfile.ZipFile(rebuilt)
    assert committed.namelist() == fresh.namelist()
    for name in committed.namelist():
        assert committed.read(name) == fresh.read(name), name


def test_built_docx_is_structurally_sound_and_within_length_guidance():
    assert paper_figures.integrity(build_paper.OUT) == []
    totals = word_count.summary(word_count.count(build_paper.OUT))
    # Brief: "approximately 4,000 words, excluding abstract, references and appendices".
    assert 3400 <= totals["body_text"] <= 4400
    doc = zipfile.ZipFile(build_paper.OUT).read("word/document.xml").decode("utf-8")
    visible = "".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", doc))
    assert "*" not in visible and "`" not in visible  # no unrendered Markdown
