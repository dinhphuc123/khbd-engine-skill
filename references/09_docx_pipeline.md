# Pipeline xuất .docx tích hợp Equation Editor — docx_builders.py

## Bối cảnh — đã thử Node.js trước khi chọn Python

Một cách tiếp cận trước đó (`kien-truc-su-5512/scripts/latex2docx-math.cjs`)
dùng object model Toán có sẵn của thư viện `docx` npm (MathFraction,
MathRadical, MathSuperScript...) để tự build công thức, gọi Python
`latex2mathml` qua `execSync` làm cầu nối MathML. Cách này khả thi nhưng có
2 hạn chế: (1) phải parse MathML XML thủ công bằng parser tự viết — dễ vỡ
với cấu trúc lồng sâu; (2) tách rời 2 runtime (Node.js gọi Python qua
subprocess) làm pipeline khó debug và chậm hơn.

Bản hiện tại dùng thẳng `mathml2omml` (Python) sinh OMML trực tiếp, đã vá
2 lỗi thư viện đã xác nhận qua đối chiếu schema chính thức — đơn giản hơn,
1 runtime duy nhất, dễ debug và validate.

## Tại sao chuyển sang Python

Phiên bản trước dùng Node.js + thư viện `docx` (pptxgenjs-style), công thức
Toán được giả lập bằng font Cambria Math in nghiêng — KHÔNG phải Equation
Editor thật, GV không double-click sửa được.

Từ bản này, pipeline chuyển hoàn toàn sang **Python + python-docx**, dùng
chung `latex_to_omml.py` để mọi công thức là Equation Editor thật.

## scripts/docx_builders.py — bộ khối xây dựng tái sử dụng

```python
from docx_builders import (
    COLORS,                  # bảng màu chuẩn (Xanh/Vàng/Đỏ, GV/HS, navy...)
    style_run,                # set font/size/bold/italic/color cho 1 run
    add_styled_paragraph,    # đoạn văn thường có style
    add_math_paragraph,      # đoạn văn CÓ THỂ chứa $...$ — DÙNG CHO MỌI NỘI DUNG AI SINH RA
    add_org_table,            # bảng 2 cột GV | HS (Tổ chức thực hiện trong KHBD)
    add_hint_box,             # khung gợi ý màu xanh lá (PHT Xanh)
    add_blank_lines,          # dòng kẻ trống cho HS điền
    set_cell_shading,          # tô màu nền ô bảng
    set_cell_border,           # vẽ viền ô bảng
    set_cell_margins,          # canh lề trong ô bảng
    page_break,                 # ngắt trang
)
```

## ⚠️ Lỗi thứ tự phần tử OOXML — bài học quan trọng

Khi tự dựng XML thô bằng `OxmlElement` + `.append()`, **thứ tự phần tử bên
trong `tcPr`/`pPr` phải đúng schema**, nếu không Word/validator báo lỗi dù
mỗi phần tử riêng lẻ đều hợp lệ. Đã phát hiện và vá 3 lỗi thực tế:

| Container | Lỗi gặp phải | Thứ tự đúng |
|---|---|---|
| `w:tcPr` | `shd` chèn trước `tcBorders` | tcW → tcBorders → shd → tcMar → vAlign |
| `w:tcBorders` | `bottom` chèn trước `left` | top → left → bottom → right |
| `w:tcMar` | `bottom` chèn trước `left` | top → left → bottom → right |
| `w:pPr` | `pBdr` chèn sau `spacing` | pBdr → spacing → ind → jc |

`docx_builders.py` đã có sẵn `_insert_in_order()` và `_insert_in_ppr_order()`
tự động chèn đúng vị trí bất kể thứ tự gọi hàm — **không cần lo việc này
khi dùng các hàm có sẵn**, chỉ cần lưu ý nếu tự thêm `OxmlElement` mới.

## Ví dụ đầy đủ

Xem `examples/generate_khbd_example.py` (KHBD Hàm số bậc hai, 20 công thức)
và `examples/generate_pht_example.py` (PHT 3 màu, 33 công thức) — cả hai đã
pass `scripts/office/validate.py` của skill `docx` (chỉ còn cảnh báo `zoom`
là lỗi baseline có sẵn của `python-docx`, không liên quan).

## Khuôn mẫu dùng cho bài mới

```python
import sys, os
sys.path.insert(0, 'path/to/khbd-engine/scripts')
from docx import Document
from docx_builders import *
from latex_to_omml import add_latex_to_paragraph

doc = Document()
# ... build header, mục tiêu bằng add_math_paragraph (tự nhận $...$) ...
# ... build từng HĐ bằng add_org_table cho phần GV|HS ...
doc.save('output.docx')
```

## Kiểm tra trước khi giao cho GV

```bash
python3 khbd-engine/scripts/validate_docx.py output.docx
```

Bỏ qua cảnh báo duy nhất về `word/settings.xml zoom percent` — đây là lỗi
baseline của `python-docx` xảy ra cả với file trống, không phải lỗi của
pipeline này.
