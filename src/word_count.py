"""Count words in the paper DOCX by section and element type.

The brief: "approximately 4,000 words, excluding abstract, references and
appendices". Body text, headings, captions and table text are reported
separately so any reading of the rule can be checked.

Usage: ``python -m src.word_count [paper.docx]``
"""
from __future__ import annotations

import html
import re
import sys
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper" / "COM7203_Assessment2_Final_Submission.docx"
BODY_SECTIONS = ("1.", "2.", "3.", "4.", "5.")


def words(xml: str) -> int:
    text = html.unescape("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", xml)))
    return len(text.split())


def count(paper: Path = PAPER) -> dict[tuple[str, str], int]:
    doc = zipfile.ZipFile(paper).read("word/document.xml").decode("utf-8")
    body = doc[doc.index("<w:body>") + 8:]
    totals: dict[tuple[str, str], int] = defaultdict(int)
    section = "Front matter"
    for block in re.finditer(r"<w:tbl>.*?</w:tbl>|<w:p[ >].*?</w:p>|<w:p/>", body, re.S):
        xml = block[0]
        style = re.search(r'<w:pStyle w:val="([^"]+)"', xml)
        style = style[1] if style else "Normal"
        if xml.startswith("<w:tbl>"):
            kind = "table"
        elif style == "Heading1":
            section = html.unescape("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", xml))).strip()
            kind = "heading"
        elif style in ("Heading2", "Title"):
            kind = "heading"
        elif style == "Caption":
            kind = "caption"
        else:
            kind = "text"
        totals[(section, kind)] += words(xml)
    return dict(totals)


def summary(totals: dict[tuple[str, str], int]) -> dict[str, int]:
    body = {k: v for k, v in totals.items() if k[0].startswith(BODY_SECTIONS)}
    get = lambda kind: sum(v for (s, k), v in body.items() if k == kind)  # noqa: E731
    return {"body_text": get("text"), "body_headings": get("heading"), "body_captions": get("caption"),
            "body_tables": get("table"), "body_all": sum(body.values())}


def main(argv: list[str] | None = None) -> int:
    paper = Path(argv[0]) if argv else PAPER
    totals = count(paper)
    for (section, kind), n in totals.items():
        print(f"{section[:48]:<48} {kind:<8} {n:>6}")
    for key, value in summary(totals).items():
        print(f"{key:<14} {value:>6}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
