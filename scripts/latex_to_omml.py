#!/usr/bin/env python3
"""
latex_to_omml.py — Chuyen LaTeX sang Office Math (OMML) de chen vao file .docx
                    nhu mot Equation Editor object thuc su (khong phai anh/text).

Pipeline: LaTeX --(latex2mathml)--> MathML --(mathml2omml)--> OMML XML
          --> chen vao python-docx Paragraph/Run qua lxml.

Phu thuoc:
    pip install latex2mathml mathml2omml --break-system-packages

Su dung nhanh (CLI):
    python3 latex_to_omml.py "x_0 = \\frac{-b}{2a}"
    -> in ra OMML XML de kiem tra

Su dung trong code (khuyen nghi):
    from latex_to_omml import add_latex_to_paragraph, latex_run
    add_latex_to_paragraph(paragraph, r"x^2 + 2x + 1 = 0", display=False)
"""

import re
import sys
from lxml import etree
import latex2mathml.converter
import mathml2omml

# Đảm bảo in các ký tự toán học đặc biệt không bị lỗi font trên Windows Console
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

# Namespace OMML chuan cua Word
NS_M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
NS_W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"



# ── REPAIR LAYER ──────────────────────────────────────────────────────────
# Thu vien mathml2omml (v0.0.2) co 2 loi sinh XML sai chuan OOXML da duoc
# xac nhan bang cach doi chieu voi schema chinh thuc ISO/IEC 29500-4:
#
#   BUG 1 (m:rad / can bac hai khong chi so — \\sqrt{x}):
#     Thieu hoan toan the <m:deg> bat buoc truoc <m:e> trong CT_Rad.
#     XML loi:  <m:rad><m:e>...</m:e></m:rad>
#     XML dung: <m:rad><m:radPr><m:degHide m:val="1"/></m:radPr>
#                       <m:deg></m:deg><m:e>...</m:e></m:rad>
#
#   BUG 2 (m:groupChr / vector va overline co mui ten — \\vec{}, \\overrightarrow{}):
#     Dong tag dau tien dung sai ten (</m:groupChr> thay vi dung phai la
#     </m:groupChrPr>) ngay sau pos. Phan than (base) phia sau ĐÃ duoc thu
#     vien tu boc san trong <m:e>...</m:e> tu truoc — chi can sua ten tag
#     dong, KHONG duoc boc them <m:e> nua (neu khong se bi long doi va loi
#     schema "phan tu e khong hop le, can ctrlPr").
#     XML loi:  <m:groupChrPr><m:chr.../><m:pos.../></m:groupChr><m:e>BASE</m:e></m:groupChr>
#     XML dung: <m:groupChrPr><m:chr.../><m:pos.../></m:groupChrPr><m:e>BASE</m:e></m:groupChr>
#
# Ham _repair_omml_bugs() vá hai loi nay bang regex truoc khi parse XML.
# Da kiem tra doi chieu voi /mnt/skills/public/docx/scripts/office/validate.py
# (validator chinh thuc cua skill docx) — sau khi va, tat ca cau truc Toan
# THPT thong dung (can, vector, tong, tich phan, gioi han, he, to hop...)
# deu pass validation. Neu mathml2omml duoc nang cap ban moi va sua loi nay,
# regex se khong khop duoc gi (vo hai, code van chay binh thuong).

_RAD_MISSING_DEG = re.compile(r"<m:rad>(?!<m:radPr>|<m:deg>)<m:e>")
_RAD_FIX = (
    '<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr>'
    "<m:deg></m:deg><m:e>"
)

_GROUPCHR_VECTOR_TO_ACC = re.compile(
    r'<m:groupChr>\s*<m:groupChrPr>\s*<m:chr m:val="→"/>\s*<m:pos m:val="top"/>\s*</m:groupChr>(.*?)</m:groupChr>',
    re.DOTALL
)

_GROUPCHR_BROKEN = re.compile(
    r'<m:groupChrPr><m:chr m:val="([^"]*)"/><m:pos m:val="(top|bot)"/></m:groupChr>(.*?)</m:groupChr>',
    re.DOTALL,
)


def _repair_omml_bugs(omml: str) -> str:
    """Va 2 loi sinh XML da biet cua thu vien mathml2omml v0.0.2 (xem ghi chu o tren)."""
    omml = _RAD_MISSING_DEG.sub(_RAD_FIX, omml)
    # Chuyen doi vector (groupChr co mui ten huong len tren) sang cau truc accent (m:acc) de hien thi dep va dung baseline trong Word
    omml = _GROUPCHR_VECTOR_TO_ACC.sub(
        r'<m:acc><m:accPr><m:chr m:val="⃗"/></m:accPr>\1</m:acc>',
        omml
    )
    # Luu y: phan BASE (\3) trong thu vien GOC da tu boc san trong <m:e>...</m:e>
    # roi (vi to_element() tu lam dieu do) — chi can doi ten tag dong sai,
    # KHONG duoc boc them <m:e> nua keo bi long doi <m:e><m:e>...</m:e></m:e>
    # (gay loi schema "element e khong duoc mong doi, can ctrlPr").
    omml = _GROUPCHR_BROKEN.sub(
        r'<m:groupChrPr><m:chr m:val="\1"/><m:pos m:val="\2"/></m:groupChrPr>\3</m:groupChr>',
        omml,
    )
    return omml


def latex_to_omml_xml(latex: str, display: bool = False) -> str:
    """
    Chuyen 1 chuoi LaTeX thanh chuoi XML OMML (<m:oMath>...</m:oMath>).
    display=True  -> cong thuc rieng dong (block), dung <m:oMathPara>
    display=False -> cong thuc inline trong dong van ban

    LUU Y VE KIEM THU: Khi xem thu file .docx bang LibreOffice headless
    (vd `soffice --headless --convert-to pdf`), cong thuc co the hien TRANG
    (khong render) — day la gioi han da biet cua LibreOffice headless mode,
    KHONG phai loi cua XML sinh ra. Da kiem chung: ngay ca file OMML do
    Pandoc (cong cu chuan, dang tin cay) sinh ra cung khong hien trong
    LibreOffice headless o moi truong nay. XML van hop le theo schema
    chinh thuc (kiem tra bang scripts/office/validate.py cua skill docx)
    va se hien thi dung khi mo bang Microsoft Word that (desktop/online/mobile).
    """
    latex = latex.strip()
    if not latex:
        return ""
    try:
        mathml = latex2mathml.converter.convert(latex, display="block" if display else "inline")
        omml = mathml2omml.convert(mathml)
        omml = _repair_omml_bugs(omml)
    except Exception as e:
        raise ValueError(f"Khong the chuyen LaTeX sang OMML: '{latex}' — {e}")

    # mathml2omml tra ve <m:oMath>...</m:oMath> nhung thieu khai bao namespace
    # ⇒ bao boc lai dam bao namespace map dung chuan Word doc can
    if "xmlns:m=" not in omml:
        omml = omml.replace(
            "<m:oMath>",
            f'<m:oMath xmlns:m="{NS_M}" xmlns:w="{NS_W}">',
            1,
        )
    return omml


def _docx_namespaces():
    return {"m": NS_M, "w": NS_W}


def add_latex_to_paragraph(paragraph, latex: str, display: bool = False, safe: bool = True):
    """
    Chen cong thuc LaTeX vao CUOI mot python-docx Paragraph object hien co,
    duoi dang Office Math (OMML) — Word se hien thi nhu mot Equation that su,
    co the double-click de mo Equation Editor chinh sua tiep.

    paragraph : docx.text.paragraph.Paragraph  (tu doc.add_paragraph())
    latex     : chuoi cong thuc LaTeX, vi du r"\\frac{-b}{2a}"
    display   : True = cong thuc to, can giua dong rieng; False = inline
    safe      : True (mac dinh) = neu LaTeX loi/khong ho tro, tu dong chen
                text in nghieng font Cambria Math thay the (vd "[LaTeX loi: ...]")
                thay vi lam crash toan bo qua trinh xuat file.
                False = de loi ValueError nem ra binh thuong (dung khi debug).
    """
    try:
        omml_xml = latex_to_omml_xml(latex, display=display)
    except ValueError as e:
        if not safe:
            raise
        # Fallback: chen text thuong de KHONG lam vo file docx dang xuat
        run = paragraph.add_run(f"[{latex}]")
        run.font.name = "Cambria Math"
        run.font.italic = True
        return
    if not omml_xml:
        return

    omml_el = etree.fromstring(omml_xml.encode("utf-8"))
    p_xml_element = paragraph._p  # phan tu <w:p> goc cua python-docx

    if display:
        # Boc trong oMathPara de Word can giua va tach dong rieng
        oMathPara = etree.SubElement(
            p_xml_element, f"{{{NS_M}}}oMathPara"
        )
        oMathPara.append(omml_el)
    else:
        p_xml_element.append(omml_el)


def latex_run(doc_or_paragraph, latex: str, display: bool = False, new_paragraph=False):
    """
    Tien ich nhanh: neu truyen vao mot Document, tao paragraph moi roi chen cong thuc.
    Neu truyen vao Paragraph co san va new_paragraph=False, chen tiep vao cuoi.

    Tra ve doi tuong paragraph da duoc chen cong thuc (de noi tiep text neu can).
    """
    from docx.text.paragraph import Paragraph
    from docx.document import Document as _DocType

    if isinstance(doc_or_paragraph, Paragraph) and not new_paragraph:
        paragraph = doc_or_paragraph
    else:
        paragraph = doc_or_paragraph.add_paragraph()

    add_latex_to_paragraph(paragraph, latex, display=display)
    return paragraph


# ── PARSER: tach doan van co chua $...$ / $$...$$ / \[...\] ─────────────────
INLINE_PATTERN = re.compile(r"\$(?!\$)(.+?)(?<!\$)\$")
BLOCK_PATTERN = re.compile(r"\$\$(.+?)\$\$|\\\[(.+?)\\\]", re.DOTALL)


def split_mixed_text(text: str):
    """
    Tach 1 chuoi co lan ki hieu LaTeX thanh danh sach cac doan:
      [("text", "Tọa độ đỉnh là "), ("latex", "x_0=-b/2a"), ("text", " và ...")]
    Ho tro $...$ (inline) va $$...$$ hoac \\[...\\] (display, tach paragraph rieng).
    Dung khi noi dung sinh boi AI tron ca text thuong va cong thuc trong cung 1 chuoi.
    """
    # Buoc 1: tach block truoc (uu tien $$...$$ va \[...\])
    segments = []
    pos = 0
    for m in BLOCK_PATTERN.finditer(text):
        if m.start() > pos:
            segments.append(("text_with_inline", text[pos:m.start()]))
        latex_content = m.group(1) if m.group(1) is not None else m.group(2)
        segments.append(("block", latex_content.strip()))
        pos = m.end()
    if pos < len(text):
        segments.append(("text_with_inline", text[pos:]))

    # Buoc 2: trong moi doan "text_with_inline", tach tiep $...$
    final = []
    for kind, content in segments:
        if kind == "block":
            final.append(("latex_display", content))
            continue
        last = 0
        for m in INLINE_PATTERN.finditer(content):
            if m.start() > last:
                final.append(("text", content[last:m.start()]))
            final.append(("latex_inline", m.group(1).strip()))
            last = m.end()
        if last < len(content):
            final.append(("text", content[last:]))
    return final


def add_mixed_content_to_doc(doc, text: str, run_kwargs=None, paragraph=None):
    """
    Ham tien ich CHINH — dung cho noi dung KHBD sinh boi AI co dang:
        "Tọa độ đỉnh $I(x_0; y_0)$ với $x_0 = \\frac{-b}{2a}$."

    Tu dong: text thuong -> Run binh thuong; $...$ -> OMML inline;
             $$...$$ hoac \\[...\\] -> OMML rieng dong, can giua.

    doc         : docx.Document — dung khi can tao paragraph moi cho display-math
    text        : chuoi noi dung tron text + latex
    run_kwargs  : dict cac thuoc tinh font ap cho text thuong, vi du
                  {"size": Pt(13), "font": "Times New Roman"}
    paragraph   : (tuy chon) Paragraph co san de chen vao thay vi tao moi.
                  Neu None, ham se tu doc.add_paragraph().

    Tra ve: paragraph cuoi cung da duoc dung (de code goi co the noi tiep).
    """
    from docx.shared import Pt
    run_kwargs = run_kwargs or {}

    cur_p = paragraph if paragraph is not None else doc.add_paragraph()
    segments = split_mixed_text(text)

    for kind, content in segments:
        if kind == "text":
            if content == "":
                continue
            run = cur_p.add_run(content)
            for k, v in run_kwargs.items():
                setattr(run, k, v)
        elif kind == "latex_inline":
            add_latex_to_paragraph(cur_p, content, display=False)
        elif kind == "latex_display":
            # Cong thuc rieng dong -> tao paragraph moi, can giua
            cur_p = doc.add_paragraph()
            cur_p.alignment = 1  # WD_ALIGN_PARAGRAPH.CENTER
            add_latex_to_paragraph(cur_p, content, display=True)
            # paragraph tiep theo cho text con lai
            cur_p = doc.add_paragraph()

    return cur_p


# ── CLI test nhanh ───────────────────────────────────────────────────────────
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Dung: python3 latex_to_omml.py '<bieu thuc latex>'")
        sys.exit(1)
    latex_input = sys.argv[1]
    xml_out = latex_to_omml_xml(latex_input, display=False)
    print(xml_out)
