#!/usr/bin/env python3
"""
PHT-KWLH — Lớp học đảo ngược — Hàm số bậc hai — Lớp 10
Ví dụ minh họa Layer 12 (FLIPPED CLASSROOM + KWLH) của khbd-engine.
Dùng chung docx_builders.py + latex_to_omml.py — công thức là Equation Editor thật.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx_builders import (
    COLORS, style_run, add_styled_paragraph, add_math_paragraph,
    add_blank_lines, set_cell_shading, set_cell_border, set_cell_margins
)
from latex_to_omml import split_mixed_text, add_latex_to_paragraph

doc = Document()
section = doc.sections[0]
section.page_width = Cm(21); section.page_height = Cm(29.7)
section.top_margin = Cm(1.6); section.bottom_margin = Cm(1.6)
section.left_margin = Cm(2); section.right_margin = Cm(1.6)

# Bảng màu 4 giai đoạn KWLH
KWLH_COLORS = {
    "K": ("DBEAFE", RGBColor(0x1D, 0x4E, 0xD8), "K – TÔI ĐÃ BIẾT", "Tại nhà, TRƯỚC khi xem video"),
    "W": ("FEF9C3", RGBColor(0x92, 0x40, 0x0E), "W – TÔI MUỐN BIẾT", "Tại nhà, SAU khi xem video"),
    "L": ("DCFCE7", RGBColor(0x16, 0x65, 0x34), "L – TÔI ĐÃ HỌC ĐƯỢC", "Trên lớp, CUỐI giờ"),
    "H": ("FFE4E6", RGBColor(0x9F, 0x12, 0x39), "H – TÔI SẼ VẬN DỤNG", "Tại nhà, SAU giờ học"),
}

# ── HEADER ────────────────────────────────────────────────────────────────
add_styled_paragraph(doc, "PHIẾU TỰ HỌC KWLH — LỚP HỌC ĐẢO NGƯỢC", size=Pt(17), bold=True,
    color=COLORS["navy"], align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_styled_paragraph(doc, "Bài: Hàm số bậc hai — Lớp 10", size=Pt(13),
    color=COLORS["gray"], align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)

info_tbl = doc.add_table(rows=1, cols=2)
info_tbl.autofit = False
c0, c1 = info_tbl.rows[0].cells
c0.width, c1.width = Cm(9), Cm(8)
for c, txt in [(c0, "Họ và tên: _____________________"), (c1, "Lớp: _______  Ngày: ___________")]:
    set_cell_margins(c); c.text = ""
    r = c.paragraphs[0].add_run(txt)
    style_run(r, size=Pt(12))
doc.add_paragraph()


def kwlh_section(stage_key, questions):
    bg, title_color, title, timing = KWLH_COLORS[stage_key]

    tbl = doc.add_table(rows=1, cols=1)
    cell = tbl.rows[0].cells[0]
    cell.width = Cm(17)
    set_cell_shading(cell, bg)
    set_cell_border(cell, "94A3B8", size=6)
    set_cell_margins(cell, top=80, bottom=80, left=140, right=100)
    cell.text = ""
    p1 = cell.paragraphs[0]
    r1 = p1.add_run(title)
    style_run(r1, size=Pt(14), bold=True, color=title_color)
    p2 = cell.add_paragraph()
    r2 = p2.add_run(f"({timing})")
    style_run(r2, size=Pt(11), italic=True, color=title_color)
    doc.add_paragraph()

    for i, q in enumerate(questions, start=1):
        p = doc.add_paragraph()
        run_num = p.add_run(f"{i}. ")
        style_run(run_num, size=Pt(12.5), bold=True)
        for kind, content in split_mixed_text(q):
            if kind == "text":
                r = p.add_run(content); style_run(r, size=Pt(12.5))
            elif kind == "latex_inline":
                add_latex_to_paragraph(p, content, display=False)
        add_blank_lines(doc, 2)
    doc.add_paragraph()


# ── K — TRƯỚC KHI XEM VIDEO ─────────────────────────────────────────────
kwlh_section("K", [
    r"Viết 2 điều em đã biết về hàm số bậc nhất $y = ax + b$:",
    "Em nghĩ đồ thị hàm số bậc hai sẽ có hình dạng gì? (vẽ nháp nếu muốn)",
])

# ── W — SAU KHI XEM VIDEO ───────────────────────────────────────────────
kwlh_section("W", [
    "Phần nào trong video em phải xem lại từ 2 lần trở lên?",
    r"Câu hỏi em muốn GV giải đáp thêm về công thức $x_0 = \frac{-b}{2a}$ trên lớp:",
])

# ── L — CUỐI GIỜ TRÊN LỚP ───────────────────────────────────────────────
kwlh_section("L", [
    r"Hoàn thành công thức tọa độ đỉnh: $x_0 = $ __________ ; $y_0 = $ __________",
    "Bài tập khó nhất em vừa giải đúng trong giờ luyện tập hôm nay là gì?",
])

# ── H — SAU GIỜ HỌC TẠI NHÀ ─────────────────────────────────────────────
kwlh_section("H", [
    r"Đề xuất 1 bài toán thực tế có thể giải bằng hàm số bậc hai (vd: $h(t) = -5t^2+20t$):",
    "Kế hoạch ôn tập 3 ngày tới: hôm nay làm gì, mai ôn lại gì?",
])

doc.save('outputs/PHT_KWLH_HamSoBacHai_FlippedClassroom.docx')
print("Saved KWLH worksheet")
