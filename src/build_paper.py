"""Build the final paper DOCX from its Markdown source.

Source:  paper/COM7203_Assessment2_Final_Submission.md
Output:  paper/COM7203_Assessment2_Final_Submission.docx

The styles, fonts and page set-up are taken from the previous paper DOCX
(``--base``), which follows the COM7203 journal template. Supported Markdown:
``%`` title, ``@`` author lines, ``#``/``##`` headings, paragraphs with
``*italic*``/``**bold**``/```code```, ``- `` bullets, pipe tables (preceded by a
"Table N." caption line) and ``![Figure N. caption](image.png)`` figures and ``<<pagebreak>>`` lines.
Figures are embedded at a fixed width with their true pixel aspect ratio, and a
centred page-number footer is added.

Usage: ``python -m src.build_paper [--base path] [--out path]``
"""
from __future__ import annotations

import argparse
import html
import re
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "paper" / "COM7203_Assessment2_Final_Submission.md"
OUT = ROOT / "paper" / "COM7203_Assessment2_Final_Submission.docx"
BASE = ROOT / "paper" / "COM7203_Assessment2_80Plus_Final.docx"
EMU_PER_INCH = 914400
FIGURE_WIDTH_IN = 6.0

NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"')
IMAGE_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
FOOTER_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer"


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def runs(text: str, size: int | None = None, bold: bool = False) -> str:
    """Inline Markdown (**bold**, *italic*, `code`) to WordprocessingML runs."""
    out = []
    for token in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text):
        if not token:
            continue
        props = []
        if token.startswith("**"):
            token, props = token[2:-2], ["<w:b/>"]
        elif token.startswith("*"):
            token, props = token[1:-1], ["<w:i/><w:iCs/>"]
        elif token.startswith("`"):
            token, props = token[1:-1], ['<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/>']
        if bold and "<w:b/>" not in props:
            props.append("<w:b/>")
        if size:
            props.append(f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>')
        rpr = f"<w:rPr>{''.join(props)}</w:rPr>" if props else ""
        out.append(f'<w:r>{rpr}<w:t xml:space="preserve">{esc(token)}</w:t></w:r>')
    return "".join(out)


def para(text: str, style: str = "Normal", ppr: str = "", size: int | None = None, bold: bool = False) -> str:
    return f'<w:p><w:pPr><w:pStyle w:val="{style}"/>{ppr}</w:pPr>{runs(text, size, bold)}</w:p>'


BODY = '<w:spacing w:after="120" w:line="264" w:lineRule="auto"/><w:jc w:val="both"/>'


def png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()[:24]
    return struct.unpack(">II", data[16:24])


def table(rows: list[list[str]]) -> str:
    border = "".join(f'<w:{side} w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
                     for side in ("top", "left", "bottom", "right", "insideH", "insideV"))
    ncols = len(rows[0])
    width = 9000 // ncols
    grid = "".join(f'<w:gridCol w:w="{width}"/>' for _ in range(ncols))
    body = []
    for i, row in enumerate(rows):
        cells = []
        for cell in row:
            shade = '<w:shd w:val="clear" w:color="auto" w:fill="E8EEF4"/>' if i == 0 else ""
            cells.append(f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/>{shade}</w:tcPr>'
                         f'<w:p><w:pPr><w:spacing w:before="20" w:after="20"/></w:pPr>{runs(cell.strip(), 17, bold=i == 0)}</w:p></w:tc>')
        header = "<w:trPr><w:tblHeader/><w:cantSplit/></w:trPr>" if i == 0 else "<w:trPr><w:cantSplit/></w:trPr>"
        body.append(f"<w:tr>{header}{''.join(cells)}</w:tr>")
    return (f'<w:tbl><w:tblPr><w:tblW w:w="9000" w:type="dxa"/><w:tblBorders>{border}</w:tblBorders>'
            f'<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="70" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar>'
            f'</w:tblPr><w:tblGrid>{grid}</w:tblGrid>{"".join(body)}</w:tbl>'
            '<w:p><w:pPr><w:spacing w:after="60"/></w:pPr></w:p>')


def figure(n: int, rid: str, image: Path) -> str:
    w, h = png_size(image)
    cx = int(FIGURE_WIDTH_IN * EMU_PER_INCH)
    cy = round(cx * h / w)
    return (
        '<w:p><w:pPr><w:keepNext/><w:spacing w:before="120" w:after="40"/><w:jc w:val="center"/></w:pPr><w:r><w:drawing>'
        f'<wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
        f'<wp:docPr id="{n}" name="Figure {n}"/><wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
        '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic>'
        f'<pic:nvPicPr><pic:cNvPr id="{n}" name="figure{n}.png"/><pic:cNvPicPr/></pic:nvPicPr>'
        f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
        f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
        '</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>'
    )


FOOTER = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:p><w:pPr><w:jc w:val="center"/></w:pPr>'
          '<w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>'
          '<w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
          '<w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:fldChar w:fldCharType="separate"/></w:r>'
          '<w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:t>1</w:t></w:r>'
          '<w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>')


def build_body(markdown: str) -> tuple[str, list[Path]]:
    lines = markdown.splitlines()
    out, images = [], []
    section = ""
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line:
            i += 1
            continue
        if line == "<<pagebreak>>":
            out.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
        elif line.startswith("% "):
            out.append(para(line[2:], "Title", '<w:spacing w:after="160"/>', size=32, bold=True))
        elif line.startswith("@ "):
            out.append(para(line[2:], ppr='<w:spacing w:after="20"/><w:jc w:val="left"/>'))
        elif line.startswith("# "):
            section = line[2:]
            out.append(para(section, "Heading1"))
        elif line.startswith("## "):
            out.append(para(line[3:], "Heading2"))
        elif line.startswith("!["):
            m = re.match(r"!\[(.+)\]\((.+)\)", line)
            images.append(ROOT / m[2])
            n = len(images)
            out.append(figure(n, f"rIdFig{n}", images[-1]))
            out.append(para(m[1], "Caption", '<w:spacing w:after="160"/><w:jc w:val="center"/>'))
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = lines[i].strip().strip("|").split("|")
                if not all(re.fullmatch(r"\s*:?-{3,}:?\s*", c) for c in cells):
                    rows.append(cells)
                i += 1
            out.append(table(rows))
            continue
        elif re.match(r"Table \d+\. ", line):
            out.append(para(line, "Caption", '<w:keepNext/><w:spacing w:before="120" w:after="60"/>'))
        elif line.startswith("- "):
            out.append(para("• " + line[2:], ppr='<w:spacing w:after="60"/><w:ind w:left="360" w:hanging="220"/><w:jc w:val="both"/>'))
        elif section == "References":
            out.append(para(line, ppr='<w:spacing w:after="100"/><w:ind w:left="720" w:hanging="720"/>'))
        else:
            out.append(para(line, ppr=BODY))
        i += 1
    return "".join(out), images


def build(source: Path = SOURCE, base: Path = BASE, out: Path = OUT) -> Path:
    body, images = build_body(source.read_text(encoding="utf-8"))
    with zipfile.ZipFile(base) as src:
        old_doc = src.read("word/document.xml").decode("utf-8")
        sect = re.search(r"<w:sectPr>.*?</w:sectPr>", old_doc, re.S)[0]
        sect = sect.replace("<w:sectPr>", '<w:sectPr><w:footerReference w:type="default" r:id="rIdFooterPage"/>', 1)
        document = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {NS}><w:body>'
                    f"{body}{sect}</w:body></w:document>")
        rels = src.read("word/_rels/document.xml.rels").decode("utf-8")
        prefix = re.search(r"<(\w+:)?Relationships", rels)[1] or ""
        rels = re.sub(r'<(\w+:)?Relationship [^>]*Type="[^"]*/(image|footer)"[^>]*/>', "", rels)
        extra = "".join(f'<{prefix}Relationship Id="rIdFig{n}" Type="{IMAGE_REL}" Target="media/figure{n}.png"/>'
                        for n in range(1, len(images) + 1))
        extra += f'<{prefix}Relationship Id="rIdFooterPage" Type="{FOOTER_REL}" Target="footer1.xml"/>'
        rels = rels.replace(f"</{prefix}Relationships>", extra + f"</{prefix}Relationships>")
        content_types = src.read("[Content_Types].xml").decode("utf-8")
        if 'Extension="png"' not in content_types:
            content_types = content_types.replace("</Types>", '<Default Extension="png" ContentType="image/png"/></Types>')
        if "/word/footer1.xml" not in content_types:
            content_types = content_types.replace("</Types>", '<Override PartName="/word/footer1.xml" '
                                                  'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
        out.parent.mkdir(parents=True, exist_ok=True)
        tmp = out.with_suffix(".tmp")
        with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as dst:
            for info in src.infolist():
                name = info.filename
                if name.startswith("word/media/"):
                    continue
                data = {"word/document.xml": document.encode("utf-8"),
                        "word/_rels/document.xml.rels": rels.encode("utf-8"),
                        "[Content_Types].xml": content_types.encode("utf-8"),
                        "word/footer1.xml": FOOTER.encode("utf-8")}.get(name, src.read(name))
                info.date_time = (2026, 12, 10, 0, 0, 0)
                dst.writestr(info, data)
            for n, image in enumerate(images, 1):
                info = zipfile.ZipInfo(f"word/media/figure{n}.png", (2026, 12, 10, 0, 0, 0))
                dst.writestr(info, image.read_bytes(), zipfile.ZIP_DEFLATED)
    tmp.replace(out)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--base", type=Path, default=BASE)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args(argv)
    print(f"wrote {build(args.source, args.base, args.out)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
