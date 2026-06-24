#!/usr/bin/env python3
"""
KHBD — Hàm số bậc hai — Lớp 10 — Bản Python tích hợp Equation Editor THẬT
Thay thế hoàn toàn font Cambria Math italic giả lập bằng OMML thật qua
docx_builders.py + latex_to_omml.py
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx_builders import (
    COLORS, style_run, add_styled_paragraph, add_math_paragraph,
    add_org_table, add_blank_lines, set_cell_shading, set_cell_border,
    set_cell_margins, page_break
)
from latex_to_omml import add_latex_to_paragraph, add_mixed_content_to_doc, split_mixed_text

doc = Document()
section = doc.sections[0]
section.page_width = Cm(21); section.page_height = Cm(29.7)
section.top_margin = Cm(2); section.bottom_margin = Cm(2)
section.left_margin = Cm(3); section.right_margin = Cm(2)

# ── HEADER ────────────────────────────────────────────────────────────────
add_styled_paragraph(doc, "TRƯỜNG THPT DÂN TỘC NỘI TRÚ TỈNH BÌNH THUẬN",
    size=Pt(11), color=RGBColor(0x6B,0x72,0x80), align=WD_ALIGN_PARAGRAPH.CENTER)
add_styled_paragraph(doc, "TỔ TOÁN – TIN", size=Pt(11),
    color=RGBColor(0x6B,0x72,0x80), align=WD_ALIGN_PARAGRAPH.CENTER, space_after=12)
add_styled_paragraph(doc, "KẾ HOẠCH BÀI DẠY", size=Pt(20), bold=True,
    color=COLORS["navy"], align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
add_styled_paragraph(doc, "HÀM SỐ BẬC HAI", size=Pt(17), bold=True,
    color=COLORS["navy2"], align=WD_ALIGN_PARAGRAPH.CENTER, space_after=14)

info_tbl = doc.add_table(rows=2, cols=2)
info_tbl.autofit = False
for r, (a, b) in enumerate([("Môn học: Toán", "Lớp: 10"),
                              ("Số tiết: 2 tiết", "Bộ sách: Kết nối tri thức")]):
    cells = info_tbl.rows[r].cells
    for i, txt in enumerate([a, b]):
        cells[i].width = Cm(8)
        set_cell_shading(cells[i], COLORS["tbl_hdr"] if r == 0 else "FFFFFF")
        set_cell_margins(cells[i])
        cells[i].text = ""
        run = cells[i].paragraphs[0].add_run(txt)
        style_run(run, size=Pt(12))
doc.add_paragraph()

# ── I. MỤC TIÊU ───────────────────────────────────────────────────────────
add_styled_paragraph(doc, "I. MỤC TIÊU", size=Pt(14), bold=True, color=COLORS["navy"], space_before=8)
add_styled_paragraph(doc, "1. Kiến thức cốt lõi", size=Pt(13), bold=True, color=COLORS["navy2"])

add_math_paragraph(doc, "Sau bài học, học sinh có thể:", size=Pt(13))
bullets = [
    r"Nhận biết được hàm số bậc hai $y = ax^2+bx+c$ ($a \neq 0$); xác định các hệ số $a, b, c$.",
    r"Xác định được tọa độ đỉnh $I(x_0; y_0)$ với $x_0 = \frac{-b}{2a}$ và trục đối xứng.",
    r"Vẽ được đồ thị hàm số bậc hai và lập bảng biến thiên.",
    r"Xác định được giá trị lớn nhất/nhỏ nhất và vận dụng vào bài toán thực tiễn.",
]
for b in bullets:
    p = add_math_paragraph(doc, "•  " + b, size=Pt(13))
    p.paragraph_format.left_indent = Pt(18)

add_styled_paragraph(doc, "2. Năng lực số (NLS) – Chuẩn TT 02/2025/TT-BGDĐT", size=Pt(13), bold=True, color=COLORS["navy2"])
nls_tbl = doc.add_table(rows=2, cols=3)
nls_tbl.autofit = False
nls_data = [
    ("NLS5 · 5.2.NC1b", r"HS dùng GeoGebra vẽ $y=ax^2+bx+c$, kéo thanh trượt $a$ để quan sát chiều biến thiên.", "HĐ2 – Tiết 1"),
    ("NLS6 · 6.1.NC1a", r"HS đặt Prompt cho AI kiểm chứng $x_0 = \frac{-b}{2a}$; ghi lại điểm sai nếu có.", "HĐ3 + HĐ4"),
]
for i, (code, desc, where) in enumerate(nls_data):
    cells = nls_tbl.rows[i].cells
    cells[0].width, cells[1].width, cells[2].width = Cm(3), Cm(9.5), Cm(3.5)
    set_cell_shading(cells[0], "CCFBF1"); set_cell_border(cells[0], "5EEAD4")
    set_cell_margins(cells[0])
    cells[0].text = ""
    r0 = cells[0].paragraphs[0].add_run(code)
    style_run(r0, size=Pt(11), bold=True, color=COLORS["teal"])

    set_cell_border(cells[1], "5EEAD4"); set_cell_margins(cells[1])
    cells[1].text = ""
    p1 = cells[1].paragraphs[0]
    for kind, content in split_mixed_text(desc):
        if kind == "text":
            r = p1.add_run(content); style_run(r, size=Pt(11))
        elif kind == "latex_inline":
            add_latex_to_paragraph(p1, content, display=False)

    set_cell_border(cells[2], "5EEAD4"); set_cell_margins(cells[2])
    cells[2].text = ""
    r2 = cells[2].paragraphs[0].add_run(where)
    style_run(r2, size=Pt(11), italic=True, color=COLORS["gray"])
doc.add_paragraph()

add_styled_paragraph(doc, "3. Phẩm chất", size=Pt(13), bold=True, color=COLORS["navy2"])
for b in ["Trung thực: khai báo rõ khi sử dụng AI.",
          "Chăm chỉ: hoàn thành PHT-03 cá nhân trước khi thảo luận nhóm.",
          "Trách nhiệm: mỗi thành viên giải thích được phần mình đảm nhận."]:
    p = add_styled_paragraph(doc, "•  " + b, size=Pt(13))
    p.paragraph_format.left_indent = Pt(18)

# ── II. THIẾT BỊ ──────────────────────────────────────────────────────────
add_styled_paragraph(doc, "II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU", size=Pt(14), bold=True, color=COLORS["navy"], space_before=12)
add_math_paragraph(doc, "GV: Máy tính, GeoGebra (geogebra.org), máy chiếu; PHT-00/01/03 in sẵn.", size=Pt(13))
add_math_paragraph(doc, "HS: SGK Toán 10 – KNTT, thiết bị số, Google Classroom.", size=Pt(13))

ai_p_tbl = doc.add_table(rows=1, cols=1)
ai_cell = ai_p_tbl.rows[0].cells[0]
ai_cell.width = Cm(16)
set_cell_shading(ai_cell, "EFF6FF"); set_cell_border(ai_cell, "93C5FD", size=6)
set_cell_margins(ai_cell, top=80, bottom=80, left=160, right=120)
ai_cell.text = ""
run = ai_cell.paragraphs[0].add_run(
    '"Tôi tính đỉnh của hàm số y = -x² + 4x - 1 được I(2;3). '
    'Kết quả của tôi đúng không? Nếu sai, chỉ ra bước nào sai. '
    'Đừng giải bài hộ tôi."')
style_run(run, size=Pt(11.5), italic=True, color=RGBColor(0x1E,0x40,0xAF))
doc.add_paragraph()

# ── III. TIẾN TRÌNH DẠY HỌC ──────────────────────────────────────────────
add_styled_paragraph(doc, "III. TIẾN TRÌNH DẠY HỌC", size=Pt(14), bold=True, color=COLORS["navy"], space_before=12)

dq_tbl = doc.add_table(rows=1, cols=1)
dq_cell = dq_tbl.rows[0].cells[0]
dq_cell.width = Cm(16)
set_cell_shading(dq_cell, "FFFBEB"); set_cell_border(dq_cell, "D97706", size=8)
set_cell_margins(dq_cell, top=100, bottom=100, left=160, right=120)
dq_cell.text = ""
p_dq = dq_cell.paragraphs[0]
r1 = p_dq.add_run("Driving Question (DQ): ")
style_run(r1, size=Pt(12.5), bold=True, color=RGBColor(0x92,0x40,0x0E))
for kind, content in split_mixed_text(
    r"Là kỹ sư thiết kế cầu treo tỉnh Bình Thuận, làm thế nào tính chiều cao tối đa $H$ của cây cầu "
    r"hình parabol sao cho tàu cao $6\,m$ qua lại an toàn trên khoảng sông rộng $30\,m$?"):
    if kind == "text":
        r = p_dq.add_run(content); style_run(r, size=Pt(12.5), italic=True, color=RGBColor(0xB9,0x1C,0x1C))
    elif kind == "latex_inline":
        add_latex_to_paragraph(p_dq, content, display=False)
doc.add_paragraph()

def act_header(doc, num, name, time, fill_hex, border_hex):
    t = doc.add_table(rows=1, cols=1)
    c = t.rows[0].cells[0]; c.width = Cm(16)
    set_cell_shading(c, fill_hex); set_cell_border(c, border_hex, size=8)
    set_cell_margins(c, top=100, bottom=100, left=160, right=80)
    c.text = ""
    p = c.paragraphs[0]
    r1 = p.add_run(f"HOẠT ĐỘNG {num}: {name.upper()}  ")
    style_run(r1, size=Pt(13), bold=True, color=COLORS["white"])
    r2 = p.add_run(f"({time})")
    style_run(r2, size=Pt(11), color=RGBColor(0xDB,0xEA,0xFE))
    doc.add_paragraph()

def comp_label(doc, letter, label):
    p = add_styled_paragraph(doc, "", space_before=8, space_after=2)
    r1 = p.add_run(f"{letter}) ")
    style_run(r1, size=Pt(12.5), bold=True, color=COLORS["navy2"])
    r2 = p.add_run(label)
    style_run(r2, size=Pt(12.5), bold=True, color=COLORS["navy2"])

# HĐ1
act_header(doc, 1, "Mở đầu", "10 phút", "1E3A8A", "1E40AF")
comp_label(doc, "a", "Mục tiêu")
add_math_paragraph(doc, "HS nhận ra liên hệ giữa hình dạng parabol thực tiễn và kiến thức sắp học.", size=Pt(12.5))
comp_label(doc, "b", "Nội dung")
add_math_paragraph(doc, "GV chiếu ảnh cây cầu hình parabol và đặt DQ; HS thảo luận cặp đôi 2 phút.", size=Pt(12.5))
comp_label(doc, "c", "Sản phẩm")
add_math_paragraph(doc, "HS viết 1–2 câu trả lời ban đầu vào PHT-00.", size=Pt(12.5))
comp_label(doc, "d", "Tổ chức thực hiện")
add_org_table(doc,
    gv_lines=["Chuyển giao: GV chiếu ảnh, đặt câu hỏi: \"Đường cong này có đặc điểm gì?\"",
              "Kết luận: \"Để trả lời DQ, ta cần nắm tính chất hàm số bậc hai!\""],
    hs_lines=["Thực hiện: HS quan sát, thảo luận cặp đôi.",
              "Báo cáo: 2–3 HS chia sẻ suy nghĩ trước lớp."],
    sp_lines=["Sản phẩm: Lời giải sơ khởi vào PHT-00.",
              "Tiêu chí: ✅ Đạt nếu chỉ ra được dạng đường cong parabol."])
doc.add_paragraph()

# HĐ2
act_header(doc, 2, "Hình thành kiến thức mới", "25 phút", "065F46", "047857")
comp_label(doc, "a", "Mục tiêu")
add_math_paragraph(doc,
    r"HS tự xây dựng được: hệ số $a,b,c$; tọa độ đỉnh $x_0=\frac{-b}{2a}$, $y_0=f(x_0)$; bảng biến thiên.",
    size=Pt(12.5))
comp_label(doc, "b", "Nội dung")
add_math_paragraph(doc, "Kỹ thuật Mảnh ghép — 3 nhóm chuyên gia A/B/C, sau đó ghép nhóm 3 người chia sẻ.", size=Pt(12.5))
add_math_paragraph(doc, r"Nhóm B tính tọa độ đỉnh, kiểm chứng bằng GeoGebra với công thức $x_0 = \frac{-b}{2a}$.", size=Pt(12.5))
comp_label(doc, "c", "Sản phẩm")
add_math_paragraph(doc, "Sơ đồ tư duy A3 tổng hợp 3 nhánh kiến thức.", size=Pt(12.5))
comp_label(doc, "d", "Tổ chức thực hiện")
add_org_table(doc,
    gv_lines=["Chuyển giao: GV chia 3 nhóm chuyên gia, phát PHT-01(A/B/C).",
              "Kết luận: GV chuẩn hóa, nhấn mạnh dấu trừ trong $x_0=\\frac{-b}{2a}$."],
    hs_lines=["Thực hiện: Mỗi nhóm hoàn thành PHT chuyên gia (15').",
              "Báo cáo: Ghép nhóm 3 người, trình bày sơ đồ tư duy."],
    sp_lines=["Sản phẩm: Sơ đồ tư duy A3 hoàn chỉnh.",
              "Tiêu chí: ✅ Đạt nếu đủ 3 nhánh: hệ số, đỉnh, vẽ đồ thị."])
doc.add_paragraph()

# HĐ3
act_header(doc, 3, "Luyện tập", "25 phút", "4A1D96", "6D28D9")
comp_label(doc, "a", "Mục tiêu")
add_math_paragraph(doc, "Từng HS vận dụng công thức tọa độ đỉnh để giải bài tập theo mức độ phân hóa.", size=Pt(12.5))
comp_label(doc, "b", "Nội dung")
add_math_paragraph(doc, "PHT-03 phân hóa 3 tầng Xanh–Vàng–Đỏ (Phụ lục B).", size=Pt(12.5))
comp_label(doc, "c", "Sản phẩm")
add_math_paragraph(doc, "PHT-03 cá nhân hoàn thành + phiếu chấm chéo.", size=Pt(12.5))
comp_label(doc, "d", "Tổ chức thực hiện")
add_org_table(doc,
    gv_lines=["Chuyển giao: Phát PHT-03, HS làm cá nhân 15 phút, không trao đổi.",
              "Kết luận: Chiếu đáp án, phân tích 2 lỗi sai phổ biến nhất."],
    hs_lines=["Thực hiện: Làm bài cá nhân, ghi đủ lời giải.",
              "Chấm chéo: Đổi bài, chấm theo đáp án, ghi nhận xét."],
    sp_lines=["Sản phẩm: PHT-03 hoàn thành và phiếu chấm chéo.",
              "Tiêu chí: ✅ Đạt nếu làm đúng >= 70% số câu."])
doc.add_paragraph()

# HĐ4
act_header(doc, 4, "Vận dụng", "30 phút – Tiết 2", "7F1D1D", "B91C1C")
comp_label(doc, "a", "Mục tiêu")
add_math_paragraph(doc, "HS giải quyết Driving Question; sử dụng AI có phê phán.", size=Pt(12.5))
comp_label(doc, "b", "Nội dung")
add_math_paragraph(doc,
    r"Thiết kế cầu parabol có trục đối xứng tại $x=15\,m$, tàu cao $6\,m$ qua được khi $H \geq 6\,m$.",
    size=Pt(12.5))
comp_label(doc, "c", "Sản phẩm")
add_math_paragraph(doc, "Lời giải đầy đủ DQ (nhóm 4 HS) + phiếu khai báo sử dụng AI.", size=Pt(12.5))
comp_label(doc, "d", "Tổ chức thực hiện")
add_org_table(doc,
    gv_lines=["Chuyển giao: Chiếu lại DQ, nhóm 4 HS thảo luận 10 phút.",
              "Kết luận: 2 nhóm trình bày, GV chuẩn hóa lời giải."],
    hs_lines=["Thực hiện: Lập phương trình parabol, tính $H$.",
              "Khai báo AI: Hoàn thành Phiếu khai báo (AI6)."],
    sp_lines=["Sản phẩm: Lời giải DQ nhóm + Phiếu khai báo AI.",
              "Tiêu chí: ✅ Đạt nếu tính đúng chiều cao cầu treo H."])
doc.add_paragraph()

# ── RUBRIC AI (Phụ lục C) ────────────────────────────────────────────────
page_break(doc)
add_styled_paragraph(doc, "PHỤ LỤC C – RUBRIC ĐẠO ĐỨC AI", size=Pt(14), bold=True, color=RGBColor(0x7F,0x1D,0x1D))
rubric_data = [
    ("Khai báo dùng AI", "Không khai báo", "Khai báo nhưng không mô tả", "Khai báo đầy đủ: công cụ + cách dùng"),
    ("Kiểm chứng KQ AI", "Không kiểm tra", "Kiểm tra nhưng không ghi lại", "Ghi rõ bước kiểm chứng; chỉ ra sai nếu có"),
    ("Đóng góp cá nhân", "Toàn bộ do AI", "Một phần cá nhân", "Phần lớn cá nhân; AI chỉ hỗ trợ"),
    ("Phê phán AI", "Chấp nhận 100%", "Biết AI có thể sai", "Chỉ ra điểm sai cụ thể + giải thích"),
]
rb_tbl = doc.add_table(rows=5, cols=4)
rb_tbl.autofit = False
widths = [Cm(3.5), Cm(4), Cm(4), Cm(4.5)]
hdr_row = rb_tbl.rows[0].cells
headers = [("Tiêu chí", "1E3A5F", COLORS["white"]),
           ("Chưa đạt (0đ)", "B91C1C", COLORS["white"]),
           ("Đạt (1đ)", "047857", COLORS["white"]),
           ("Tốt (2đ)", "1E3A8A", COLORS["white"])]
for i, (txt, bg, fg) in enumerate(headers):
    hdr_row[i].width = widths[i]
    set_cell_shading(hdr_row[i], bg); set_cell_margins(hdr_row[i])
    hdr_row[i].text = ""
    r = hdr_row[i].paragraphs[0].add_run(txt)
    style_run(r, size=Pt(11), bold=True, color=fg)

for ri, row_data in enumerate(rubric_data, start=1):
    cells = rb_tbl.rows[ri].cells
    for ci, txt in enumerate(row_data):
        cells[ci].width = widths[ci]
        set_cell_border(cells[ci])
        set_cell_margins(cells[ci])
        cells[ci].text = ""
        r = cells[ci].paragraphs[0].add_run(txt)
        style_run(r, size=Pt(10.5))

doc.add_paragraph()
add_styled_paragraph(doc, "Ngày ______ tháng ______ năm ______", size=Pt(12), italic=True,
    color=COLORS["gray"], align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12)

ky_tbl = doc.add_table(rows=1, cols=3)
ky_tbl.autofit = False
for i, label in enumerate(["GIÁO VIÊN BỘ MÔN", "TỔ TRƯỞNG CHUYÊN MÔN", "HIỆU TRƯỞNG"]):
    c = ky_tbl.rows[0].cells[i]
    c.width = Cm(5.3)
    c.text = ""
    p = c.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(label)
    style_run(r, size=Pt(11.5), bold=True, color=COLORS["navy"])

doc.save('outputs/KHBD_HamSoBacHai_Lop10_PYTHON_OMML.docx')
print("Saved KHBD")
