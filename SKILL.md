---
name: khbd-engine
description: >
  Soan KHBD mon Toan THPT: Backward Design + Gian giao 4 Tram, chuan CV
  5512, tich hop NLS (TT 02/2025) va Nang luc AI (AI1-AI6), Driving
  Question PrBL, lop hoc dao nguoc Flipped Classroom + phieu KWLH. Xuat
  Word voi Equation Editor that (LaTeX→OMML). OBSERVE phan tu sau tiet.
  LUON kich hoat khi gap: "soan giao an", "ke hoach bai day", "KHBD",
  "soan bai", "bai soan", "5512", "giao an chuan", "backward design",
  "thiet ke nguoc", "gian giao 4 tram", "diem A diem B", "output truoc",
  "HS lam duoc gi", "4 hoat dong", "khoi dong hinh thanh luyen tap van
  dung", "nang luc so", "NLS", "tich hop AI", "prompt AI hoc sinh",
  "rubric dao duc AI", "Driving Question", "DQ PrBL", "soi chi do",
  "lop hoc dao nguoc", "flipped classroom", "phieu KWLH", "nhat ky tiet
  day", "OBSERVE", "dieu chinh KHBD", "muc tieu noi dung san pham to
  chuc thuc hien". Kich hoat khi GV upload SGK va noi "soan cho toi bai
  nay", "day xong roi co gi sua khong", "tiet nay khong on lam".
---

# Kiến Trúc Sư Dạy Học × CV 5512 v3.0 — Toán THPT

## Overview
Skill này hỗ trợ thiết kế Kế hoạch bài dạy (KHBD) chuẩn Công văn 5512 môn Toán THPT theo phương pháp thiết kế ngược (Backward Design), xây dựng Giàn giáo 4 Trạm học tập, tích hợp Năng lực số (NLS) theo Thông tư 02/2025/TT-BGDĐT và Năng lực AI (AI1-AI6). Skill cũng hỗ trợ xuất bản ra file Word (.docx) chứa công thức toán học dưới dạng Equation Editor thực thụ (OMML) thay vì các ký tự giả lập.

## Dependencies
- **python-docx** (>=1.1.0): Đọc và ghi tệp tin Word (.docx).
- **latex2mathml** (>=3.7.0): Chuyển đổi LaTeX sang MathML.
- **mathml2omml** (>=0.0.2): Chuyển đổi MathML sang Office Math Markup Language (OMML).
- **lxml** (>=4.9.0): Xử lý XML cấu trúc tài liệu Word.
- **math-worksheet-design-system**: Skill liên quan dùng thiết kế Phiếu học tập (PHT) và Sơ đồ tư duy.

## Quick Start
1. Đảm bảo cài đặt đầy đủ các thư viện phụ thuộc:
   ```bash
   uv pip install python-docx latex2mathml mathml2omml lxml --break-system-packages
   ```
2. Chạy thử ví dụ xuất file KHBD Hàm số bậc hai lớp 10:
   ```bash
   uv run examples/generate_khbd_example.py
   ```
3. Xác minh tính toàn vẹn của tệp xuất ra:
   ```bash
   uv run scripts/validate_docx.py outputs/KHBD_HamSoBacHai_Lop10_PYTHON_OMML.docx
   ```

## Utility Scripts
- **scripts/docx_builders.py**: Bộ thư viện tiện ích xây dựng đoạn văn, bảng biểu, viền và tô màu ô bảng Word.
- **scripts/latex_to_omml.py**: Xử lý parse LaTeX và dịch sang mã OMML để chèn vào Word dưới dạng Equation Editor thực thụ.
- **scripts/validate_docx.py**: Script xác minh tính toàn vẹn và định dạng của file `.docx` kết quả.
- **scripts/validate_khbd.py**: Script kiểm định 14 tiêu chí chất lượng KHBD.

---

> *Thợ xây* hỏi: "Tiết này dạy gì?"
> *Kiến trúc sư* hỏi: "HS đang ở đâu (Điểm A) — cần đến đâu (Điểm B) — khung xương nào mượt nhất?"
> **Xác định Output trước. Thiết kế ngược. Xây Giàn giáo. Rồi mới điền hoạt động.**

---

## Luồng làm việc B0 → B7

```
[B0] Thu thập đầu vào  →  [B1] Điểm B (Backward Design)
        ↓
[B1.NL] ★ Phiếu phân tích năng lực  ←─ TỰ ĐỘNG từ B1 + Bảng Bloom chuẩn
        ↓  GV xác nhận
[B2] Giàn giáo 4 Trạm  →  chọn kỹ thuật  →  chọn mô hình (thường / FLIPPED)
        ↓
[B3] Coherence Check  →  có ❌ → quay B2, không soạn tiếp
        ↓
[B4] Soạn KHBD chi tiết 4 HĐ × CV 5512
     (PHT/Mindmap → kích hoạt math-worksheet-design-system với NL + Bloom ceiling)
        ↓
[B5] Xuất .docx  →  validate  →  giao GV
        ↓
[B6] Observe & Refine  →  Kho Trạm
        ↓
[B7] Validate 11 + 6 tiêu chí (tuỳ chọn trước B5)
```

---

## B0 — Thu thập đầu vào (Khung phỏng vấn phân nhánh /grill-me Pro)

Khi bắt đầu, tiến hành phỏng vấn GV theo cấu trúc phân nhánh của `/grill-me` để làm rõ bối cảnh và định hướng sư phạm. 

**Quy tắc phỏng vấn:** 
- Hỏi **từng câu một**. Không gom nhiều câu hỏi phức tạp vào một lượt.
- Đối với mỗi câu hỏi, dựa vào thông tin/tệp đã tải lên để đề xuất sẵn phương án khuyến nghị `(Recommended)` để GV xác nhận hoặc điều chỉnh nhanh.
- Nếu thông tin có thể tự trích xuất từ tệp SGK/giáo án cũ đã tải lên, tự động điền và bỏ qua câu hỏi đó.

### Cây quyết định Phỏng vấn (Design Tree Branches)

#### 🌿 Nhánh 1: Bối cảnh & Điểm A (Context & Student Profile)
* **Q1: Bài học, lớp mấy và thuộc bộ sách nào?** (VD: *Hàm số bậc hai, Lớp 10, Kết nối tri thức*)
  * *(Nếu đã tải lên tài liệu, tự động trích xuất bằng Engine-Matching)*
* **Q2: Thời lượng dạy học và Đối tượng học sinh?**
  * *Tùy chọn:* Đại trà / Chuyên / Dân tộc nội trú (DTNT)
  * *Khuyến nghị:* Mặc định đề xuất thời lượng chuẩn theo phân phối chương trình (VD: 2 tiết) và đối tượng Đại trà hoặc phù hợp với thông tin trường trong file.
* **Q3: Điểm A (Học sinh đã biết gì và thường mắc sai lầm gì)?**
  * *Khuyến nghị:* Đề xuất sẵn các kiến thức nền liên quan (VD: *Đồ thị y=ax² lớp 9*) và hiểu lầm phổ biến nhất (VD: *Nhầm dấu đỉnh parabol $x_0=\frac{b}{2a}$ thay vì $\frac{-b}{2a}$*).

#### 🌿 Nhánh 2: Mô hình Sư phạm (Pedagogical Model)
* **Q4: Lựa chọn mô hình dạy học chủ đạo cho tiết học?**
  * *Tùy chọn:*
    1. `(Recommended)` Lớp học truyền thống kết hợp Trạm học tập (CV 5512 v3.0).
    2. Lớp học đảo ngược (Flipped Classroom) sử dụng phiếu KWLH (cần HS xem video lý thuyết trước ở nhà).
    3. Học tập qua dự án/STEM (PrBL) tích hợp sâu Driving Question (DQ).

#### 🌿 Nhánh 3: Tích hợp Số & AI (Digital & AI Integration)
* **Q5: Thiết bị số của học sinh và mức độ tích hợp AI?**
  * *Tùy chọn:*
    1. `(Recommended)` Sử dụng máy chiếu của GV + Điện thoại cá nhân/Chromebook của HS để chạy GeoGebra khám phá + Đặt Prompt AI kiểm chứng.
    2. Chỉ sử dụng thiết bị của GV (Lớp học DTNT thiếu thiết bị - GV trình chiếu GeoGebra, HS thảo luận nhóm).
    3. Tích hợp AI nâng cao: HS dùng chatbot (Gemini/ChatGPT) để đóng vai phản biện lời giải.

#### 🌿 Nhánh 4: Đánh giá & Giàn giáo (Assessment & Scaffold)
* **Q6: Phương án thiết kế Phiếu học tập (PHT)?**
  * *Khuyến nghị:* Thiết kế PHT-00 kiểm tra Điểm A (3 câu/5 phút) + PHT-03 Luyện tập phân hóa 3 tầng Xanh (Nền tảng) - Vàng (Chuẩn) - Đỏ (Mở rộng) và Rubric Đạo đức AI tự chấm chéo.

---

**Khi GV upload file SGK / giáo án cũ:**
→ Đọc và tự trích: tên bài, YCCĐ, định nghĩa/định lý chính, ví dụ mẫu
→ Bỏ qua câu hỏi tương ứng đã có dữ liệu
→ Chỉ hỏi những gì file không nêu rõ (thường là câu 3 và câu 5)

**Sau B0 câu 1 — Quy trình tra cứu YCCĐ tự động (Engine-Matching Algorithm):**
1. **Chuẩn hóa đầu vào:** Phân tích câu trả lời của GV để trích xuất: `[Tên bài học]` và `[Khối lớp]` (10/11/12). Nếu thiếu lớp, tự động suy luận từ nội dung bài học hoặc hỏi lại.
2. **Khớp từ khóa thông minh (Fuzzy Matching):**
   - Chấp nhận các biến thể viết tắt và đồng nghĩa phổ biến trong Toán THPT:
     * `PT` / `bpt` / `hpt` ↔ `Phương trình` / `Bất phương trình` / `Hệ phương trình`
     * `mp` / `đt` / `mc` ↔ `Mặt phẳng` / `Đường thẳng` / `Mặt cầu`
     * `hkg` ↔ `Không gian` (Quan hệ song song / vuông góc)
     * `tích vô hướng` ↔ `Tích vô hướng của hai vectơ`
     * `GTLN` / `GTNN` ↔ `Giá trị lớn nhất` / `Giá trị nhỏ nhất`
3. **Quét tài liệu `references/14_yccd_toan_thpt.md`:**
   - Định vị vùng dữ liệu của lớp tương ứng.
   - Khớp với tiêu đề `###` (tên bài học) có độ tương đồng cao nhất.
4. **Tự động điền B1.1:**
   - Điền toàn bộ danh sách YCCĐ từ mục `#### Yêu cầu cần đạt` sang B1.1.
   - Đọc mục `#### Năng lực yêu cầu` để tự động map vào phiếu năng lực.
   - Đề xuất sẵn động từ hành động Bloom tương ứng cho 3 tầng (Nền tảng / Chuẩn / Mở rộng).
   - Hiển thị kết quả khớp cho GV xác nhận: *"Tôi đã tìm thấy bài [Tên bài] lớp [X] trong Chương trình 2018..."*


**PHT-00 — Kiểm tra Điểm A (thiết kế ngay sau B0):**

Dùng để xác định HS thực sự biết gì, không chỉ hỏi GV ước lượng.

```
Mẫu PHT-00 chuẩn (3 câu, 5 phút — phát đầu HĐ1 hoặc cuối tiết trước):

Câu 1 [Bloom 1 — Nhận biết]:
  Điền khuyết / Đúng–Sai về KT cần có trước
  Ví dụ: "Parabol y=ax² có đỉnh tại điểm ___"

Câu 2 [Bloom 2 — Hiểu]:
  Giải thích ngắn / Phân biệt 2 khái niệm
  Ví dụ: "Giải thích tại sao a>0 thì parabol mở lên"

Câu 3 [Bloom 3 — Áp dụng]:
  Bài toán nhỏ (1 bước tính) để kiểm tra KT nền
  Ví dụ: "Tính tọa độ đỉnh của y=x²−4x+3"

Xử lý kết quả PHT-00:
  > 70% HS đúng  → tiến hành HĐ2 bình thường
  50–70% đúng   → thêm 3 phút ôn nhanh ở HĐ1, GV hỏi-đáp nhanh
  < 50% đúng    → kích hoạt FLIPPED bán phần hoặc dạy nối tiết

Dành cho Flipped Classroom:
  PHT-00 giao về nhà cùng video xem trước;
  HS nộp qua Google Form trước 07:00 ngày học;
  GV xem kết quả → điều chỉnh HĐ1 trước khi vào lớp.
```

---

## B1 — Yêu cầu cần đạt & Ma trận năng lực

> Câu hỏi dẫn dắt B1: **"Sau bài học, học sinh LÀM ĐƯỢC gì — với Toán, với công cụ số, và với AI?"**
> Ba câu hỏi này tương ứng với ba lớp năng lực phải thiết kế song song, không thiếu lớp nào.

### B1.1 — Yêu cầu cần đạt về Kiến thức Toán (3 tầng Bloom)

Trích từ YCCĐ chính thức của chương trình GDPT 2018 tương ứng với bài, sau đó phân tầng.

> **Tra cứu nhanh:** Engine tự điền từ `references/14_yccd_toan_thpt.md` sau B0 câu 1.
> GV xác nhận hoặc chỉnh sửa — không tự bịa YCCĐ không có trong chương trình.

```
TẦNG 1 — Nền tảng  [Bloom 1–2]
  Động từ: nhận biết được · nêu được · tính được · xác định được · phát biểu được
  Mục tiêu: HS yếu nhất trong lớp cũng phải đạt được tầng này
  Bằng chứng đánh giá: làm được câu nào trong PHT-03 Thẻ Xanh?

TẦNG 2 — Chuẩn    [Bloom 2–3]
  Động từ: áp dụng được · giải được · vẽ được · biểu diễn được · lập được
  Mục tiêu: HS trung bình đạt — đây là chuẩn đầu ra tối thiểu của bài
  Bằng chứng đánh giá: làm được câu nào trong PHT-03 Thẻ Vàng?

TẦNG 3 — Mở rộng  [Bloom 4–6]
  Động từ: phân tích được · chứng minh được · đề xuất được · thiết kế được
  Mục tiêu: HS khá–giỏi — kết nối liên môn hoặc bài toán chưa gặp
  Bằng chứng đánh giá: làm được câu nào trong PHT-03 Thẻ Đỏ?
```

⚠️ Cấm dùng: "hiểu / biết / nắm / có ý thức" — thay bằng động từ quan sát được.
⚠️ Nếu không viết được 3 tầng có bằng chứng đánh giá → **dừng B1, không chuyển B2**.

### B1.2 — Năng lực đặc thù Toán (chọn ≥ 2 trong 5)

Gán trực tiếp vào hoạt động cụ thể — không ghi chung chung:

| Mã | Năng lực | Biểu hiện cụ thể trong bài | Gán vào HĐ |
|---|---|---|---|
| NL1 | Tư duy và lập luận toán học | HS lập luận tại sao $x_0 = \frac{-b}{2a}$ là điểm cực trị | HĐ2 |
| NL2 | Mô hình hoá toán học | HS viết PT hàm số mô tả bài toán cây cầu parabol | HĐ4 |
| NL3 | Giải quyết vấn đề toán học | HS tìm điều kiện tham số $m$ để PT có nghiệm | HĐ3 |
| NL4 | Giao tiếp toán học | HS trình bày lời giải rõ ràng, đúng ký hiệu | HĐ3, HĐ4 |
| NL5 | Sử dụng công cụ, phương tiện | HS dùng GeoGebra vẽ và quan sát đồ thị | HĐ2 |

### B1.3 — Năng lực số (NLS) — TT 02/2025/TT-BGDĐT

Chọn ≥ 1 NLS, ghi đủ 3 trường bắt buộc:

```
Cú pháp chuẩn:
┌──────────────────────────────────────────────────────────────────┐
│ NLS[số] – [Tên miền]                                             │
│ Biểu hiện: HS [động từ hành động] bằng [công cụ] để [mục đích]  │
│ Địa chỉ tích hợp: [HĐ số] – [Tiết số]                          │
│ Mã chỉ báo: [X.Y.NC1z] (tra cứu TT 02/2025, không tự bịa)      │
└──────────────────────────────────────────────────────────────────┘
```

Ma trận chọn nhanh theo loại bài:

| Loại bài | NLS ưu tiên | Công cụ khuyến nghị |
|---|---|---|
| Khái niệm / Định lý mới | NLS5 (khám phá đồ thị) | GeoGebra, Desmos |
| Luyện tập / Ôn tập | NLS6 (kiểm chứng bằng AI) | ChatGPT, Gemini |
| Bài toán thực tiễn | NLS1 (tìm dữ liệu) + NLS3 (tạo sản phẩm) | Google, Canva |
| Thống kê / Xác suất | NLS1 (xử lý số liệu) + NLS5 (phần mềm) | Sheets, Python |
| Hình học không gian | NLS5 (mô hình 3D) | GeoGebra 3D, Sketchfab |

### B1.4 — Năng lực AI (AI1–AI6) — gán vào trạm cụ thể

Bắt buộc: **AI2 + AI3 + AI6** cho mọi bài. Tuỳ chọn thêm AI4, AI5.

```
┌─────┬─────────────────────────────┬───────────┬────────────────────────────────────────────┐
│ Mã  │ Năng lực                    │ Trạm      │ Biểu hiện quan sát được trong tiết học     │
├─────┼─────────────────────────────┼───────────┼────────────────────────────────────────────┤
│ AI1 │ Nhận diện AI                │ 1 (KĐ)    │ HS phân biệt đâu là KQ của AI, đâu là KQ  │
│     │                             │           │ tính tay — từ tình huống GV đưa ra         │
├─────┼─────────────────────────────┼───────────┼────────────────────────────────────────────┤
│ AI2 │ Đặt Prompt hiệu quả         │ 2 hoặc 4  │ HS viết được prompt đủ ngữ cảnh, rõ yêu   │
│     │                             │           │ cầu, không để AI tự suy diễn sai           │
├─────┼─────────────────────────────┼───────────┼────────────────────────────────────────────┤
│ AI3 │ Kiểm chứng kết quả AI       │ 3 hoặc 4  │ HS tính tay trước → so sánh với AI → ghi  │
│     │                             │           │ nhận xét: AI đúng/sai ở bước nào           │
├─────┼─────────────────────────────┼───────────┼────────────────────────────────────────────┤
│ AI4 │ Phê phán sử dụng AI         │ 4         │ HS nêu được: bài toán này có nên dùng AI   │
│     │                             │           │ không, tại sao                              │
├─────┼─────────────────────────────┼───────────┼────────────────────────────────────────────┤
│ AI5 │ Sáng tạo với AI             │ 4         │ HS dùng AI tạo bài toán thực tế tương tự,  │
│     │                             │           │ sản phẩm học tập, infographic              │
├─────┼─────────────────────────────┼───────────┼────────────────────────────────────────────┤
│ AI6 │ Đạo đức AI (bắt buộc)       │ Phụ lục   │ HS khai báo rõ phần nào dùng AI, kiểm     │
│     │                             │           │ chứng kết quả, không nộp nguyên output AI  │
└─────┴─────────────────────────────┴───────────┴────────────────────────────────────────────┘
```

**Prompt AI mẫu phân theo trạm** (phát cho HS in sẵn trước giờ):

| Trạm | Mục đích | Prompt mẫu |
|---|---|---|
| Trạm 2 – Khám phá | Gợi mở Socratic | "Tôi đang học [chủ đề]. Đừng giải thích ngay. Hãy đặt 3 câu hỏi gợi mở để tôi tự tìm ra kết luận." |
| Trạm 3 – Kiểm chứng | Phản biện lời giải | "Tôi tính được $x_0 = \frac{-b}{2a}$ = [số]. Đúng không? Nếu sai, chỉ ra bước nào sai — không giải hộ tôi." |
| Trạm 4 – Vận dụng | Ứng dụng thực tế | "Với vai trò [kỹ sư / y tá / nông dân], hãy cho 1 ví dụ thực tế cần dùng [khái niệm toán] hôm nay." |

### B1.5 — Phẩm chất (ghi ≥ 2, phải gắn với hành vi quan sát được)

| Phẩm chất | Biểu hiện trong bài (không ghi chung chung) |
|---|---|
| Trung thực | HS khai báo đúng phần mình dùng AI; tự chấm đúng khi chấm chéo |
| Chăm chỉ | HS hoàn thành phần cá nhân PHT-03 trước khi thảo luận nhóm |
| Trách nhiệm | Mỗi thành viên giải thích được phần mình đảm nhận khi báo cáo |

### B1.6 — Cổng kiểm soát (Gate): Không vào B1.NL nếu thiếu

```
□ B1.1  Đã viết đủ 3 tầng Output bằng động từ đo được?
□ B1.2  Đã chọn ≥ 2 NL Toán, gán vào HĐ cụ thể?
□ B1.3  Đã chọn ≥ 1 NLS với đủ 3 trường: biểu hiện + địa chỉ + mã chỉ báo?
□ B1.4  Đã chọn đủ AI2 + AI3 + AI6, có Prompt mẫu?
□ B1.5  Đã ghi ≥ 2 phẩm chất với biểu hiện quan sát được?
```

Thiếu bất kỳ ô nào → **bổ sung trước**, không chuyển B1.NL.
Chi tiết đầy đủ framework năng lực: `references/04_nls_ai.md`

---

## B1.NL — Phiếu Phân tích Năng lực (Trung gian B1 → B2)

> **Mục đích:** Chuyển danh sách NL từ B1 thành bảng NL × Bloom × Trạm × Kỹ thuật
> làm đầu vào cho B2. Engine tự động tạo — GV xác nhận trước khi điền B2.

**Quy trình 4 bước (engine thực hiện tự động):**

```
Bước A — Xác định Loại bài (từ B0):
  Từ khoá định nghĩa / định lý / khái niệm → KN (Khái niệm mới)
  Từ khoá luyện tập / ôn tập / bài tập     → LT (Luyện tập)
  Từ khoá thực tiễn / ứng dụng / STEM / PrBL → TT (Thực tiễn)
  Không rõ → hỏi GV 1 câu duy nhất.

Bước B — Tra bảng Bloom chuẩn (ref/12 §II):
  Với mỗi NL trong B1.2 + B1.3 + B1.4:
    [floor–ceiling] = BLOOM_TABLE[NL][Loại bài]
  Ceiling → nhóm kỹ thuật:
    ≤ 2 → Nhận biết  |  3 → Áp dụng  |  4 → Phân tích  |  ≥ 5 → Đánh giá/Sáng tạo

Bước C — Phân bổ NL vào 4 Trạm (tra ref/11 §II):
  Mỗi NL xuất hiện ở ≥ 2 Trạm: tiếp xúc (T1) → phát triển (T2) → củng cố (T3)
  Trạm 1 ≤ 2 NL · AI6 → Phụ lục (không phải Trạm chính)

Bước D — Đề xuất kỹ thuật (tra ref/11 §III, §V):
  Chọn kỹ thuật khớp với ceiling và Trạm chủ đạo của từng NL.
  Liệt kê bẫy thiết kế cần tránh (cột "Sai lầm" trong ref/11 §I).
```

**Sau Bước D:** Hiển thị Phiếu B1.NL đầy đủ (mẫu trong `ref/12 §I`) →
chờ GV xác nhận **“Giữ nguyên”** hoặc **“Điều chỉnh”** → mới tiếp tục B2.

Prompt mẫu đầy đủ để tạo Phiếu: `references/12_phieu_nang_luc.md §V`
Ví dụ minh hoả (Hàm số bậc hai): `references/12_phieu_nang_luc.md §VI`

---

## B2 — Giàn giáo 4 Trạm

> **Nguyên tắc chọn phương pháp:** Không chọn vì "hay" — chọn vì nó tạo ra đúng
> cơ chế học tập mà năng lực trong B1 yêu cầu. Đọc `references/11_nang_luc_phuong_phap.md`
> trước khi điền bản đồ dưới đây.

> ⚠️ **B2 chỉ bắt đầu sau khi GV đã xác nhận Phiếu B1.NL.**
> Bản đồ dưới được điền sẵn từ Phiếu — GV chỉ tinh chỉnh nếu cần.
> Đọc `references/12_phieu_nang_luc.md` cho đầy đủ cơ chế.

**Bước 1 — Đọc từ Phiếu B1.NL (đã xác nhận):**

```
NL Toán chủ đạo:  [từ cột "Trạm chủ đạo" trong Phiếu B1.NL]
NLS chủ đạo:      [từ Phiếu B1.NL]
AI chủ đạo:       AI2 + AI3 + AI6 (bắt buộc) + [thêm từ Phiếu]
Bloom ceiling:    [ceiling cao nhất của các NL chủ đạo]
```

**Bước 2 — Điền bản đồ (đề xuất từ Phiếu B1.NL, GV tinh chỉnh nếu cần):**

```
╔══════════════╦═══════════════╦═══════════════╦═══════════════╗
║ TRẠM 1       ║ TRẠM 2        ║ TRẠM 3        ║ TRẠM 4        ║
║ KÍCH HOẠT    ║ KHÁM PHÁ      ║ LUYỆN TẬP     ║ SẢN SINH      ║
╠══════════════╬═══════════════╬═══════════════╬═══════════════╣
║ 5–10'        ║ 15–20'        ║ 10–15'        ║ 5–10'         ║
║ Bloom 1–2    ║ Bloom 2–4     ║ Bloom 3–4     ║ Bloom 5–6     ║
╠══════════════╬═══════════════╬═══════════════╬═══════════════╣
║ Trò chơi/DQ: ║ Kỹ thuật:     ║ PHT-03:       ║ Giải DQ:      ║
║ ___________  ║ ___________   ║ X/V/Đ         ║ ___________   ║
║ NL kích hoạt:║ NL phát triển:║ NL củng cố:   ║ NL vận dụng:  ║
║ ___________  ║ ___________   ║ ___________   ║ ___________   ║
║ NLS/AI gán:  ║ NLS/AI gán:   ║ AI3 (kchứng): ║ AI4/AI5/AI6:  ║
║ ___________  ║ ___________   ║ ___________   ║ ___________   ║
╚══════════════╩═══════════════╩═══════════════╩═══════════════╝
```

**Mỗi NL phải xuất hiện ở ≥ 2 Trạm theo chu trình:**
`Trạm 1: tiếp xúc → Trạm 2: thực hành → Trạm 3: củng cố → Trạm 4: vận dụng độc lập`

**Bảng kỹ thuật dạy học theo NL chủ đạo:**

| Kỹ thuật | NL phát triển tốt nhất | Trạm | Thời gian thực tế | Skill chi tiết |
|---|---|---|---|---|
| Bỏ phiếu Đúng/Sai + tranh luận | NL1, AI1 | 1 | 5–8' | `tro-choi-day-hoc` |
| "Ai nhanh hơn AI?" | AI3, NL1 | 1 | 5–8' | — |
| PHT-GeoGebra tự thao tác | NL5, NLS5 | 2 | 15–20' | — |
| PHT-AI (Prompt → kiểm chứng) | AI2, AI3 | 2, 3 | 10–15' | `ref/11` |
| Mảnh ghép (Jigsaw) | NL1, NL4 | 2 | 25–28' | `ky-thuat-day-hoc` |
| Khăn trải bàn | NL4, NL3 | 2, 3 | 15' | `khan-trai-ban` |
| Bể cá (Fishbowl) | NL1, NL4 | 2 | 15–20' | `be-ca` |
| PHT-03 phân hóa 3 tầng | NL3, AI3 | 3 | 10–15' | `pht-phan-hoa` |
| Chấm chéo có tiêu chí | NL1, NL4, AI6 | 3 | 5–8' | — |
| "Sai ở đâu?" | NL1, AI3 | 1, 3 | 5–8' | — |
| Trạm học tập | NL3, NL5 | 3, 4 | 25–30' | `tram-hoc-tap` |
| Google Docs nhóm thật | NLS2, NL4 | 2 | 15–20' | — |
| Tạo sản phẩm số Canva | NLS3, NL2 | 4 | 10–15' | — |
| Giải DQ có số liệu thực | NL2, NL3 | 4 | 5–10' | — |
| Tranh luận dùng AI hay không | AI4, NL1 | 4 | 5–8' | — |

**Quy tắc vàng:** Tối đa 2 kỹ thuật nhóm/tiết · Trạm 1 không dạy KT mới ·
Trạm 2: HS thao tác trước, GV chuẩn hóa sau · Thời gian = KT + ICQ + di chuyển.

Đổi mô hình đảo ngược: `#FLIPPED CHECK` → `references/10_flipped_kwlh.md`.

---

## B3 — Coherence Check

Trả lời trước khi soạn chi tiết:

- [ ] **Trạm 4 → Điểm B:** Sản phẩm Trạm 4 phản ánh đúng Output Điểm B không?
- [ ] **Trạm 2 → Trạm 3:** Kiến thức Trạm 2 đủ để HS làm PHT-03 Trạm 3 không?
- [ ] **Trạm 1 → Trạm 2:** Warm-up / DQ kích hoạt đúng kiến thức nền cần cho Trạm 2 không?
- [ ] **Thời gian:** Tổng 4 Trạm (với hệ số ICQ+di chuyển) khớp số phút tiết học không?

Có ô ❌ → điều chỉnh B2 trước, không soạn B4.

---

## B4 — Soạn KHBD chi tiết

> ⚠️ **QUY TẮC BẮT BUỘC VỀ PHÂN CHIA TIẾT DẠY (PHÂN HOÁ CHU KỲ HỌC TẬP)**:
> Khi bài học có thời lượng từ **2 tiết trở lên**, **MỖI TIẾT DẠY BẮT BUỘC PHẢI SOẠN ĐẦY ĐỦ 4 HOẠT ĐỘNG** (HĐ1: Khởi động, HĐ2: Hình thành kiến thức, HĐ3: Luyện tập, HĐ4: Vận dụng) riêng biệt cho phần kiến thức tương ứng của tiết đó.
> - Tuyệt đối không được trải dài 4 hoạt động trên nhiều tiết (ví dụ: Tiết 1 chỉ có HĐ1, HĐ2; Tiết 2 chỉ có HĐ3, HĐ4). Mỗi tiết dạy là một đơn vị bài học độc lập hoàn chỉnh.
> - Chia nhỏ nội dung bài học theo từng tiết dạy để đảm bảo học sinh được kích hoạt kiến thức, thực hành và vận dụng trọn vẹn trong thời gian 45 phút của tiết học đó.

Mỗi hoạt động bắt buộc đủ 4 thành phần (chuẩn CV 5512):

```
a) Mục tiêu  — giúp HS xác định vấn đề cần giải quyết
               (dùng động từ từ B1.1, ghi rõ NL mục tiêu)

b) Nội dung  — nhiệm vụ HS phải thực hiện
               (PHT số, lệnh thao tác, câu hỏi — không ghi "GV giảng")

c) Sản phẩm  — nội dung + hình thức + tiêu chí đánh giá sản phẩm
               Sản phẩm: [cụ thể — PHT điền xong / poster / lời giải trình bày...]
               Tiêu chí: [quan sát được — đúng/đủ/rõ/có giải thích...]
               NL đánh giá: [Mã NL + mức kỳ vọng từ ref/13]

d) Tổ chức   — bảng 3 cột (CV 5512 §4d):
```

```
┌──────────────────────────┬────────────────────────┬──────────────────────────────────┐
│ Hoạt động GV             │ Hoạt động HS           │ Sản phẩm + Tiêu chí đánh giá     │
├──────────────────────────┼────────────────────────┼──────────────────────────────────┤
│ Chuyển giao nhiệm vụ:    │ Thực hiện nhiệm vụ:    │ Sản phẩm:                        │
│ [mô tả ICQ rõ ràng,      │ [cá nhân / nhóm,       │ [HS tạo ra cái gì cụ thể]        │
│ phát PHT, đặt câu hỏi   │ thao tác công cụ,      │                                  │
│ dẫn dắt]                 │ ghi vào PHT]           │ Tiêu chí:                        │
│                          │                        │ [quan sát được: ✅ Đạt nếu...]    │
├──────────────────────────┼────────────────────────┼──────────────────────────────────┤
│ Quan sát + Hỗ trợ:       │ Báo cáo / Thảo luận:   │ NL quan sát:                     │
│ [dùng Bảng tóm tắt nhanh │ [trình bày / chấm chéo │ [Mã NL + tín hiệu từ ref/13]     │
│ ref/13 để theo dõi NL]   │ / phản biện]           │                                  │
├──────────────────────────┼────────────────────────┼──────────────────────────────────┤
│ Kết luận nhận định:      │ Lắng nghe + ghi chép   │ Ghi nhận chất lượng:             │
│ [chuẩn hoá KT, chốt NL  │ điểm khác biệt         │ [% HS đạt / cần hỗ trợ → B6]    │
│ đạt được, câu chuyển]    │                        │                                  │
└──────────────────────────┴────────────────────────┴──────────────────────────────────┘
```

> **Lưu ý cột 3:** Cột "Sản phẩm + Tiêu chí" là yêu cầu bắt buộc của CV 5512.
> Không được viết "HS làm bài tập" — phải mô tả cụ thể sản phẩm và tiêu chí đánh giá.
> Tra rubric đầy đủ: `references/13_rubric_nl.md`

**Năng lực cần đạt** (ghi đủ 3 nhóm):

*Năng lực đặc thù Toán* (ít nhất 2):

| # | Năng lực |
|---|---|
| 1 | Tư duy và lập luận toán học |
| 2 | Mô hình hoá toán học |
| 3 | Giải quyết vấn đề toán học |
| 4 | Giao tiếp toán học |
| 5 | Sử dụng công cụ, phương tiện toán học |

*Năng lực số — CV 3456 / TT 02/2025* (ghi mã chỉ báo + địa chỉ tích hợp cụ thể):

| Mã | Miền | Công cụ |
|---|---|---|
| NLS1 | Khai thác dữ liệu và thông tin | Web, cơ sở dữ liệu |
| NLS2 | Giao tiếp và hợp tác số | Padlet, Google Docs |
| NLS3 | Sáng tạo nội dung số | Video, infographic |
| NLS4 | An toàn số | Quy tắc dùng công cụ |
| NLS5 | Giải quyết vấn đề trong MT số | GeoGebra, Desmos, Python |
| NLS6 | Ứng dụng trí tuệ nhân tạo | AI phê phán, kiểm chứng KQ |

Cách ghi: `NLS5 – HS dùng GeoGebra để… [Tích hợp tại: HĐ2 – Tiết 1]`
Mã chỉ báo chuẩn: `X.Y.NC1z` (vd `5.2.NC1b`) — không tự bịa.

*Năng lực AI* (AI1–AI6) — ít nhất AI2 + AI3 + AI6 cho mọi bài:

| Mã | Năng lực | Tích hợp tại |
|---|---|---|
| AI2 | Đặt Prompt hiệu quả | HĐ2 hoặc HĐ4 |
| AI3 | Kiểm chứng kết quả AI | HĐ3 hoặc HĐ4 |
| AI6 | Đạo đức AI (khai báo trung thực) | Rubric Phụ lục |

Prompt mẫu mặc định cho HS: `"Tôi tính được kết quả [X]. Đúng không? Nếu sai, chỉ ra bước sai — đừng giải hộ tôi."`

**PHT theo pha:**

| Pha | Loại | Kiểu câu hỏi | Số câu tối thiểu |
|---|---|---|---|
| Khởi động | Cá nhân | Điền khuyết, Đúng/Sai | 1–2 |
| Hình thành KT | Nhóm | Khám phá, rút kết luận, bảng biến thiên | 2–3 |
| Luyện tập | Cá nhân | Phân hóa 3 tầng Xanh–Vàng–Đỏ | ≥3 mỗi tầng |
| Vận dụng | Nhóm | Bài toán thực tế, giải DQ | 1–2 |

PHT công thức dùng `$LaTeX$` inline. Xuất file → dùng `add_math_paragraph()`, không viết text font Cambria Math.

**Bắt buộc trong HĐ4:**
- Giải quyết DQ từ HĐ1 (Sợi chỉ đỏ)
- Kết nối thực tiễn (không chỉ luyện thêm bài tập)
- BTVN theo khung 5W1H-RM đủ 8 yếu tố
- Rubric Đạo đức AI trong Phụ lục

---

## B5 — Xuất file .docx

**Cài đặt 1 lần:**
```bash
uv pip install python-docx latex2mathml mathml2omml lxml --break-system-packages
```

**Chạy ví dụ mẫu:**
```bash
uv run examples/generate_khbd_example.py   # KHBD đầy đủ
uv run examples/generate_pht_example.py    # PHT 3 màu
uv run examples/generate_kwlh_example.py   # PHT-KWLH Flipped
```

**Dùng trong code:**
```python
import sys; sys.path.insert(0, 'khbd-engine/scripts')
from docx_builders import add_math_paragraph   # tự nhận $...$, chèn Equation Editor thật
from latex_to_omml import add_latex_to_paragraph
```

**Validate bắt buộc trước khi giao:**
```bash
uv run scripts/validate_docx.py output.docx
```

Bỏ qua cảnh báo `zoom percent` — đây là lỗi baseline của `python-docx`, không phải lỗi file.
Xem chi tiết pipeline: `references/09_docx_pipeline.md` + `references/08_latex_equation.md`.

---

## B6 — Observe & Refine + Kho Trạm

**6 câu GV tự hỏi ngay sau tiết** (ghi nhanh ≤10 phút):

*Quan sát:*
1. Trạm nào bị "kẹt"? Mất thêm bao nhiêu phút?
2. Hoạt động nào fail? Vì ICQ chưa rõ hay lệch mục tiêu?
3. Tỉ lệ HS đạt Điểm B? (Tầng 1 / Tầng 2 / Tầng 3)

*Tinh chỉnh:*
4. Cần thay gì ở Giàn giáo? (thời gian · thứ tự · kỹ thuật)
5. Cần thay gì ở PHT? (độ khó · số câu · loại câu)
6. Hoạt động nào đáng lưu vào **Kho Trạm** để dùng lại?

> **Nguyên tắc:** Không soạn lại từ đầu — chỉ tinh chỉnh 1–2 điểm sau mỗi tiết.

Dùng OBSERVE engine chi tiết hơn: `#OBSERVE QUICK/FULL/DATA/REFINE/COMPARE`
→ xem `references/05_observe.md`.

**Kho Trạm** = file lưu các hoạt động thành công để tái dùng cho bài/lớp khác.
Khi B6 câu 6 trả lời "có" → lưu JSON hoạt động đó vào kho.

---

## B7 — Validate

**15 tiêu chí chuẩn** (nhóm A/B nhân 2 điểm, nhóm E bổ sung 2025):

- **A – PrBL (×2):** DQ ở HĐ1 · DQ Gold Standard · Sợi chỉ đỏ HĐ1↔HĐ4
- **B – DH (×2):** Backward 3 tầng · HS khám phá trước HĐ2 · PHT-03 3 tầng · IA ở HĐ3
- **C – NLS/AI:** Mã NLS chuẩn · Prompt AI mẫu · Rubric Đạo đức AI
- **D – HC:** BTVN đủ 5W1H-RM
- **E – CV 5512 + NL 2018 *(mới)*:**
  - V12: Mỗi HĐ có cột Sản phẩm cụ thể + Tiêu chí đánh giá quan sát được
  - V13: PHT-00 kiểm tra Điểm A được thiết kế; có xử lý 3 kịch bản kết quả
  - V14: YCCĐ trong B1.1 trích từ Chương trình 2018 (tra ref/14), dùng động từ đo được
  - V15: Mỗi tiết dạy soạn đầy đủ 4 hoạt động riêng biệt (Khởi động, Khám phá, Luyện tập, Vận dụng)

Thang: **15/15 ✅** · 13–14 ⚠️ · ≤12 ❌ sửa trước khi xuất.

Thêm F1–F6 nếu dùng FLIPPED (video ≤12' · HĐ1 là kiểm tra · HĐ2 dựa cột W · không giảng mới · KWLH đủ 4 cột · có plan B).

Script: `uv run scripts/validate_khbd.py output.md`
Chi tiết: `references/06_validator.md`.

---

## Bloom 6 cấp — bảng tham chiếu nhanh

| Cấp | Động từ chuẩn | Ví dụ câu hỏi Toán |
|---|---|---|
| 1 – Nhớ | Nêu, liệt kê, nhận ra | "Nêu định nghĩa hàm số bậc hai" |
| 2 – Hiểu | Giải thích, phân biệt | "Giải thích tại sao $a<0$ parabol mở xuống" |
| 3 – Áp dụng | Tính, giải, vẽ | "Tính tọa độ đỉnh $I$ của $y=2x^2-4x+1$" |
| 4 – Phân tích | So sánh, chứng minh | "Chứng minh mệnh đề sau đúng hay sai" |
| 5 – Đánh giá | Nhận xét, phản biện | "Đánh giá lời giải sau có sai không, vì sao?" |
| 6 – Sáng tạo | Đề xuất, thiết kế | "Đề xuất bài toán thực tế dùng hàm số bậc hai" |

---

## Checklist chất lượng

**Làm:**
- [ ] Bắt đầu từ "HS làm được gì?" — không từ "mình dạy gì"
- [ ] Mục tiêu dùng **động từ hành động** đo được, đủ 3 tầng
- [ ] Mỗi HĐ đủ 4 thành phần: Mục tiêu · Nội dung · Sản phẩm · Tổ chức
- [ ] HĐ1: có DQ theo công thức Gold Standard, không dạy KT mới
- [ ] HĐ2: HS khám phá qua PHT trước — GV chuẩn hóa sau
- [ ] HĐ3: PHT-03 phân hóa Xanh–Vàng–Đỏ, có Individual Accountability
- [ ] HĐ4: giải DQ (Sợi chỉ đỏ) + kết nối thực tiễn + BTVN 5W1H-RM
- [ ] Có ít nhất 1 mã NLS + Prompt AI mẫu + Rubric Đạo đức AI
- [ ] **Tiếng Việt đầy đủ dấu** · công thức Toán dùng `$LaTeX$` · escape `\\` trong JSON

**Tránh:**
- [ ] Soạn hoạt động rồi mới nghĩ mục tiêu (tư duy thợ xây)
- [ ] Viết "GV giảng bài / GV giải thích trước" ở HĐ2
- [ ] Copy nguyên văn SGK — phải thiết kế thành nhiệm vụ học tập
- [ ] Liệt kê NLS hình thức — phải gắn với hoạt động cụ thể và thời điểm
- [ ] Dùng font Cambria Math italic giả lập — dùng `add_math_paragraph()` thay

---

## Gotcha nhanh

| Tình huống | Giải pháp |
|---|---|
| DTNT thiếu thiết bị | PHT giấy + FLIPPED bán phần, font ≥14pt, ví dụ bản làng |
| 1 tiết duy nhất | Gộp HĐ2+3, cắt ngắn HĐ4 — nhưng giữ DQ |
| HS giỏi xong sớm | Thêm câu "mở rộng" trong PHT Đỏ, giao vai trò hỗ trợ |
| Cả lớp bị kẹt | Dừng lại — GV làm mẫu 1 ví dụ nhỏ → tiếp |
| Kỹ thuật mới lần đầu | Cộng thêm 5' vào thời gian ước tính (ICQ + di chuyển) |
| FLIPPED: HS chưa xem video | Plan B: cho 5' đọc tóm tắt in sẵn đầu giờ |
| KWLH: GV muốn soạn riêng | `#KWLH [bài]` → `examples/generate_kwlh_example.py` |

_Chi tiết đầy đủ trong `references/` (10 files) · Ví dụ thực tế trong `examples/` (3 files)_
