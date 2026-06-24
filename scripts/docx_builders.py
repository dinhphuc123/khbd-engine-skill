#!/usr/bin/env python3
"""
docx_builders.py — Bo cong cu dung chung de xuat KHBD va PHT sang .docx
                    bang python-docx, tich hop latex_to_omml.py de chen
                    cong thuc Toan duoi dang Equation Editor THAT (khong
                    phai text in nghieng gia lap font Cambria Math nua).

Day la module helper tai su dung cho ca hai pipeline:
  - KHBD (Ke hoach bai day chuan CV 5512)
  - PHT  (Phieu hoc tap phan hoa 3 tang Xanh-Vang-Do)

Phu thuoc: python-docx, lxml, latex2mathml, mathml2omml (xem requirements.txt)
"""

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import sys, os

sys.path.insert(0, os.path.dirname(__file__))
from latex_to_omml import add_latex_to_paragraph, add_mixed_content_to_doc, split_mixed_text

# ── BANG MAU CHUAN (dong bo voi ban thiet ke web/visualizer truoc do) ──────
COLORS = {
    "navy":      RGBColor(0x1E, 0x3A, 0x5F),
    "navy2":     RGBColor(0x0F, 0x4C, 0x81),
    "blue_l":    RGBColor(0xDB, 0xEA, 0xFE),
    "teal":      RGBColor(0x0F, 0x76, 0x6E),
    "gv_hdr":    "BFDBFE",
    "hs_hdr":    "BBF7D0",
    "xanh_bg":   "DBEAFE", "xanh_title": "1D4ED8", "xanh_acc": "BFDBFE",
    "vang_bg":   "FEF9C3", "vang_title": "92400E", "vang_acc": "FDE68A",
    "do_bg":     "FFE4E6", "do_title":   "9F1239", "do_acc":   "FECDD3",
    "hint_bg":   "F0FDF4", "hint_border": "86EFAC",
    "tbl_hdr":   "E2E8F0",
    "gray":      RGBColor(0x6B, 0x72, 0x80),
    "white":     RGBColor(0xFF, 0xFF, 0xFF),
}

FONT_TEXT = "Times New Roman"
SZ_BODY  = Pt(13)
SZ_SMALL = Pt(11.5)
SZ_TITLE = Pt(16)


# ── TIEN ICH CO BAN ──────────────────────────────────────────────────────
# Thu tu chuan cua cac phan tu con trong <w:tcPr> theo schema OOXML —
# BAT BUOC chen dung thu tu nay, neu khong Word/validator se bao loi
# "element X khong duoc mong doi" du XML co ve "hop ly" khi doc luot qua.
_TCPR_ORDER = [
    "cnfStyle", "tcW", "gridSpan", "hMerge", "vMerge", "tcBorders",
    "shd", "noWrap", "tcMar", "textDirection", "tcFitText", "vAlign", "hideMark",
]


def _insert_in_order(tcPr, new_el):
    """Chen new_el vao tcPr dung vi tri theo _TCPR_ORDER, bat ke thu tu goi ham."""
    tag_local = new_el.tag.split("}")[-1]
    try:
        idx = _TCPR_ORDER.index(tag_local)
    except ValueError:
        tcPr.append(new_el)
        return
    insert_before = None
    for child in tcPr:
        child_local = child.tag.split("}")[-1]
        if child_local in _TCPR_ORDER and _TCPR_ORDER.index(child_local) > idx:
            insert_before = child
            break
    if insert_before is not None:
        insert_before.addprevious(new_el)
    else:
        tcPr.append(new_el)


def set_cell_shading(cell, hex_color):
    """To mau nen cho 1 o bang (vd 'DBEAFE')."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), hex_color)
    _insert_in_order(tcPr, shd)


def set_cell_border(cell, color="CBD5E1", size=4, sides=("top", "left", "bottom", "right")):
    """Ve vien cho 1 o bang. LUU Y: tham so sides phai theo dung thu tu
    schema OOXML (top, left, bottom, right) — neu truyen thu tu khac se
    bi loi 'element X khong duoc mong doi' du ten phan tu dung."""
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    _SCHEMA_ORDER = ["top", "start", "left", "bottom", "end", "right", "insideH", "insideV"]
    for side in sorted(sides, key=lambda s: _SCHEMA_ORDER.index(s)):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(size))
        el.set(qn("w:color"), color)
        borders.append(el)
    _insert_in_order(tcPr, borders)


def set_cell_margins(cell, top=80, bottom=80, left=120, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    # Thu tu BAT BUOC theo schema: top, (start), left, bottom, (end), right
    for side, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    _insert_in_order(tcPr, mar)


def style_run(run, size=SZ_BODY, bold=False, italic=False, color=None, font=FONT_TEXT):
    run.font.name = font
    run.font.size = size
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color
    # Dam bao font ap dung ca cho ky tu Dong A (tranh fallback font khac)
    rpr = run._element.get_or_add_rPr()
    rFonts = rpr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rpr.append(rFonts)
    rFonts.set(qn("w:eastAsia"), font)


def add_styled_paragraph(doc_or_cell, text="", size=SZ_BODY, bold=False, italic=False,
                          color=None, align=None, space_before=4, space_after=4):
    p = doc_or_cell.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if text:
        run = p.add_run(text)
        style_run(run, size=size, bold=bold, italic=italic, color=color)
    return p


def add_math_paragraph(doc_or_cell, mixed_text, size=SZ_BODY, align=None,
                        space_before=4, space_after=4, color=None):
    """
    Them 1 doan van CO THE chua cong thuc LaTeX ($...$ hoac $$...$$)
    — day la ham CHINH thay the cho viec viet font Cambria Math gia lap.
    Tu dong tach text thuong va cong thuc, chen cong thuc duoi dang
    Equation Editor that.
    """
    p = doc_or_cell.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)

    segments = split_mixed_text(mixed_text)
    cur_p = p
    has_display = False
    for kind, content in segments:
        if kind == "text":
            if content == "":
                continue
            run = cur_p.add_run(content)
            style_run(run, size=size, color=color)
        elif kind == "latex_inline":
            add_latex_to_paragraph(cur_p, content, display=False)
        elif kind == "latex_display":
            has_display = True
            # Cong thuc rieng dong -> doan moi can giua (chi dung trong doc, khong dung trong cell don)
            if hasattr(doc_or_cell, "add_paragraph"):
                cur_p = doc_or_cell.add_paragraph()
                cur_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                add_latex_to_paragraph(cur_p, content, display=True)
                cur_p = doc_or_cell.add_paragraph()
                cur_p.paragraph_format.space_before = Pt(space_before)
                cur_p.paragraph_format.space_after = Pt(space_after)
    return cur_p if not has_display else p


def bullet_math(doc, mixed_text, size=SZ_BODY, level=0):
    """Doan van dang bullet '•' co the chua cong thuc."""
    p = add_math_paragraph(doc, "• " + mixed_text, size=size)
    p.paragraph_format.left_indent = Pt(18 + level * 18)
    return p


def page_break(doc):
    from docx.enum.text import WD_BREAK
    p = doc.add_paragraph()
    run = p.add_run()
    run.add_break(WD_BREAK.PAGE)


# ── BANG 3 COT (GV | HS | SAN PHAM) — dung trong "To chuc thuc hien" cua KHBD ──────
def add_org_table(doc, gv_lines, hs_lines, sp_lines, col_gv_pct=0.38, col_hs_pct=0.38):
    """
    gv_lines, hs_lines, sp_lines: list cac chuoi (co the chua $latex$), moi chuoi 1 dong
    (vd: ["Chuyen giao: ...", "Ket luan: ..."])
    sp_lines: danh cho cot 3: San pham + Tieu chi danh gia
    """
    table = doc.add_table(rows=1, cols=3)
    table.autofit = False
    total_width = Cm(16)
    w_gv = Cm(16 * col_gv_pct)
    w_hs = Cm(16 * col_hs_pct)
    w_sp = total_width - w_gv - w_hs

    hdr = table.rows[0].cells
    hdr[0].width, hdr[1].width, hdr[2].width = w_gv, w_hs, w_sp
    for cell, txt, fill in [(hdr[0], "HOẠT ĐỘNG CỦA GIÁO VIÊN", COLORS["gv_hdr"]),
                             (hdr[1], "HOẠT ĐỘNG CỦA HỌC SINH", COLORS["hs_hdr"]),
                             (hdr[2], "SẢN PHẨM + TIÊU CHÍ ĐÁNH GIÁ", COLORS["tbl_hdr"])]:
        cell.text = ""
        set_cell_shading(cell, fill)
        set_cell_border(cell, color="94A3B8", size=6)
        set_cell_margins(cell)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(txt)
        style_run(run, size=SZ_SMALL, bold=True)

    row = table.add_row().cells
    row[0].width, row[1].width, row[2].width = w_gv, w_hs, w_sp
    for cell, lines in [(row[0], gv_lines), (row[1], hs_lines), (row[2], sp_lines)]:
        set_cell_border(cell)
        set_cell_margins(cell)
        cell.paragraphs[0].text = ""  # clear default empty para, se ghi de
        first = True
        for line in lines:
            p = cell.paragraphs[0] if first else cell.add_paragraph()
            first = False
            segments = split_mixed_text(line)
            for kind, content in segments:
                if kind == "text":
                    run = p.add_run(content)
                    style_run(run, size=SZ_SMALL)
                elif kind == "latex_inline":
                    add_latex_to_paragraph(p, content, display=False)
    return table


# ── HINT BOX (goi y mau xanh la, dung trong PHT Xanh) ──────────────────────
def add_hint_box(doc, lines):
    table = doc.add_table(rows=1, cols=1)
    table.autofit = False
    cell = table.rows[0].cells[0]
    cell.width = Cm(16)
    set_cell_shading(cell, COLORS["hint_bg"])
    set_cell_border(cell, color=COLORS["hint_border"], size=4)
    set_cell_margins(cell, top=80, bottom=80, left=160, right=120)
    cell.text = ""
    p = cell.paragraphs[0]
    run = p.add_run("Gợi ý: ")
    style_run(run, size=SZ_SMALL, bold=True, color=RGBColor(0x15, 0x80, 0x3D))
    if lines:
        segments = split_mixed_text(lines[0])
        for kind, content in segments:
            if kind == "text":
                r = p.add_run(content)
                style_run(r, size=SZ_SMALL, color=RGBColor(0x16, 0x65, 0x34))
            elif kind == "latex_inline":
                add_latex_to_paragraph(p, content, display=False)
    for extra in lines[1:]:
        p2 = cell.add_paragraph()
        segments = split_mixed_text(extra)
        for kind, content in segments:
            if kind == "text":
                r = p2.add_run(content)
                style_run(r, size=SZ_SMALL, italic=True, color=RGBColor(0x16, 0x65, 0x34))
            elif kind == "latex_inline":
                add_latex_to_paragraph(p2, content, display=False)
    return table


# ── DUONG KE TRONG (cho HS dien lon giai) ──────────────────────────────────
_PPR_ORDER = [
    "pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr",
    "widowControl", "numPr", "suppressLineNumbers", "pBdr", "shd",
    "tabs", "suppressAutoHyphens", "kinsoku", "wordWrap", "overflowPunct",
    "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd",
    "snapToGrid", "spacing", "ind", "contextualSpacing", "mirrorIndents",
    "suppressOverlap", "jc", "textDirection", "textAlignment", "textboxTightWrap",
    "outlineLvl", "divId", "cnfStyle", "rPr",
]


def _insert_in_ppr_order(pPr, new_el):
    """Giong _insert_in_order nhung danh cho <w:pPr> (vd pBdr phai dung truoc spacing/ind)."""
    tag_local = new_el.tag.split("}")[-1]
    try:
        idx = _PPR_ORDER.index(tag_local)
    except ValueError:
        pPr.append(new_el)
        return
    insert_before = None
    for child in pPr:
        child_local = child.tag.split("}")[-1]
        if child_local in _PPR_ORDER and _PPR_ORDER.index(child_local) > idx:
            insert_before = child
            break
    if insert_before is not None:
        insert_before.addprevious(new_el)
    else:
        pPr.append(new_el)


def add_blank_lines(doc, n=3):
    for _ in range(n):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        pPr = p._p.get_or_add_pPr()
        pbdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single")
        bottom.set(qn("w:sz"), "4")
        bottom.set(qn("w:color"), "94A3B8")
        pbdr.append(bottom)
        _insert_in_ppr_order(pPr, pbdr)


# ── CAU HOI CO MAU SO + KHUNG MAU (dung trong PHT) ─────────────────────────
def add_question_block(doc, num, title_color_hex, build_content_fn):
    """
    num: so thu tu cau hoi
    title_color_hex: mau nen o so cau (vd COLORS['xanh_acc'])
    build_content_fn: callback(doc) -> them noi dung cau hoi vao doc
    """
    table = doc.add_table(rows=1, cols=2)
    table.autofit = False
    row = table.rows[0].cells
    row[0].width = Cm(1.2)
    row[1].width = Cm(14.5)

    set_cell_shading(row[0], title_color_hex)
    set_cell_margins(row[0])
    row[0].vertical_alignment = WD_ALIGN_VERTICAL.TOP
    row[0].text = ""
    p0 = row[0].paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run0 = p0.add_run(f"Câu {num}")
    style_run(run0, size=SZ_SMALL, bold=True)

    set_cell_margins(row[1])
    row[1].text = ""
    # build_content_fn se them noi dung — nhung python-docx khong cho
    # truc tiep "add_paragraph" vao 1 cell roi tach ra ngoai de; ta dung
    # chinh cell nay nhu 1 'doc-like' container (no co .add_paragraph()/.add_table())
    build_content_fn(row[1])
    return table
