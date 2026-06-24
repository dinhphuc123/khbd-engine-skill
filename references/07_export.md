# Export Engine — Định dạng xuất

## Lệnh xuất

```
#EXPORT WORD    → KHBD đầy đủ .docx (qua Python pipeline, xem ref/09_docx_pipeline.md)
#EXPORT MD      → Markdown (NotebookLM / Notion / GitHub)
#EXPORT JSON    → JSON schema đầy đủ (xem mẫu dưới) cho tự động hóa
#EXPORT SLIDES  → Storyboard slide (gọi skill math-ppt-design)
```

## Cấu trúc file Word xuất ra

```
Section 1: THÔNG TIN CHUNG
  Header trường · Tổ · GV · Môn · Lớp · Bài · Số tiết · Bộ sách

Section 2: I. MỤC TIÊU
  1. Kiến thức cốt lõi (Ghi bảng)
  2. Năng lực đặc thù Toán (≥2 NL)
  3. Năng lực số + AI (NLS mã + địa chỉ)
  4. Năng lực chung
  5. Phẩm chất

Section 3: II. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU
  GV: máy tính, GeoGebra link, PHT, Rubric AI
  HS: thiết bị số, SGK, Classroom link
  Prompt AI mẫu (đóng khung nổi bật)

Section 4: III. TIẾN TRÌNH DẠY HỌC
  Driving Question (DQ) — đóng khung màu nổi bật
  Mỗi tiết → mỗi hoạt động: Mục tiêu · Nội dung · Sản phẩm · Bảng GV|HS · PHT

Section 5: PHỤ LỤC
  Phụ lục A: PHT-03 phân hóa 3 tầng
  Phụ lục B: Bảng Bloom 6 cấp
  Phụ lục C: Rubric Đạo đức AI (4 tiêu chí, 3 mức)
  Phụ lục D: Phiếu đánh giá đồng cấp
  Trang ký duyệt: GVBM · Tổ trưởng · BGH
```

## JSON Schema — đã kiểm chứng thực tế (khuyến nghị dùng schema này)

> Đây là schema chính thức để build dữ liệu trước khi gọi pipeline Python
> (`scripts/docx_builders.py` + `examples/generate_khbd_example.py`).
> LƯU Ý: mọi `\` trong LaTeX phải escape thành `\\` khi nằm trong chuỗi JSON.
> Công thức Toán viết trong `$...$` ngay trong các trường text — pipeline
> Python (`add_math_paragraph`) tự nhận diện và chuyển thành Equation Editor.

```json
{
  "truong":     "THPT Dân tộc Nội trú tỉnh Bình Thuận",
  "to":         "TOÁN - TIN",
  "giaoVien":   "Nguyễn Văn A",
  "ngaySoan":   "01/09/2025",
  "baiSo":      "3",
  "tenBai":     "Hàm số bậc hai",
  "lop":        "10",
  "sach":       "Kết nối tri thức với cuộc sống",
  "outputFile": "/mnt/user-data/outputs/KHBD_HamSoBacHai_Toan10.docx",

  "dq": "Là kỹ sư thiết kế cầu treo, làm thế nào tính chiều cao tối đa $H$ của cây cầu hình parabol sao cho tàu cao $6\\,m$ qua lại an toàn trên khoảng sông rộng $30\\,m$?",

  "kienThuc": [
    "Nêu được định nghĩa hàm số bậc hai $y = ax^2 + bx + c$ ($a \\neq 0$).",
    "Xác định được đỉnh $I\\left(-\\frac{b}{2a};\\,-\\frac{\\Delta}{4a}\\right)$ và trục đối xứng."
  ],
  "tang1": "Nhận biết được hệ số $a,b,c$; tính được tọa độ đỉnh khi cho sẵn công thức.",
  "tang2": "Lập được bảng biến thiên và vẽ được phác đồ thị từ hàm số cho trước.",
  "tang3": "Tìm được phương trình parabol khi biết đỉnh và 1 điểm; giải bài toán tham số.",

  "nlChung": ["Năng lực tự chủ và tự học: ...", "Năng lực giao tiếp và hợp tác: ..."],
  "nlToan":  ["Năng lực tư duy và lập luận toán học: ...", "Năng lực mô hình hoá toán học: ..."],
  "nlSo": [
    {
      "ma":         "NLS5",
      "mien":       "Giải quyết vấn đề trong môi trường số",
      "bieu_hien":  "HS dùng GeoGebra khám phá $y=ax^2+bx+c$, thay đổi tham số và quan sát parabol.",
      "dia_chi":    "Hoạt động 2 – Tiết 1"
    },
    {
      "ma":         "NLS6",
      "mien":       "Ứng dụng trí tuệ nhân tạo",
      "bieu_hien":  "HS dùng AI kiểm chứng tọa độ đỉnh, ghi lại điểm sai nếu có.",
      "dia_chi":    "Hoạt động 3 + 4"
    }
  ],
  "phamChat":  ["Chăm chỉ: hoàn thành phiếu học tập.", "Trung thực: khai báo dùng AI rõ ràng."],
  "thietBiGV": ["Máy tính, GeoGebra, máy chiếu, PHT-00/01/03 in sẵn, Rubric AI"],
  "thietBiHS": ["SGK, vở ghi, thiết bị số, Google Classroom"],
  "aiPromptMau": "\"Tôi tính đỉnh được I(2;3). Đúng không? Nếu sai, chỉ ra bước sai. Đừng giải hộ tôi.\"",

  "tiet": [
    {
      "so": 1,
      "ten": "Khái niệm và đồ thị hàm số bậc hai",
      "hoatDong": [
        {
          "ten":        "KHỞI ĐỘNG",
          "thoiGian":   "10 phút",
          "mucTieu":    "HS nhận ra liên hệ giữa hình dạng parabol thực tiễn và kiến thức sắp học.",
          "noiDung":    "GV chiếu ảnh cây cầu hình parabol và đặt DQ; HS thảo luận cặp đôi 2 phút.",
          "sanPham":    "HS viết 1–2 câu trả lời ban đầu vào PHT-00.",
          "bloom":      "Cấp 1–2: Nhận diện hình dạng đường cong liên quan đến đồ thị đã học.",
          "nlsTichHop": "",
          "gvRows": [
            "Chuyển giao: GV chiếu ảnh, đặt câu hỏi: \"Đường cong này có đặc điểm gì?\"",
            "Kết luận: \"Để trả lời DQ, ta cần nắm tính chất hàm số bậc hai!\""
          ],
          "hsRows": [
            "Thực hiện: HS quan sát, thảo luận cặp đôi.",
            "Báo cáo: 2–3 HS chia sẻ suy nghĩ trước lớp."
          ],
          "spRows": [
            "Câu trả lời ban đầu trên PHT-00.",
            "Tiêu chí: có suy nghĩ ban đầu, không cần đúng."
          ],
          "phieuHocTap": {
            "tieuDe": "PHT-00: Khởi động",
            "loai":   "ca_nhan",
            "cacMuc": [
              {
                "tieu_de":    "Câu 1:",
                "noi_dung":   "Đường cong cây cầu gợi nhớ đồ thị hàm số nào em đã học?",
                "dong_trong": 2
              }
            ]
          }
        },
        {
          "ten":        "HÌNH THÀNH KIẾN THỨC",
          "thoiGian":   "20 phút",
          "mucTieu":    "HS tự xây dựng được công thức tọa độ đỉnh $x_0=\\frac{-b}{2a}$ và bảng biến thiên.",
          "noiDung":    "Kỹ thuật Mảnh ghép — 3 nhóm chuyên gia A/B/C, ghép nhóm 3 người chia sẻ.",
          "sanPham":    "Sơ đồ tư duy A3 tổng hợp 3 nhánh kiến thức.",
          "bloom":      "Cấp 2–3: Giải thích tại sao $x_0=\\frac{-b}{2a}$ là điểm cực trị.",
          "nlsTichHop": "NLS5: HS dùng GeoGebra thay đổi $a,b,c$ → quan sát và ghi nhận xét vào PHT.",
          "gvRows": [
            "Chuyển giao: GV chia 3 nhóm chuyên gia, phát PHT-01(A/B/C).",
            "Kết luận: GV chuẩn hóa, nhấn mạnh dấu trừ trong $x_0=\\frac{-b}{2a}$."
          ],
          "hsRows": [
            "Thực hiện: Mỗi nhóm hoàn thành PHT chuyên gia (15').",
            "Báo cáo: Ghép nhóm 3 người, trình bày sơ đồ tư duy."
          ],
          "spRows": [
            "Sơ đồ tư duy A3 đầy đủ 3 nhánh.",
            "Tiêu chí: đúng công thức, có ví dụ minh họa."
          ],
          "phieuHocTap": {
            "tieuDe": "PHT-01: Khám phá hàm số bậc hai",
            "loai":   "nhom",
            "cacMuc": [
              {
                "tieu_de":    "Nhóm B — Tọa độ đỉnh:",
                "noi_dung":   "Tính $x_0=\\frac{-b}{2a}$ với $a=-1,b=2$. So sánh với GeoGebra.",
                "dong_trong": 4
              }
            ]
          }
        }
      ]
    }
  ],

  "bloom": [
    { "cap":"1 – Nhớ",       "dongTu":"Nêu, liệt kê",     "cauHoi":"Nêu định nghĩa hàm số bậc hai.", "mucTieu":"Ghi nhớ định nghĩa, điều kiện $a \\neq 0$." },
    { "cap":"2 – Hiểu",      "dongTu":"Giải thích",        "cauHoi":"Giải thích tại sao parabol mở lên khi $a > 0$.", "mucTieu":"Hiểu ý nghĩa hình học của hệ số $a$." },
    { "cap":"3 – Áp dụng",   "dongTu":"Tính, vẽ",          "cauHoi":"Tính đỉnh của $y = 2x^2 - 4x + 3$.", "mucTieu":"Áp dụng công thức đỉnh thành thạo." },
    { "cap":"4 – Phân tích", "dongTu":"So sánh, CM",       "cauHoi":"So sánh đồ thị $y = x^2$ và $y = -x^2 + 2$.", "mucTieu":"Phân tích ảnh hưởng của các hệ số." },
    { "cap":"5 – Đánh giá",  "dongTu":"Nhận xét",          "cauHoi":"Nhận xét lời giải sau đúng hay sai, vì sao?", "mucTieu":"Phản biện, phát hiện lỗi sai." },
    { "cap":"6 – Sáng tạo",  "dongTu":"Đề xuất, thiết kế", "cauHoi":"Thiết kế bài toán thực tế dùng $y = ax^2 + bx + c$.", "mucTieu":"Kết nối thực tiễn, sáng tạo bài toán." }
  ],

  "rubricAI": true,
  "validated": true,
  "score": "11/11"
}
```

### Trường `phieuHocTap` — cấu trúc PHT chuẩn

```
phieuHocTap:
  tieuDe:  "Tên ngắn gọn của PHT"
  loai:    "ca_nhan" | "nhom"
  cacMuc:
    - tieu_de:    "Câu 1:"
      noi_dung:   "Câu hỏi — dùng $LaTeX$ cho công thức"
      dong_trong: 3   # số dòng kẻ trống để HS điền lời giải
```

| Pha | Loại PHT | Kiểu câu hỏi |
|---|---|---|
| Khởi động | `ca_nhan` | Điền khuyết, Đúng/Sai, ôn KT nền |
| Hình thành KT | `nhom` | Khám phá, bảng biến thiên, rút kết luận |
| Luyện tập | `ca_nhan` | Bài tập tính toán từ dễ đến khó (3 tầng) |
| Vận dụng | `nhom` | Bài toán thực tế, đề xuất, liên hệ |

**Bắt buộc:** mỗi PHT ít nhất 2 câu hỏi/nhiệm vụ; không thiết kế câu chỉ Có/Không.

### Trường `hoatDong[]` — mỗi hoạt động

```
ten | thoiGian | mucTieu | noiDung | sanPham | bloom | nlsTichHop
gvRows[]  — các bước GV thực hiện (Chuyển giao → Kết luận)
hsRows[]  — các bước HS thực hiện (Thực hiện → Báo cáo)
spRows[]  — mô tả sản phẩm + tiêu chí đánh giá
phieuHocTap — xem cấu trúc ở trên
```

`gvRows`/`hsRows`/`spRows` ánh xạ trực tiếp vào `add_org_table()` của
`docx_builders.py` (xem `ref/09_docx_pipeline.md`).
