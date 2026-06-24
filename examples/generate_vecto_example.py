#!/usr/bin/env python3
"""
KHBD — Tổng và hiệu của hai vectơ — Lớp 10 — Bộ sách Kết nối tri thức
Bản Python xuất file .docx chuẩn Công văn 5512 v3.0, tích hợp Equation Editor THẬT,
mô hình lớp học đảo ngược (Flipped Classroom) + phiếu KWLH, tích hợp NLS và Đạo đức AI.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from docx_builders import (
    COLORS, style_run, add_styled_paragraph, add_math_paragraph,
    add_org_table, add_blank_lines, set_cell_shading, set_cell_border,
    set_cell_margins, page_break
)
from latex_to_omml import add_latex_to_paragraph, split_mixed_text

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
add_styled_paragraph(doc, "BÀI 8: TỔNG VÀ HIỆU CỦA HAI VECTƠ", size=Pt(17), bold=True,
    color=COLORS["navy2"], align=WD_ALIGN_PARAGRAPH.CENTER, space_after=14)

info_tbl = doc.add_table(rows=2, cols=2)
info_tbl.autofit = False
for r, (a, b) in enumerate([("Môn học: Toán", "Lớp: 10 (DTNT)"),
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
add_styled_paragraph(doc, "1. Kiến thức cốt lõi (3 tầng Bloom)", size=Pt(13), bold=True, color=COLORS["navy2"])

add_math_paragraph(doc, "Sau bài học này, học sinh có thể:", size=Pt(13))
bullets = [
    r"TẦNG 1 (Nhớ - Hiểu): Phát biểu được định nghĩa tổng và hiệu của hai vectơ; nhận biết được quy tắc ba điểm, quy tắc hình bình hành, tính chất vectơ đối, trung điểm đoạn thẳng và trọng tâm tam giác.",
    r"TẦNG 2 (Áp dụng): Thực hiện được các phép toán cộng, trừ vectơ; áp dụng quy tắc ba điểm và quy tắc hình bình hành để rút gọn các biểu thức vectơ đơn giản: $\vec{AB} + \vec{BC} = \vec{AC}$ và $\vec{OB} - \vec{OA} = \vec{AB}$.",
    r"TẦNG 3 (Phân tích - Vận dụng): Vận dụng được kiến thức vectơ để giải quyết bài toán vật lý thực tế về tổng hợp lực (kéo co, kéo pháo) và tổng hợp vận tốc (thuyền xuôi/ngược dòng hoặc vượt sông).",
]
for b in bullets:
    p = add_math_paragraph(doc, "•  " + b, size=Pt(13))
    p.paragraph_format.left_indent = Pt(18)

add_styled_paragraph(doc, "2. Năng lực đặc thù Toán học", size=Pt(13), bold=True, color=COLORS["navy2"])
nl_bullets = [
    r"Tư duy và lập luận toán học (NL1): Chứng minh các đẳng thức vectơ cơ bản, giải thích quy tắc hiệu và tính chất trung điểm, trọng tâm.",
    r"Mô hình hóa toán học (NL2): Thiết lập biểu diễn vectơ cho bài toán kéo co (hai lực cân bằng) và chuyển động của thuyền trên dòng sông chịu ảnh hưởng của vận tốc dòng nước.",
    r"Giải quyết vấn đề toán học (NL3): Tính toán độ dài vectơ tổng và hiệu trong các cấu hình hình học cơ bản (tam giác đều, hình vuông, hình chữ nhật).",
]
for b in nl_bullets:
    p = add_math_paragraph(doc, "•  " + b, size=Pt(13))
    p.paragraph_format.left_indent = Pt(18)

add_styled_paragraph(doc, "3. Năng lực số (NLS) & Tích hợp AI — TT 02/2025/TT-BGDĐT", size=Pt(13), bold=True, color=COLORS["navy2"])
nls_tbl = doc.add_table(rows=3, cols=3)
nls_tbl.autofit = False
nls_data = [
    ("NLS5 · 5.3.NC1a\n(Tiết 1)", r"HS sử dụng máy chiếu giáo viên quan sát mô phỏng GeoGebra động để trực quan hóa quy tắc ba điểm và quy tắc hình bình hành (sự dịch chuyển và ghép nối các vectơ).", "HĐ2 — Tiết 1"),
    ("NLS2 · 2.4.NC1a\n(Tiết 2)", r"HS hợp tác nhóm làm việc với bảng in kết quả mô phỏng PhET Vector/GeoGebra để phân tích hợp lực kéo pháo và lực kéo co trong thế cân bằng.", "HĐ4 — Tiết 2"),
    ("AI3 · Phản biện AI\n(Cả 2 tiết)", r"HS đối chiếu kết quả làm bài cá nhân với bảng đáp án do AI tạo ra (được GV in sẵn trên PHT-03), chỉ ra bước sai hoặc lập luận thiếu chặt chẽ của AI.", "HĐ3 — Tiết 1 & 2"),
]
for i, (code, desc, where) in enumerate(nls_data):
    cells = nls_tbl.rows[i].cells
    cells[0].width, cells[1].width, cells[2].width = Cm(3), Cm(9.5), Cm(3.5)
    set_cell_shading(cells[0], "CCFBF1"); set_cell_border(cells[0], "5EEAD4")
    set_cell_margins(cells[0])
    cells[0].text = ""
    r0 = cells[0].paragraphs[0].add_run(code)
    style_run(r0, size=Pt(10.5), bold=True, color=COLORS["teal"])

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

add_styled_paragraph(doc, "4. Phẩm chất chủ yếu", size=Pt(13), bold=True, color=COLORS["navy2"])
for b in ["Trung thực: Tự chấm chéo đúng đáp án; ghi rõ và khai báo khi tham khảo câu trả lời của AI.",
          "Chăm chỉ: Chủ động tự xem video bài giảng lý thuyết tại phòng máy của trường và hoàn thành cột K, W của phiếu KWLH trước giờ học.",
          "Trách nhiệm: Tích cực tham gia hoạt động thảo luận nhóm chuyên gia và đóng góp vào sản phẩm chung của nhóm."]:
    p = doc.add_paragraph()
    r = p.add_run("•  " + b)
    style_run(r, size=Pt(13))
    p.paragraph_format.left_indent = Pt(18)

# ── II. THIẾT BỊ ──────────────────────────────────────────────────────────
add_styled_paragraph(doc, "II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU", size=Pt(14), bold=True, color=COLORS["navy"], space_before=12)
add_math_paragraph(doc, "GV: Máy tính, máy chiếu; phần mềm GeoGebra mô phỏng động quy tắc vectơ; Phiếu KWLH, PHT-00, PHT-03 (Xanh-Vàng-Đỏ) in sẵn.", size=Pt(13))
add_math_paragraph(doc, "HS: Vở ghi, SGK Toán 10 (KNTT); Phiếu học tập KWLH đã điền phần K và W ở nhà sau khi xem video hướng dẫn.", size=Pt(13))

ai_p_tbl = doc.add_table(rows=1, cols=1)
ai_cell = ai_p_tbl.rows[0].cells[0]
ai_cell.width = Cm(16)
set_cell_shading(ai_cell, "EFF6FF"); set_cell_border(ai_cell, "93C5FD", size=6)
set_cell_margins(ai_cell, top=80, bottom=80, left=160, right=120)
ai_cell.text = ""
run = ai_cell.paragraphs[0].add_run(
    'Prompt AI mẫu in trên phiếu học tập để học sinh đối chiếu phản biện (AI3):\n'
    '"Tôi muốn rút gọn biểu thức vectơ AB - CD + BC - DA. '
    'AI hãy giải bài này từng bước. Nếu có lỗi sai hoặc cách làm chưa tối ưu, tôi sẽ tự chỉ ra."')
style_run(run, size=Pt(11), italic=True, color=RGBColor(0x1E,0x40,0xAF))
doc.add_paragraph()

# ── III. TIẾN TRÌNH DẠY HỌC ──────────────────────────────────────────────
add_styled_paragraph(doc, "III. TIẾN TRÌNH DẠY HỌC", size=Pt(14), bold=True, color=COLORS["navy"], space_before=12)

# Thiết lập Driving Question cho bài học
dq_tbl = doc.add_table(rows=1, cols=1)
dq_cell = dq_tbl.rows[0].cells[0]
dq_cell.width = Cm(16)
set_cell_shading(dq_cell, "FFFBEB"); set_cell_border(dq_cell, "D97706", size=8)
set_cell_margins(dq_cell, top=100, bottom=100, left=160, right=120)
dq_cell.text = ""
p_dq = dq_cell.paragraphs[0]
r1 = p_dq.add_run("Driving Question (DQ) — Sợi chỉ đỏ:\n")
style_run(r1, size=Pt(12.5), bold=True, color=RGBColor(0x92,0x40,0x0E))
for kind, content in split_mixed_text(
    r"Làm thế nào một con thuyền xuất phát từ bờ sông bên này có thể đi vuông góc sang bờ sông bên kia "
    r"khi chịu tác dụng của vận tốc riêng và vận tốc dòng nước? Cần giữ lái tạo góc bao nhiêu so với bờ sông "
    r"để thuyền cập bến đúng vị trí đối diện một cách nhanh nhất?"):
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

# ══════════════════════════════════════════════════════════════════════════
# TIẾT 1: PHÉP CỘNG HAI VECTƠ (ĐỊNH NGHĨA, QUY TẮC 3 ĐIỂM, HÌNH BÌNH HÀNH)
# ══════════════════════════════════════════════════════════════════════════
add_styled_paragraph(doc, "TIẾT 1: PHÉP CỘNG HAI VECTƠ", size=Pt(14), bold=True, color=COLORS["navy"], space_before=12)

# ── HOẠT ĐỘNG 1: KHỞI ĐỘNG (7 phút) ──────────────────────────────────────
act_header(doc, 1, "Kích hoạt & Kiểm tra chuẩn bị (Mô hình KWLH)", "7 phút", "1E3A8A", "1E40AF")
comp_label(doc, "a", "Mục tiêu")
add_math_paragraph(doc, "Kiểm tra việc tự học qua video lý thuyết ở nhà của học sinh; ôn tập các khái niệm nền tảng về độ dài và hướng của vectơ.", size=Pt(12.5))
comp_label(doc, "b", "Nội dung")
add_math_paragraph(doc, "HS chia sẻ nhanh cột K (Nhớ lại hướng, độ dài vectơ) và cột W (Muốn tìm hiểu phép cộng vectơ thực hiện như thế nào). GV chiếu bài toán dẫn dắt về chuyển động của thuyền.", size=Pt(12.5))
comp_label(doc, "c", "Sản phẩm")
add_math_paragraph(doc, "Cột K và W được điền đầy đủ trên Phiếu KWLH cá nhân của học sinh.", size=Pt(12.5))
comp_label(doc, "d", "Tổ chức thực hiện")
add_org_table(doc,
    gv_lines=["Chuyển giao: GV yêu cầu HS nộp Phiếu KWLH. GV hỏi: \"Hai vectơ cùng hướng khác gì ngược hướng? Định nghĩa vectơ tự do?\"",
              "Kết luận: GV nhận xét sự chuẩn bị tự học của HS; nhấn mạnh các khái niệm nền tảng để chuẩn bị học quy tắc cộng."],
    hs_lines=["Thực hiện: HS chuẩn bị sẵn phiếu học tập KWLH của mình và trả lời các câu hỏi nhanh.",
              "Báo cáo: 2 HS chia sẻ mong muốn tìm hiểu ở cột W (Cộng vectơ có giống cộng hai số thông thường không?)."],
    sp_lines=["Sản phẩm: Phiếu KWLH có điền cột K, W.",
              "Tiêu chí: ✅ Đạt nếu chỉ ra được khái niệm cùng hướng/ngược hướng ở cột K."])
doc.add_paragraph()

# ── HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC MỚI (18 phút) ────────────────────────
act_header(doc, 2, "Khám phá Định nghĩa & Quy tắc cộng vectơ", "18 phút", "065F46", "047857")
comp_label(doc, "a", "Mục tiêu")
add_math_paragraph(doc, r"HS tự xây dựng định nghĩa tổng hai vectơ, quy tắc ba điểm $\vec{AB} + \vec{BC} = \vec{AC}$ và quy tắc hình bình hành $\vec{AB} + \vec{AD} = \vec{AC}$.", size=Pt(12.5))
comp_label(doc, "b", "Nội dung")
add_math_paragraph(doc, "Hoạt động nhóm (Kỹ thuật Mảnh ghép): Lớp chia làm các nhóm chuyên gia thảo luận PHT-01. GV chiếu mô phỏng động GeoGebra (NLS5) để trực quan hóa việc ghép nối các vectơ liên tiếp.", size=Pt(12.5))
comp_label(doc, "c", "Sản phẩm")
add_math_paragraph(doc, "Bài trình bày kết quả nhóm chuyên gia. Phiếu KWLH bắt đầu được điền ở cột L (Learned).", size=Pt(12.5))
comp_label(doc, "d", "Tổ chức thực hiện")
add_org_table(doc,
    gv_lines=["Chuyển giao: GV chia nhóm, phát PHT-01. Trình chiếu mô phỏng cách dịch chuyển vectơ bằng GeoGebra.",
              "Kết luận: GV chuẩn hóa định nghĩa: tổng của hai vectơ là một vectơ, nhấn mạnh quy tắc ba điểm và quy tắc hình bình hành."],
    hs_lines=["Thực hiện: HS làm việc nhóm chuyên gia, thảo luận quy tắc ghép vectơ.",
              "Báo cáo: Đại diện nhóm trình bày cách áp dụng quy tắc ba điểm và quy tắc hình bình hành."],
    sp_lines=["Sản phẩm: Kết quả bài thảo luận PHT-01 nhóm.",
              "Tiêu chí: ✅ Đạt nếu phát biểu và vẽ hình đúng mô tả quy tắc ba điểm và hình bình hành."])
doc.add_paragraph()

# ── HOẠT ĐỘNG 3: LUYỆN TẬP (12 phút) ──────────────────────────────────────
act_header(doc, 3, "Luyện tập phép cộng vectơ", "12 phút", "4A1D96", "6D28D9")
comp_label(doc, "a", "Mục tiêu")
add_math_paragraph(doc, "Rèn luyện kỹ năng áp dụng quy tắc ba điểm và quy tắc hình bình hành để rút gọn các biểu thức tổng vectơ cơ bản.", size=Pt(12.5))
comp_label(doc, "b", "Nội dung")
add_math_paragraph(doc, "Làm bài tập cá nhân phân hóa PHT-03 (phần phép cộng): Rút gọn biểu thức tổng vectơ, tính độ dài vectơ tổng của hai vectơ cùng phương hoặc vuông góc.", size=Pt(12.5))
comp_label(doc, "c", "Sản phẩm")
add_math_paragraph(doc, "Bài làm PHT-03 phép cộng của cá nhân học sinh được chấm chéo lẫn nhau.", size=Pt(12.5))
comp_label(doc, "d", "Tổ chức thực hiện")
add_org_table(doc,
    gv_lines=["Chuyển giao: GV giao bài tập cá nhân trong PHT-03, yêu cầu làm việc độc lập 8 phút.",
              "Kết luận: GV chiếu đáp án, gọi HS giải thích cách chèn điểm khi rút gọn."],
    hs_lines=["Thực hiện: HS tính toán độc lập, sau đó đổi vở chấm chéo theo hướng dẫn.",
              "Báo cáo: HS báo cáo kết quả và giải thích quy trình rút gọn."],
    sp_lines=["Sản phẩm: PHT-03 phép cộng cá nhân có điểm chấm chéo.",
              "Tiêu chí: ✅ Đạt nếu rút gọn đúng các biểu thức cơ bản có dạng $\\vec{AB} + \\vec{BC} + \\vec{CD}$."])
doc.add_paragraph()

# ── HOẠT ĐỘNG 4: VẬN DỤNG (8 phút) ────────────────────────────────────────
act_header(doc, 4, "Vận dụng tổng vectơ biểu diễn hợp lực", "8 phút", "7F1D1D", "B91C1C")
comp_label(doc, "a", "Mục tiêu")
add_math_paragraph(doc, "Vận dụng phép cộng vectơ để giải quyết bài toán biểu diễn hợp lực tác dụng lên một vật trong chuyển động thực tế cùng phương.", size=Pt(12.5))
comp_label(doc, "b", "Nội dung")
add_math_paragraph(doc, "Nhóm thảo luận: Biểu diễn lực tác dụng lên một con thuyền đang xuôi dòng sông chịu ảnh hưởng song song của lực kéo động cơ và lực đẩy của dòng nước.", size=Pt(12.5))
comp_label(doc, "c", "Sản phẩm")
add_math_paragraph(doc, "Hình vẽ biểu diễn lực và hệ thức vectơ tổng hợp trên bảng phụ nhóm.", size=Pt(12.5))
comp_label(doc, "d", "Tổ chức thực hiện")
add_org_table(doc,
    gv_lines=["Chuyển giao: GV nêu bài toán: Lực động cơ $\\vec{F}_1$ và lực nước chảy $\\vec{F}_2$ cùng hướng. Hãy biểu diễn lực tổng hợp $\\vec{F} = \\vec{F}_1 + \\vec{F}_2$ và so sánh độ lớn.",
              "Kết luận: Chốt lại quy tắc cộng vectơ cùng hướng: độ lớn cộng trực tiếp."],
    hs_lines=["Thực hiện: HS vẽ hình biểu diễn hai lực kế tiếp nhau và viết hệ thức vectơ.",
              "Báo cáo: Đại diện nhóm chỉ ra chiều và độ lớn của vectơ hợp lực."],
    sp_lines=["Sản phẩm: Bản vẽ biểu diễn vectơ hợp lực.",
              "Tiêu chí: ✅ Đạt nếu vẽ đúng hướng của vectơ tổng và viết đúng độ lớn $|\\vec{F}| = |\\vec{F}_1| + |\\vec{F}_2|$."])
doc.add_paragraph()


# ══════════════════════════════════════════════════════════════════════════
# TIẾT 2: PHÉP TRỪ VECTƠ, TÍNH CHẤT TRUNG ĐIỂM & TRỌNG TÂM, VẬN DỤNG VỚI AI
# ══════════════════════════════════════════════════════════════════════════
page_break(doc)
add_styled_paragraph(doc, "TIẾT 2: PHÉP TRỪ HAI VECTƠ & VẬN DỤNG THỰC TẾ", size=Pt(14), bold=True, color=COLORS["navy"], space_before=12)

# ── HOẠT ĐỘNG 1: KHỞI ĐỘNG (5 phút) ──────────────────────────────────────
act_header(doc, 1, "Ôn tập phép cộng & Kích hoạt khái niệm vectơ đối", "5 phút", "1E3A8A", "1E40AF")
comp_label(doc, "a", "Mục tiêu")
add_math_paragraph(doc, "Tái hiện kiến thức phép cộng vectơ từ tiết 1; kích hoạt khái niệm hai vectơ ngược hướng, cùng độ lớn để dẫn dắt đến vectơ đối.", size=Pt(12.5))
comp_label(doc, "b", "Nội dung")
add_math_paragraph(doc, "HS trả lời nhanh câu hỏi trắc nghiệm Đúng/Sai liên quan đến tính chất cộng vectơ và nhận biết các vectơ đối trên hình vẽ hình bình hành.", size=Pt(12.5))
comp_label(doc, "c", "Sản phẩm")
add_math_paragraph(doc, "Kết quả trả lời miệng hoặc ghi nhanh trên nháp của học sinh.", size=Pt(12.5))
comp_label(doc, "d", "Tổ chức thực hiện")
add_org_table(doc,
    gv_lines=["Chuyển giao: GV chiếu hình bình hành $ABCD$, yêu cầu chỉ ra các cặp vectơ ngược hướng có độ dài bằng nhau.",
              "Kết luận: GV định nghĩa nhanh vectơ đối của vectơ $\\vec{a}$ ký hiệu là $-\\vec{a}$ và giới thiệu phép trừ."],
    hs_lines=["Thực hiện: HS quan sát hình vẽ và tìm các vectơ đối nhau (ví dụ $\\vec{AB}$ và $\\vec{CD}$).",
              "Báo cáo: HS phát biểu nhanh ý kiến cá nhân."],
    sp_lines=["Sản phẩm: Nhận diện chính xác cặp vectơ đối.",
              "Tiêu chí: ✅ Đạt nếu chỉ ra được $\\vec{AB} = -\\vec{CD}$."])
doc.add_paragraph()

# ── HOẠT ĐỘNG 2: HÌNH THÀNH KIẾN THỨC MỚI (15 phút) ────────────────────────
act_header(doc, 2, "Khám phá Quy tắc trừ & Tính chất vectơ", "15 phút", "065F46", "047857")
comp_label(doc, "a", "Mục tiêu")
add_math_paragraph(doc, r"HS tự xây dựng được quy tắc trừ hai vectơ $\vec{OB} - \vec{OA} = \vec{AB}$, tính chất trung điểm $\vec{IA} + \vec{IB} = \vec{0}$ và tính chất trọng tâm $\vec{GA} + \vec{GB} + \vec{GC} = \vec{0}$.", size=Pt(12.5))
comp_label(doc, "b", "Nội dung")
add_math_paragraph(doc, "Hoạt động nhóm (Kỹ thuật Khăn trải bàn): Thảo luận nhiệm vụ trong PHT-02 để chứng minh quy tắc trừ và biểu diễn trung điểm bằng vectơ. GV hỗ trợ trực quan bằng hình vẽ trên bảng.", size=Pt(12.5))
comp_label(doc, "c", "Sản phẩm")
add_math_paragraph(doc, "Bảng phụ thảo luận nhóm hoàn thành quy tắc trừ và các công thức trung điểm/trọng tâm.", size=Pt(12.5))
comp_label(doc, "d", "Tổ chức thực hiện")
add_org_table(doc,
    gv_lines=["Chuyển giao: GV giao nhiệm vụ nhóm PHT-02. Nhắc nhở quy tắc trừ chính là cộng với vectơ đối: $\\vec{OB} - \\vec{OA} = \\vec{OB} + \\vec{AO} = \\vec{AB}$.",
              "Kết luận: GV chốt công thức quy tắc hiệu, công thức trung điểm và trọng tâm."],
    hs_lines=["Thực hiện: HS làm việc nhóm, viết chứng minh quy tắc trừ lên bảng phụ.",
              "Báo cáo: Đại diện 1 nhóm báo cáo chứng minh quy tắc hiệu."],
    sp_lines=["Sản phẩm: PHT-02 hoàn thành.",
              "Tiêu chí: ✅ Đạt nếu viết đúng hệ thức hiệu $\\vec{OB} - \\vec{OA} = \\vec{AB}$."])
doc.add_paragraph()

# ── HOẠT ĐỘNG 3: LUYỆN TẬP (15 phút) ──────────────────────────────────────
act_header(doc, 3, "Luyện tập phép trừ & Phản biện AI", "15 phút", "4A1D96", "6D28D9")
comp_label(doc, "a", "Mục tiêu")
add_math_paragraph(doc, "Củng cố phép trừ và biến đổi đẳng thức vectơ; luyện năng lực số phê phán AI (AI3) thông qua việc phân tích lời giải in sẵn.", size=Pt(12.5))
comp_label(doc, "b", "Nội dung")
add_math_paragraph(doc, "Làm bài tập cá nhân rút gọn biểu thức hiệu vectơ. Phản biện lời giải của AI in trên phiếu (AI giải sai do cộng trực tiếp độ dài các vectơ không cùng phương).", size=Pt(12.5))
comp_label(doc, "c", "Sản phẩm")
add_math_paragraph(doc, "Phiếu làm bài cá nhân PHT-03 (phần hiệu) + nhận xét lỗi sai của AI.", size=Pt(12.5))
comp_label(doc, "d", "Tổ chức thực hiện")
add_org_table(doc,
    gv_lines=["Chuyển giao: GV giao HS làm phần phép trừ trên PHT-03. Yêu cầu quan sát hộp lời giải AI.",
              "Kết luận: GV khen ngợi các HS chỉ ra đúng lỗi sai của AI (AI nhầm lẫn giữa độ dài vectơ tổng và tổng độ dài)."],
    hs_lines=["Thực hiện: HS làm việc cá nhân, tìm lỗi sai của AI (bước $|\\vec{w}| = |\\vec{AB}| + |\\vec{AD}| + |\\vec{AC}|$).",
              "Báo cáo: HS giải thích tại sao không được cộng độ dài trực tiếp khi các vectơ không cùng hướng."],
    sp_lines=["Sản phẩm: Đoạn viết phản biện AI.",
              "Tiêu chí: ✅ Đạt nếu chỉ ra đúng lỗi sai và ghi lại lời giải đúng."])
doc.add_paragraph()

# ── HOẠT ĐỘNG 4: VẬN DỤNG (10 phút) ──────────────────────────────────────
act_header(doc, 4, "Vận dụng giải quyết Driving Question", "10 phút", "7F1D1D", "B91C1C")
comp_label(doc, "a", "Mục tiêu")
add_math_paragraph(doc, "Giải quyết Driving Question đặt ra ở đầu bài học, biểu diễn và giải bài toán vận tốc thực của thuyền bằng hệ thức lượng.", size=Pt(12.5))
comp_label(doc, "b", "Nội dung")
add_math_paragraph(doc, r"Giải quyết DQ: Thuyền qua sông rộng $30\,m$ với vận tốc riêng là $\vec{v}_r$ ($4\,km/h$), vận tốc dòng nước là $\vec{v}_n$ ($2\,km/h$). Tìm góc lái $\alpha$ so với bờ sông để thuyền đi vuông góc sang bờ bên kia. Sử dụng bảng in kết quả mô phỏng GeoGebra (NLS2) để hỗ trợ tính toán.", size=Pt(12.5))
comp_label(doc, "c", "Sản phẩm")
add_math_paragraph(doc, "Lời giải chi tiết và hình vẽ biểu diễn tam giác vectơ vận tốc trên bảng phụ nhóm.", size=Pt(12.5))
comp_label(doc, "d", "Tổ chức thực hiện")
add_org_table(doc,
    gv_lines=["Chuyển giao: GV yêu cầu các nhóm mô hình hóa vận tốc thực của thuyền $\\vec{v} = \\vec{v}_r + \\vec{v}_n$ vuông góc với bờ sông.",
              "Kết luận: GV chuẩn hóa lời giải: Áp dụng hệ thức lượng $\\cos \\alpha = \\frac{v_n}{v_r} = \\frac{2}{4} = 0.5 \\Rightarrow \\alpha = 60^\\circ$."],
    hs_lines=["Thực hiện: Các nhóm thảo luận vẽ hình, tìm tam giác vuông chứa các vectơ vận tốc và tính góc lái.",
              "Báo cáo: Đại diện nhóm vẽ hình lên bảng và trình bày kết quả."],
    sp_lines=["Sản phẩm: Lời giải DQ hoàn chỉnh.",
              "Tiêu chí: ✅ Đạt nếu tính đúng góc lái $\\alpha = 60^\\circ$."])
doc.add_paragraph()
doc.add_paragraph()

# ── BÀI TẬP VỀ NHÀ (5W1H-RM) ──────────────────────────────────────────────
add_styled_paragraph(doc, "IV. BÀI TẬP VỀ NHÀ (Khung 5W1H-RM)", size=Pt(14), bold=True, color=COLORS["navy"], space_before=12)

btvn_tbl = doc.add_table(rows=8, cols=2)
btvn_tbl.autofit = False
btvn_data = [
    ("What (Nhiệm vụ)", "Làm bài tập 4.6 và 4.8 trang 54 SGK Kết nối tri thức. Vẽ hình và biểu diễn các vectơ tổng/hiệu rõ ràng."),
    ("Where (Công cụ)", "HS làm vào vở bài tập giấy. Có thể sử dụng máy tính phòng máy của trường để xem lại mô phỏng GeoGebra nếu cần vẽ hình bình hành."),
    ("Why (Ý nghĩa)", "Củng cố quy tắc ba điểm và quy tắc hình bình hành để giải quyết các bài toán chứng minh hình học cơ bản."),
    ("Who (Đối tượng)", "Mỗi học sinh thực hiện độc lập (Cá nhân)."),
    ("When (Hạn nộp)", "Nộp vào đầu giờ học của tiết tiếp theo."),
    ("How (Hình thức)", "Nộp vở bài tập giấy trực tiếp cho lớp trưởng để tổng hợp cho giáo viên."),
    ("Result (Sản phẩm)", "Lời giải chi tiết và hình vẽ biểu diễn chính xác các vectơ trong vở bài tập."),
    ("Measure (Đánh giá)", "✅ Đạt nếu làm đúng bài 4.6 (chứng minh cơ bản) và vẽ được hình bài 4.8."),
]
for r, (field, desc) in enumerate(btvn_data):
    cells = btvn_tbl.rows[r].cells
    cells[0].width, cells[1].width = Cm(4), Cm(12)
    set_cell_shading(cells[0], COLORS["tbl_hdr"])
    set_cell_border(cells[0]); set_cell_border(cells[1])
    set_cell_margins(cells[0]); set_cell_margins(cells[1])
    
    cells[0].text = ""; cells[1].text = ""
    r0 = cells[0].paragraphs[0].add_run(field)
    style_run(r0, size=Pt(11.5), bold=True, color=COLORS["navy"])
    
    p1 = cells[1].paragraphs[0]
    for kind, content in split_mixed_text(desc):
        if kind == "text":
            r = p1.add_run(content); style_run(r, size=Pt(11.5))
        elif kind == "latex_inline":
            add_latex_to_paragraph(p1, content, display=False)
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

output_path = 'outputs/KHBD_TongVaHieuHaiVecto_Lop10_KNTT.docx'
try:
    doc.save(output_path)
    print(f"Saved KHBD Vector to {output_path}")
except PermissionError:
    import time
    backup_path = f'outputs/KHBD_TongVaHieuHaiVecto_Lop10_KNTT_{int(time.time())}.docx'
    doc.save(backup_path)
    print(f"WARNING: Cannot write to {output_path} (file might be open in Word).")
    print(f"Saved fallback copy to: {backup_path}")
