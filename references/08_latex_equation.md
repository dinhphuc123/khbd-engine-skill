# LaTeX → Equation Editor — Hướng dẫn dùng scripts/latex_to_omml.py

## Mục đích

Chèn công thức LaTeX vào file .docx dưới dạng **Office Math (OMML) thật sự**
— không phải ảnh, không phải text font nghiêng giả lập — mà là object
Equation Editor chuẩn của Word, người dùng double-click vào để sửa tiếp
được ngay trong Word.

```
LaTeX  --(latex2mathml)-->  MathML  --(mathml2omml + repair)-->  OMML  --> .docx
```

## Cài đặt

```bash
pip install latex2mathml mathml2omml --break-system-packages
```

## 3 hàm chính

```python
from latex_to_omml import add_latex_to_paragraph, add_mixed_content_to_doc, latex_run

# 1. Chèn 1 công thức vào 1 paragraph có sẵn (inline hoặc display)
add_latex_to_paragraph(paragraph, r"x_0 = \frac{-b}{2a}", display=False)

# 2. Chèn 1 công thức riêng dòng, căn giữa (display=True)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_latex_to_paragraph(p, r"\Delta = b^2 - 4ac", display=True)

# 3. TIỆN NHẤT — tự động parse đoạn text trộn $...$ và $$...$$
add_mixed_content_to_doc(doc,
    r"Cho hàm số $f(x) = -x^2+2x+3$ có $a=-1$, hệ số góc tại đỉnh là "
    r"$$x_0 = 1$$ và giá trị lớn nhất $y_{max}=4$.",
    run_kwargs={"size": Pt(13)})
```

`add_mixed_content_to_doc` là lựa chọn khuyến nghị khi nội dung do AI sinh ra
(ví dụ output từ #BUILD trong KHBD Engine) — không cần parse thủ công, cứ để
nguyên `$...$` (inline) và `$$...$$` hoặc `\[...\]` (display) trong chuỗi text,
hàm tự tách và chèn đúng loại.

## Quan trọng — Đọc trước khi dùng

1. **safe=True (mặc định):** nếu 1 công thức LaTeX bị lỗi cú pháp hoặc dùng
   ký hiệu chưa hỗ trợ, hệ thống tự động chèn text `[công_thức_gốc]` in
   nghiêng Cambria Math thay vì làm crash toàn bộ quá trình xuất file.
   Dùng `safe=False` khi đang debug để thấy lỗi thật.

2. **Giới hạn kiểm thử bằng LibreOffice headless:** nếu bạn dùng
   `soffice --headless --convert-to pdf` để xem trước, công thức có thể
   hiện TRỐNG (không phải lỗi của file — đã xác nhận ngay cả file do
   Pandoc sinh ra cũng bị y hệt trong môi trường headless này). File vẫn
   đúng chuẩn OOXML và sẽ hiển thị bình thường khi mở bằng Microsoft Word
   thật (desktop / Word Online / Word mobile). Để kiểm tra đúng, dùng
   `python3 khbd-engine/scripts/validate_docx.py file.docx`
   — đây là validator schema chính thức, không phụ thuộc rendering.

3. **2 lỗi đã vá sẵn (transparent với người dùng):**
   - `\sqrt{...}` (căn không chỉ số): thư viện gốc thiếu thẻ `<m:deg>`
     bắt buộc → đã tự động vá, không cần làm gì thêm.
   - `\vec{...}`, `\overrightarrow{...}`, `\overline{...}` có mũi tên:
     thư viện gốc sinh tag đóng sai tên → đã tự động vá.

## Ký hiệu đã kiểm thử (Toán THPT)

```
Đại số:    \frac{}{}  x^2  x_1  \sqrt{}  \sqrt[3]{}  \Delta
Phương trình: \pm  \leq  \geq  \neq
Tổ hợp xác suất: \binom{n}{k}  P(A|B)  \cap  \cup  \emptyset
Giải tích:  \sum_{}^{}  \int_{}^{}  \lim_{x \to}
Hình học:   \vec{}  \overrightarrow{}  \overline{}
Hệ phương trình: \begin{cases}...\end{cases}
Hy Lạp:    \alpha \beta \gamma \Delta
Logic:     \forall  \exists  \in  \mathbb{R}
```

## Dùng trong KHBD Engine

Khi soạn KHBD (`#BUILD`) hoặc PHT (`#PHT`), thay vì viết công thức bằng
font Cambria Math italic giả lập như các phiên bản trước, dùng:

```python
import sys
sys.path.insert(0, '/path/to/khbd-engine/scripts')
from latex_to_omml import add_mixed_content_to_doc

add_mixed_content_to_doc(doc, noi_dung_cau_hoi, run_kwargs={"size": Pt(13)})
```

cho MỌI đoạn text có chứa công thức — đảm bảo giáo viên có thể double-click
sửa công thức ngay trong Word thay vì phải gõ lại từ đầu.

## Quick test / debug nhanh

```bash
python3 scripts/latex_to_omml.py "x_0 = \frac{-b}{2a}"
# In ra XML OMML để kiểm tra bằng mắt
```
