"""The final paper's figures are traceable to project generators and the DOCX is structurally sound."""
from __future__ import annotations

import struct
import zipfile
import zlib

import pytest

from src import paper_figures


def test_every_embedded_figure_matches_its_generator():
    rows = paper_figures.check()
    assert len(rows) == len(paper_figures.FIGURES) == 7
    assert [r["source"] for r in rows if not r["match"]] == []


def test_paper_docx_has_no_structural_defects():
    """Regression: invalid-namespace paragraphs stopped Word opening the paper;
    five figures were displayed 16% taller than their pixels."""
    assert paper_figures.integrity() == []


def _png(width: int, height: int) -> bytes:
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    raw = b"".join(b"\x00" + b"\xff" * width * 3 for _ in range(height))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


BROKEN_DOC = (
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<w:document xmlns:ns1="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
    'xmlns:ns5="\n xmlns xml w" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
    'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>'
    '<ns5:p><w:r><w:t>Appendix text</w:t></w:r></ns5:p>'
    '<w:p><w:r><w:drawing><ns1:inline><ns1:extent cx="400" cy="400" /><x:ext cx="400" cy="400" r:embed="rId1"/>'
    '</ns1:inline></w:drawing></w:r></w:p></w:body></w:document>'
)
RELS = ('<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="image" Target="media/figure1.png"/></Relationships>')


@pytest.fixture
def broken_docx(tmp_path):
    path = tmp_path / "paper.docx"
    with zipfile.ZipFile(path, "w") as docx:
        docx.writestr("word/document.xml", BROKEN_DOC)
        docx.writestr("word/_rels/document.xml.rels", RELS)
        docx.writestr("word/media/figure1.png", _png(20, 10))
    return path


def test_repair_fixes_namespace_and_aspect_without_changing_text(broken_docx):
    problems = paper_figures.integrity(broken_docx)
    assert any("invalid namespace" in p for p in problems)
    assert any("distorted" in p for p in problems)

    assert paper_figures.repair(broken_docx) is True
    assert paper_figures.integrity(broken_docx) == []
    doc = zipfile.ZipFile(broken_docx).read("word/document.xml").decode()
    assert "<w:p><w:r><w:t>Appendix text" in doc and "ns5" not in doc
    assert 'cx="400" cy="200"' in doc  # height corrected to the 2:1 pixel aspect, width kept
    assert paper_figures.repair(broken_docx) is False  # idempotent


def test_repair_refuses_unexpected_invalid_namespace_elements(tmp_path):
    path = tmp_path / "paper.docx"
    with zipfile.ZipFile(path, "w") as docx:
        docx.writestr("word/document.xml", BROKEN_DOC.replace("<ns5:p>", "<ns5:tbl>").replace("</ns5:p>", "</ns5:tbl>"))
        docx.writestr("word/_rels/document.xml.rels", RELS)
        docx.writestr("word/media/figure1.png", _png(20, 10))
    with pytest.raises(ValueError, match="Unexpected elements"):
        paper_figures.repair(path)


def test_embed_rejects_pixel_size_change(tmp_path):
    path = tmp_path / "paper.docx"
    with zipfile.ZipFile(path, "w") as docx:
        for member in paper_figures.FIGURES:
            docx.writestr(member, _png(30, 10))
    with pytest.raises(ValueError, match="different pixel size"):
        paper_figures.embed(path)
