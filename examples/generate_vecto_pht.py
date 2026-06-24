#!/usr/bin/env python3
"""
PHT 3 màu — Tổng và hiệu của hai vectơ — Lớp 10 — Bản Python tích hợp Equation Editor THẬT
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx_builders import (
    COLORS, style_run, add_styled_paragraph, add_math_paragraph,
    add_hint_box, add_blank_lines, set_cell_shading, set_cell_border,
    set_cell_margins, page_break
)
from latex_to_omml import split_mixed_text, add_latex_to_paragraph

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
    r2 = p2.add_run("PHIẾU HỌC TẬP LUYỆN TẬP")
    style_run(r2, size=Pt(14), bold=True, color=title_color)
    p3 = c0.add_paragraph()
    r3 = p3.add_run("Bài 8: Tổng và hiệu của hai vectơ | Lớp 10")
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
        elif kind == "latex_display":
            add_latex_to_paragraph(p, content, display=True)


# ════════════════════════════════════════════════════════════
# PHT XANH — HỖ TRỢ
# ════════════════════════════════════════════════════════════
pht_header(doc, "DBEAFE", RGBColor(0x1D, 0x4E, 0xD8), "HỖ TRỢ (Thẻ Xanh)")
add_math_paragraph(doc, r"Thực hiện các yêu cầu điền khuyết và tính toán cơ bản sau:", size=Pt(13))

p = question_header(doc, 1, RGBColor(0x1D,0x4E,0xD8))
math_in_p(p, r"Cho hình bình hành $ABCD$ tâm $O$. Điền vectơ thích hợp vào chỗ trống:")
add_hint_box(doc, [
    r"Quy tắc ba điểm: $\vec{XY} + \vec{YZ} = \vec{XZ}$",
    r"Quy tắc hình bình hành: $\vec{AB} + \vec{AD} = \vec{AC}$",
    r"Quy tắc hiệu: $\vec{OB} - \vec{OA} = \vec{AB}$",
])
add_math_paragraph(doc, r"•  $\vec{AB} + \vec{BC} = $ ____________", size=Pt(13))
add_math_paragraph(doc, r"•  $\vec{AB} + \vec{AD} = $ ____________", size=Pt(13))
add_math_paragraph(doc, r"•  $\vec{OB} - \vec{OA} = $ ____________", size=Pt(13))

p = question_header(doc, 2, RGBColor(0x1D,0x4E,0xD8))
math_in_p(p, r"Cho tam giác đều $ABC$ cạnh $a$. Tính độ dài của vectơ tổng $\vec{AB} + \vec{BC}$.")
add_hint_box(doc, [
    r"Bước 1: Rút gọn vectơ tổng $\vec{AB} + \vec{BC}$ bằng quy tắc ba điểm.",
    r"Bước 2: Tìm độ dài của vectơ thu được.",
])
add_math_paragraph(doc, r"Lời giải: Ta có $\vec{AB} + \vec{BC} = $ ____________", size=Pt(13))
add_math_paragraph(doc, r"Do đó: $|\vec{AB} + \vec{BC}| = $ ____________ = ____________", size=Pt(13))
add_blank_lines(doc, 1)

p = question_header(doc, 3, RGBColor(0x1D,0x4E,0xD8))
math_in_p(p, r"Nêu khái niệm vectơ đối và tính chất trung điểm. Điền vào chỗ trống:")
add_math_paragraph(doc, r"•  Vectơ đối của $\vec{a}$ ký hiệu là: ____________", size=Pt(13))
add_math_paragraph(doc, r"•  Nếu $I$ là trung điểm của đoạn thẳng $AB$ thì $\vec{IA} + \vec{IB} = $ ____________", size=Pt(13))

# ════════════════════════════════════════════════════════════
# PHT VÀNG — CHUẨN
# ════════════════════════════════════════════════════════════
page_break(doc)
pht_header(doc, "FEF9C3", RGBColor(0x92, 0x40, 0x0E), "CHUẨN (Thẻ Vàng)")
add_math_paragraph(doc, r"Giải các bài toán biến đổi đẳng thức vectơ sau:", size=Pt(13))

p = question_header(doc, 1, RGBColor(0x92,0x40,0x0E))
math_in_p(p, r"Cho hình vuông $ABCD$ cạnh $a$. Tính độ dài của hai vectơ sau:")
add_math_paragraph(doc, r"a) $\vec{u} = \vec{AB} + \vec{AD}$", size=Pt(13))
add_math_paragraph(doc, r"b) $\vec{v} = \vec{AB} - \vec{AD}$", size=Pt(13))
add_blank_lines(doc, 4)

p = question_header(doc, 2, RGBColor(0x92,0x40,0x0E))
math_in_p(p, r"Chứng minh rằng với bốn điểm bất kỳ $A, B, C, D$, ta luôn có đẳng thức:")
add_math_paragraph(doc, r"$$\vec{AB} + \vec{CD} = \vec{AD} + \vec{CB}$$", size=Pt(13))
add_hint_box(doc, [
    r"Gợi ý: Sử dụng quy tắc ba điểm để chèn điểm $D$ vào vectơ $\vec{AB}$ và chèn điểm $B$ vào vectơ $\vec{CD}$.",
])
add_blank_lines(doc, 4)

p = question_header(doc, 3, RGBColor(0x92,0x40,0x0E))
math_in_p(p, r"Cho tam giác $ABC$ có trọng tâm $G$. Chứng minh rằng với điểm $M$ tùy ý, ta có:")
add_math_paragraph(doc, r"$$\vec{MA} + \vec{MB} + \vec{MC} = 3\vec{MG}$$", size=Pt(13))
add_blank_lines(doc, 4)

# ════════════════════════════════════════════════════════════
# PHT ĐỎ — PHÁT TRIỂN
# ════════════════════════════════════════════════════════════
page_break(doc)
pht_header(doc, "FFE4E6", RGBColor(0x9F, 0x12, 0x39), "PHÁT TRIỂN (Thẻ Đỏ)")
add_math_paragraph(doc, r"Vận dụng tính chất vectơ và phân tích/phản biện lời giải:", size=Pt(13))

p = question_header(doc, 1, RGBColor(0x9F,0x12,0x39))
math_in_p(p, r"Cho tam giác đều $ABC$ cạnh $a$. Tính độ dài của vectơ tổng $\vec{AB} + \vec{AC}$.")
add_hint_box(doc, [
    r"Gợi ý: Gọi $H$ là trung điểm của $BC$. Sử dụng công thức trung điểm: $\vec{AB} + \vec{AC} = 2\vec{AH}$.",
    r"Độ dài đường cao tam giác đều cạnh $a$ là $AH = \frac{a\sqrt{3}}{2}$.",
])
add_blank_lines(doc, 5)

p = question_header(doc, 2, RGBColor(0x9F,0x12,0x39))
math_in_p(p, r"PHẢN BIỆN LỜI GIẢI AI (AI3):")
add_math_paragraph(doc, r"Đề bài: Cho hình chữ nhật $ABCD$ có $AB=3$, $AD=4$. Tính độ dài vectơ $\vec{w} = \vec{AB} + \vec{AD} + \vec{AC}$.", size=Pt(12.5))

ai_box = doc.add_table(rows=1, cols=1)
ai_cell = ai_box.rows[0].cells[0]
ai_cell.width = Cm(16)
set_cell_shading(ai_cell, "F1F5F9"); set_cell_border(ai_cell, "94A3B8")
set_cell_margins(ai_cell, top=80, bottom=80, left=120, right=120)
ai_cell.text = ""
p_ai = ai_cell.paragraphs[0]
p_ai.add_run("Lời giải của AI:\n").bold = True
math_in_p(p_ai, r"Ta có độ dài các vectơ lần lượt là: $|\vec{AB}| = AB = 3$; $|\vec{AD}| = AD = 4$; và độ dài đường chéo $|\vec{AC}| = \sqrt{3^2+4^2} = 5$." + "\n")
math_in_p(p_ai, r"Áp dụng quy tắc cộng độ dài, ta có:" + "\n")
math_in_p(p_ai, r"$$|...|$$") # placeholder will be replaced with block formula
p_ai.text = p_ai.text.replace("$$|...|$$", "")
add_latex_to_paragraph(p_ai, r"|\vec{w}| = |\vec{AB} + \vec{AD} + \vec{AC}| = |\vec{AB}| + |\vec{AD}| + |\vec{AC}| = 3 + 4 + 5 = 12", display=True)

p_crit = doc.add_paragraph()
math_in_p(p_crit, r"a) Hãy chỉ ra lỗi sai căn bản trong lập luận trên của AI:")
add_blank_lines(doc, 3)

p_sol = doc.add_paragraph()
math_in_p(p_sol, r"b) Trình bày lời giải đúng của bạn để tìm độ dài của vectơ $\vec{w}$:")
add_blank_lines(doc, 5)

output_path = 'outputs/PHT_TongVaHieuHaiVecto_Lop10_KNTT.docx'
try:
    doc.save(output_path)
    print(f"Saved PHT Vector to {output_path}")
except PermissionError:
    import time
    backup_path = f'outputs/PHT_TongVaHieuHaiVecto_Lop10_KNTT_{int(time.time())}.docx'
    doc.save(backup_path)
    print(f"WARNING: Cannot write to {output_path} (file might be open in Word).")
    print(f"Saved fallback copy to: {backup_path}")
