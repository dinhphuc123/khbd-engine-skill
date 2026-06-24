# Layer B1.NL: Phiếu Phân tích Năng lực → Kỹ thuật Dạy học

> **Vị trí trong luồng:** Bước trung gian bắt buộc nằm giữa B1 (Backward Design)
> và B2 (Giàn giáo 4 Trạm). Engine tự động tạo Phiếu từ output B1; GV xem và
> xác nhận trước khi engine điền B2.

---

## I. Mẫu Phiếu Phân tích Năng lực (B1.NL)

```
╔══════════════════════════════════════════════════════════════════════════════╗
║  PHIẾU PHÂN TÍCH NĂNG LỰC — B1.NL                                          ║
║  Bài: [TÊN BÀI]  |  Lớp: [X]  |  Tiết: [n tiết]  |  Loại bài: [KN/LT/TT] ║
╠══════════╦══════════════╦════════════╦═══════════════════╦══════════════════╣
║ Mã NL    ║ Bloom        ║ Trạm chủ  ║ Kỹ thuật tối ưu   ║ Bẫy thiết kế    ║
║          ║ [floor–ceil] ║ đạo        ║ (ceiling → nhóm)  ║ cần tránh       ║
╠══════════╬══════════════╬════════════╬═══════════════════╬══════════════════╣
║ NL___    ║ [_–_]        ║ T_ + T_   ║ ___               ║ ___             ║
╠══════════╬══════════════╬════════════╬═══════════════════╬══════════════════╣
║ NLS___   ║ [_–_]        ║ T_ + T_   ║ ___               ║ ___             ║
╠══════════╬══════════════╬════════════╬═══════════════════╬══════════════════╣
║ AI___    ║ [_–_]        ║ T_ + T_   ║ ___               ║ ___             ║
╚══════════╩══════════════╩════════════╩═══════════════════╩══════════════════╝

── Tổng hợp phân bổ 4 Trạm ──────────────────────────────────────────────────
Trạm 1 (KĐ  5–10'):  NL: ___  |  Bloom ceiling: _  |  Kỹ thuật: ___
Trạm 2 (HTKT 15–20'): NL: ___  |  Bloom ceiling: _  |  Kỹ thuật: ___
Trạm 3 (LT  10–15'): NL: ___  |  Bloom ceiling: _  |  Kỹ thuật: ___
Trạm 4 (VD   5–10'): NL: ___  |  Bloom ceiling: _  |  Kỹ thuật: ___

── Kiểm tra chất lượng tự động ──────────────────────────────────────────────
□ Mỗi NL xuất hiện ở ≥ 2 Trạm (tiếp xúc → phát triển → củng cố)
□ Trạm 1 ≤ 2 NL (không gây quá tải khởi động)
□ AI6 (Đạo đức AI) gán vào Phụ lục, không phải Trạm chính
□ Không có Trạm nào "trống" — không phát triển NL nào

── Cảnh báo Bloom (tự động) ─────────────────────────────────────────────────
[engine điền nếu phát hiện kỹ thuật < floor của NL]
⚠️ ___

GV xác nhận:
□ Giữ nguyên — tiếp tục B2
□ Điều chỉnh: _______________________
```

---

## II. Bảng Bloom Chuẩn — NL × Loại Bài

> **Hướng dẫn đọc bảng:**
> - **Floor** = Bloom tối thiểu HS phải đạt với NL đó trong loại bài này
> - **Ceiling** = Bloom tối đa kỳ vọng → engine dùng để chọn nhóm kỹ thuật
> - **Floor là cảnh báo, không phải rào chắn.** Engine cảnh báo ⚠️ nếu kỹ thuật
>   GV chọn chỉ kích hoạt Bloom < floor — nhưng GV vẫn được quyết định.
> - Các giá trị là ước lượng sư phạm, có thể tinh chỉnh sau thực nghiệm.

| Mã NL | Tên năng lực | Bài Khái niệm mới | Bài Luyện tập | Bài Thực tiễn |
|---|---|:---:|:---:|:---:|
| **NL1** | Tư duy & lập luận toán học | Bloom 2–4 | Bloom 3–5 | Bloom 4–6 |
| **NL2** | Mô hình hoá toán học | Bloom 2–3 | Bloom 3–4 | Bloom 4–6 |
| **NL3** | Giải quyết vấn đề toán học | Bloom 2–3 | Bloom 3–5 | Bloom 4–6 |
| **NL4** | Giao tiếp toán học | Bloom 2–3 | Bloom 3–4 | Bloom 3–5 |
| **NL5** | Sử dụng công cụ, phương tiện | Bloom 1–3 | Bloom 2–4 | Bloom 3–5 |
| **NLS5** | GQVĐ trong môi trường số | Bloom 2–4 | Bloom 3–4 | Bloom 4–5 |
| **NLS6** | Ứng dụng trí tuệ nhân tạo | Bloom 2–3 | Bloom 3–4 | Bloom 3–5 |
| **AI1** | Nhận diện AI | Bloom 1–2 | Bloom 2–3 | Bloom 2–3 |
| **AI2** | Đặt Prompt hiệu quả | Bloom 2–3 | Bloom 3–4 | Bloom 3–5 |
| **AI3** | Kiểm chứng kết quả AI | Bloom 3–4 | Bloom 3–5 | Bloom 4–5 |
| **AI4** | Phê phán sử dụng AI | Bloom 4–5 | Bloom 4–5 | Bloom 4–6 |
| **AI5** | Sáng tạo với AI | Bloom 5–6 | Bloom 5–6 | Bloom 5–6 |
| **AI6** | Đạo đức AI *(bắt buộc)* | Bloom 2–3 | Bloom 2–3 | Bloom 3–4 |

### Phân loại bài nhanh (engine tự nhận diện từ từ khoá B0)

| Loại bài | Từ khoá nhận diện | Ký hiệu |
|---|---|:---:|
| Khái niệm mới | định nghĩa · định lý · khái niệm · tìm hiểu · học bài mới | **KN** |
| Luyện tập | luyện tập · ôn tập · bài tập · củng cố · thực hành | **LT** |
| Thực tiễn | thực tiễn · ứng dụng · bối cảnh · dự án · STEM · PrBL | **TT** |

> **Nếu không rõ loại bài** → engine hỏi GV: *"Đây là bài khái niệm mới, luyện tập hay thực tiễn?"*

---

## III. Cơ Chế Engine Bloom (5 Bước)

```
Bước 1 — Xác định Loại bài:
  Đọc từ B0 (câu hỏi 1 + 5) → nhận diện từ khoá → gán KN / LT / TT
  Nếu không rõ → hỏi GV 1 câu, không hỏi thêm.

Bước 2 — Tra bảng Bloom chuẩn (Mục II):
  Với mỗi NL trong danh sách B1.2 + B1.3 + B1.4:
    floor, ceiling = BLOOM_TABLE[NL][Loại bài]

Bước 3 — Điền Phiếu B1.NL:
  Hiển thị [floor–ceiling] tự động điền sẵn vào cột Bloom
  GV xem → giữ nguyên hoặc ghi đè giá trị

Bước 4 — Ceiling → Nhóm kỹ thuật:
  ceiling ≤ 2  → Nhóm NHẬN BIẾT   (Đúng/Sai có bẫy, Ghép cặp, Kahoot)
  ceiling = 3  → Nhóm ÁP DỤNG    (PHT-GeoGebra, PHT-AI, Điền khuyết)
  ceiling = 4  → Nhóm PHÂN TÍCH  (Mảnh ghép Jigsaw, Bể cá Fishbowl,
                                    Chấm chéo có tiêu chí, Khăn trải bàn)
  ceiling ≥ 5  → Nhóm ĐÁNH GIÁ / SÁNG TẠO
                                  (DQ thực tế, Ra đề với AI, Tạo sản phẩm số,
                                    Tranh luận dùng AI hay không)
  → Tra thêm ref/11 §III-V để chọn kỹ thuật cụ thể nhất phù hợp NL

Bước 5 — Cảnh báo Bloom thấp (tự động khi GV điền B2):
  Nếu kỹ thuật GV chọn ở B2 chỉ kích hoạt Bloom < floor của NL đó:
  → In cảnh báo:
    ⚠️ "Kỹ thuật [X] thường chỉ kích hoạt Bloom [n], thấp hơn floor=[m]
        của [Mã NL]. Xem xét bổ sung hoặc thay bằng: [đề xuất từ nhóm ceiling]."
  → GV đọc cảnh báo và quyết định — engine không chặn.
```

---

## IV. Bảng Bloom × Kỹ thuật — Tra cứu nhanh

| Bloom ceiling | Nhóm kỹ thuật | Kỹ thuật cụ thể (tra thêm ref/11) |
|:---:|---|---|
| ≤ 2 | Nhận biết | Bỏ phiếu Đúng/Sai · Ghép cặp khái niệm · Kahoot/Quizizz nhanh · Ai nhanh hơn AI? |
| 3 | Áp dụng | PHT-GeoGebra tự thao tác · PHT-AI (Prompt→kiểm chứng) · Điền khuyết nhóm · Hình ảnh bí ẩn |
| 4 | Phân tích | Mảnh ghép (Jigsaw) · Bể cá (Fishbowl) + tranh luận · Chấm chéo có tiêu chí · Khăn trải bàn |
| 5 | Đánh giá | Sai ở đâu? (lời giải AI có lỗi) · Tranh luận "có nên dùng AI không" · Cặp đôi kiểm tra |
| 6 | Sáng tạo | Giải DQ có số liệu thực · Ra đề bằng AI → tự đánh giá · Tạo sản phẩm số Canva/CapCut |

---

## V. Prompt Mẫu — Tạo Phiếu B1.NL từ B1 Output

Dùng prompt này sau khi hoàn thành B1, trước khi vào B2:

```
Tôi vừa hoàn thành B1 cho bài [TÊN BÀI], lớp [X].
Đây là bài [khái niệm mới / luyện tập / thực tiễn].
Các NL đã chọn:
  - NL Toán: [ví dụ: NL1, NL3]
  - NLS: [ví dụ: NLS5]
  - AI: [ví dụ: AI2, AI3, AI6]

Hãy thực hiện B1.NL theo quy trình trong references/12_phieu_nang_luc.md:

1. Tra bảng Bloom chuẩn (Mục II) theo loại bài đã khai báo
   → điền tự động [floor–ceiling] cho từng NL

2. Xác định ceiling của mỗi NL
   → tra Mục III Bước 4 → gán nhóm kỹ thuật phù hợp

3. Phân bổ từng NL vào Trạm chủ đạo (Trạm 1–4):
   → tra ma trận HĐ × NL trong references/11_nang_luc_phuong_phap.md §II
   → đảm bảo mỗi NL xuất hiện ở ≥ 2 Trạm

4. Tra §III + §V của ref/11 → đề xuất kỹ thuật cụ thể nhất
   khớp với ceiling và Trạm chủ đạo của từng NL

5. Liệt kê bẫy thiết kế cần tránh (cột "Sai lầm thiết kế phổ biến"
   trong ref/11 §I)

6. Kiểm tra checklist chất lượng (4 ô trong Mục I)

7. Hiển thị Phiếu B1.NL hoàn chỉnh theo mẫu Mục I
   → chờ tôi xác nhận "Giữ nguyên" hoặc "Điều chỉnh" trước khi tiếp tục B2.
```

---

## VI. Ví dụ Minh hoạ — Hàm số bậc hai (Lớp 10, Bài khái niệm mới)

**Input B1:**
- Loại bài: Khái niệm mới (KN)
- NL Toán: NL1, NL5
- NLS: NLS5
- AI: AI2, AI3, AI6

**Phiếu B1.NL engine tạo ra:**

```
╔═══════════════════════════════════════════════════════════════════════════╗
║  PHIẾU PHÂN TÍCH NĂNG LỰC — B1.NL                                       ║
║  Bài: Hàm số bậc hai  |  Lớp: 10  |  Tiết: 2 tiết  |  Loại bài: KN     ║
╠══════════╦══════════════╦═══════════╦══════════════════════╦═════════════╣
║ Mã NL    ║ Bloom        ║ Trạm chủ ║ Kỹ thuật tối ưu      ║ Bẫy thiết  ║
║          ║ [floor–ceil] ║ đạo       ║ (ceiling → nhóm)     ║ kế tránh   ║
╠══════════╬══════════════╬═══════════╬══════════════════════╬═════════════╣
║ NL1      ║ [2–4]        ║ T1 + T2  ║ Bỏ phiếu Đúng/Sai   ║ Chỉ hỏi   ║
║          ║              ║           ║ (c4→Phân tích)       ║ tính toán  ║
╠══════════╬══════════════╬═══════════╬══════════════════════╬═════════════╣
║ NL5      ║ [1–3]        ║ T2        ║ PHT-GeoGebra tự thao ║ GV demo,  ║
║          ║              ║           ║ tác (c3→Áp dụng)     ║ HS chỉ xem ║
╠══════════╬══════════════╬═══════════╬══════════════════════╬═════════════╣
║ NLS5     ║ [2–4]        ║ T2 + T3  ║ PHT-GeoGebra câu hỏi ║ GV demo,  ║
║          ║              ║           ║ thám tử (c4→Phân     ║ HS chép KQ ║
║          ║              ║           ║ tích)                ║            ║
╠══════════╬══════════════╬═══════════╬══════════════════════╬═════════════╣
║ AI2      ║ [2–3]        ║ T2 + T3  ║ PHT-AI: viết prompt  ║ Dùng prompt║
║          ║              ║           ║ → đánh giá output    ║ GV viết sẵn║
║          ║              ║           ║ (c3→Áp dụng)         ║            ║
╠══════════╬══════════════╬═══════════╬══════════════════════╬═════════════╣
║ AI3      ║ [3–4]        ║ T3        ║ Tính tay trước →     ║ Hỏi AI mà ║
║          ║              ║           ║ so sánh AI sau       ║ không tính ║
║          ║              ║           ║ (c4→Phân tích)       ║ tay trước  ║
╠══════════╬══════════════╬═══════════╬══════════════════════╬═════════════╣
║ AI6      ║ [2–3]        ║ Phụ lục  ║ Phiếu khai báo AI    ║ Chỉ nhắc  ║
║          ║ (Phụ lục)    ║           ║                      ║ miệng      ║
╚══════════╩══════════════╩═══════════╩══════════════════════╩═════════════╝

── Tổng hợp phân bổ 4 Trạm ──────────────────────────────────────────────
Trạm 1 (KĐ  5–8'):   NL: NL1       | Bloom ceiling: 4 | Kỹ thuật: Bỏ phiếu Đúng/Sai có bẫy
Trạm 2 (HTKT 15–20'): NL: NL5,NLS5 | Bloom ceiling: 4 | Kỹ thuật: PHT-GeoGebra tự thao tác
Trạm 3 (LT  10–15'): NL: NLS5,AI2, | Bloom ceiling: 4 | Kỹ thuật: PHT-AI (tính tay → kiểm chứng)
                          AI3        |                  |
Trạm 4 (VD   5–8'):  NL: NL1       | Bloom ceiling: 4 | Kỹ thuật: Câu chuyện mở đầu → giải DQ

── Kiểm tra chất lượng ──────────────────────────────────────────────────
✅ Mỗi NL xuất hiện ở ≥ 2 Trạm
✅ Trạm 1 chỉ có 1 NL
✅ AI6 ở Phụ lục
✅ Không có Trạm trống

GV xác nhận: □ Giữ nguyên — tiếp tục B2   □ Điều chỉnh: ___
```

*Tra cứu thêm: `11_nang_luc_phuong_phap.md` (kho kỹ thuật đầy đủ) · `SKILL.md §B2` (điền bản đồ 4 Trạm)*
