#!/usr/bin/env python3
"""
PHT 3 màu — Hàm số bậc hai — Lớp 10 — Bản Python tích hợp Equation Editor THẬT
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from docx_builders import (
    COLORS, style_run, add_styled_paragraph, add_math_paragraph,
    add_hint_box, add_blank_lines, set_cell_shading, set_cell_border,
    set_cell_margins, page_break
)
from latex_to_omml import add_latex_to_paragraph, split_mixed_text

doc = Document()
section = doc.sections[0]
section.page_width = Cm(21); section.page_height = Cm(29.7)
section.top_margin = Cm(1.6); section.bottom_margin = Cm(1.6)
section.left_margin = Cm(2); section.right_margin = Cm(1.6)


def pht_header(doc, mark_color, title_color, label):
    tbl = doc.add_table(rows=1, cols=2)
    tbl.autofit = False
    c0, c1 = tbl.rows[0].cells
    c0.width, c1.width = Cm(11), Cm(7)
    set_cell_shading(c0, mark_color); set_cell_border(c0, "94A3B8", size=6); set_cell_margins(c0)
    c0.text = ""
    p1 = c0.paragraphs[0]
    r = p1.add_run("TRƯỜNG THPT DÂN TỘC NỘI TRÚ TỈNH BÌNH THUẬN")
    style_run(r, size=Pt(10), color=title_color)
    p2 = c0.add_paragraph()
    r2 = p2.add_run("PHIẾU HỌC TẬP")
    style_run(r2, size=Pt(15), bold=True, color=title_color)
    p3 = c0.add_paragraph()
    r3 = p3.add_run("Bài: Hàm số bậc hai | Lớp 10 | Pha: Luyện tập")
    style_run(r3, size=Pt(11), color=title_color)

    set_cell_border(c1, "94A3B8", size=6); set_cell_margins(c1)
    c1.text = ""
    p4 = c1.paragraphs[0]
    r4 = p4.add_run(f"MỨC ĐỘ: {label}")
    style_run(r4, size=Pt(13), bold=True, color=title_color)
    p5 = c1.add_paragraph()
    r5 = p5.add_run("Họ và tên: ________________")
    style_run(r5, size=Pt(11))
    p6 = c1.add_paragraph()
    r6 = p6.add_run("Lớp: _____  Ngày: ________")
    style_run(r6, size=Pt(11))
    doc.add_paragraph()


def question_header(doc, num, color_hex):
    p = add_styled_paragraph(doc, "", space_before=10, space_after=2)
    run = p.add_run(f"Câu {num}.  ")
    style_run(run, size=Pt(13), bold=True, color=color_hex if isinstance(color_hex, RGBColor) else None)
    return p


def math_in_p(p, text, size=Pt(13)):
    for kind, content in split_mixed_text(text):
        if kind == "text":
            r = p.add_run(content); style_run(r, size=size)
        elif kind == "latex_inline":
            add_latex_to_paragraph(p, content, display=False)


# ════════════════════════════════════════════════════════════
# PHT XANH — HỖ TRỢ
# ════════════════════════════════════════════════════════════
pht_header(doc, "DBEAFE", RGBColor(0x1D, 0x4E, 0xD8), "HỖ TRỢ (Thẻ Xanh)")
add_math_paragraph(doc, r"Cho hàm số $f(x) = -x^2 + 2x + 3$. Thực hiện các yêu cầu sau:", size=Pt(13))

p = question_header(doc, 1, RGBColor(0x1D,0x4E,0xD8))
math_in_p(p, r"Xác định các hệ số $a, b, c$ và chiều mở của parabol.")
add_hint_box(doc, [
    r"Hàm số bậc hai có dạng $y = ax^2+bx+c$ với $a \neq 0$",
    r"Nếu $a>0$: parabol mở lên   |   Nếu $a<0$: parabol mở xuống",
])
add_math_paragraph(doc, "a = ________  ;  b = ________  ;  c = ________  ;  Parabol mở: ____________", size=Pt(13))

p = question_header(doc, 2, RGBColor(0x1D,0x4E,0xD8))
math_in_p(p, r"Tìm tọa độ đỉnh $I(x_0; y_0)$ và trục đối xứng.")
add_hint_box(doc, [
    r"Công thức tọa độ đỉnh: $x_0 = \frac{-b}{2a}$ ; $y_0 = f(x_0)$",
    "Trục đối xứng: x = x₀",
])
add_math_paragraph(doc, r"$x_0 = \frac{-b}{2a} = ...$", size=Pt(13))
add_blank_lines(doc, 2)

p = question_header(doc, 3, RGBColor(0x1D,0x4E,0xD8))
math_in_p(p, "Lập bảng biến thiên và xác định giá trị lớn nhất của hàm số.")
add_blank_lines(doc, 4)

p = question_header(doc, 4, RGBColor(0x1D,0x4E,0xD8))
math_in_p(p, r"Parabol đi qua gốc $O(0;0)$ và điểm $A(2;3)$. Kiểm chứng bằng cách tính $f(0)$ và $f(2)$.")
add_math_paragraph(doc, "f(0) = ________    Nhận xét: ___________________________", size=Pt(13))
add_math_paragraph(doc, "f(2) = ________    Nhận xét: ___________________________", size=Pt(13))

# ════════════════════════════════════════════════════════════
# PHT VÀNG — CHUẨN
# ════════════════════════════════════════════════════════════
page_break(doc)
pht_header(doc, "FEF9C3", RGBColor(0x92, 0x40, 0x0E), "CHUẨN (Thẻ Vàng)")
add_math_paragraph(doc, r"Cho hàm số $f(x) = -x^2 + 2x + 3$. Thực hiện các yêu cầu sau:", size=Pt(13))

p = question_header(doc, 1, RGBColor(0x92,0x40,0x0E))
math_in_p(p, "Xác định hệ số, chiều mở của parabol. Nhận xét tính chẵn/lẻ của hàm số.")
add_blank_lines(doc, 4)

p = question_header(doc, 2, RGBColor(0x92,0x40,0x0E))
math_in_p(p, r"Tìm tọa độ đỉnh $I$, trục đối xứng. Lập bảng biến thiên, tìm GTLN của $f(x)$.")
add_blank_lines(doc, 6)

p = question_header(doc, 3, RGBColor(0x92,0x40,0x0E))
math_in_p(p, r"Vẽ phác thảo đồ thị. Xác định giao điểm với trục $Ox$ và $Oy$.")
add_blank_lines(doc, 7)

p = question_header(doc, 4, RGBColor(0x92,0x40,0x0E))
math_in_p(p, r"Tìm tất cả giá trị $m$ để $-x^2+2x+3=m$ có nghiệm thực.")
add_blank_lines(doc, 5)

# ════════════════════════════════════════════════════════════
# PHT ĐỎ — THÁCH THỨC
# ════════════════════════════════════════════════════════════
page_break(doc)
pht_header(doc, "FFE4E6", RGBColor(0x9F, 0x12, 0x39), "THÁCH THỨC (Thẻ Đỏ)")
add_styled_paragraph(doc, "Thực hiện các bài toán sau. Mỗi câu yêu cầu trình bày lập luận đầy đủ.",
    size=Pt(13), italic=True, color=COLORS["gray"])

p = question_header(doc, 1, RGBColor(0x9F,0x12,0x39))
math_in_p(p, r"Parabol $(P): y=ax^2+bx+c$ có đỉnh $I(1;4)$ và đi qua $A(3;0)$. Tìm phương trình $(P)$.")
add_blank_lines(doc, 6)

p = question_header(doc, 2, RGBColor(0x9F,0x12,0x39))
math_in_p(p, r"Xét họ parabol $(P_m): y=-x^2+2mx-m^2+4$ với tham số $m \in \mathbb{R}$.")
p2 = doc.add_paragraph()
math_in_p(p2, r"a) Tìm tọa độ đỉnh $I_m$ theo $m$.")
p3 = doc.add_paragraph()
math_in_p(p3, r"b) Chứng minh $I_m$ luôn nằm trên một đường cố định khi $m$ thay đổi. Tìm đường đó.")
add_blank_lines(doc, 7)

p = question_header(doc, 3, RGBColor(0x9F,0x12,0x39))
math_in_p(p, "Một vật ném lên theo phương thẳng đứng. Độ cao (m) sau t giây:")
pc = doc.add_paragraph(); pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_latex_to_paragraph(pc, r"h(t) = -5t^2 + 20t", display=True)
pa = doc.add_paragraph(); math_in_p(pa, "a) Vật đạt độ cao tối đa bằng bao nhiêu? Vào thời điểm nào?")
pb = doc.add_paragraph(); math_in_p(pb, "b) Vật chạm đất trở lại vào thời điểm nào?")
pcc = doc.add_paragraph(); math_in_p(pcc, r"c) Trong khoảng thời gian nào vật ở độ cao ít nhất $15\,m$?")
add_blank_lines(doc, 8)

p = question_header(doc, 4, RGBColor(0x9F,0x12,0x39))
run = p.add_run("Phản tư: ")
style_run(run, bold=True, size=Pt(13), color=RGBColor(0x9F,0x12,0x39))
run2 = p.add_run("Qua các bài toán trên, em rút ra được điều gì về mối liên hệ giữa hệ số và hình dạng đồ thị?")
style_run(run2, italic=True, size=Pt(13))
add_blank_lines(doc, 4)

doc.save('outputs/PHT_HamSoBacHai_Lop10_PYTHON_OMML.docx')
print("Saved PHT")
