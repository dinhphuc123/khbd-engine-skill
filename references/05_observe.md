# OBSERVE ENGINE — Nhật ký phản tư sau tiết dạy

> Tiết dạy kết thúc là dữ liệu đầu vào cho lần dạy tốt hơn.

---

## QUICK MODE (5 phút — 12 câu)

AI hỏi từng câu, GV trả lời ngắn (≤1 dòng mỗi câu):

```
NHÓM A — THỜI GIAN
  Q1. HĐ nào vượt thời gian? (KĐ/HTKT/LT/VD/Không)
  Q2. Tổng thực tế: ___ phút (kế hoạch: ___ phút)

NHÓM B — HỌC SINH
  Q3. Số HS hoàn thành PHT-03: ___ / ___
  Q4. Tầng PHổ biến nhất: Xanh___/Vàng___/Đỏ___
  Q5. Lỗi sai phổ biến nhất (1 câu):
  Q6. HS nổi bật cần theo dõi:

NHÓM C — HOẠT ĐỘNG
  Q7. HĐ thành công nhất: KĐ/HTKT/LT/VD
  Q8. HĐ cần điều chỉnh: ___ — lý do ngắn:
  Q9. DQ giải được: Đầy đủ/Một phần/Chưa

NHÓM D — NLS + AI
  Q10. Khó khăn kỹ thuật số:
  Q11. HS dùng AI: Đúng hướng/Lạm dụng/Không dùng

NHÓM E — TỔNG KẾT
  Q12. Nếu dạy lại, thay đổi đầu tiên là gì?
```

**Đầu ra — SNAPSHOT CARD:**
```
╔══════════════════════════════════════════╗
║ SNAPSHOT [Bài] · [Lớp] · [Ngày]        ║
║ ⭐ _/5  |  Thời gian: ±___ phút        ║
║ PHT: ___X · ___V · ___Đ · ___chưa xong ║
║ Lỗi #1: [mô tả]                         ║
║ DQ: [Đầy đủ/Một phần/Chưa]             ║
║ HĐ tốt: ___ · HĐ cần sửa: ___          ║
║ Ghi chú bài sau: [tự động từ Q12]       ║
╚══════════════════════════════════════════╝
```

---

## FULL MODE (10–15 phút)

### PHẦN 1 — Mở đầu
```
F1.1  DQ kích thích tò mò: [1–5] + ghi chú
F1.2  Câu HS hỏi ngoài dự kiến:
F1.3  Thời gian thực: ___ phút · Lệch vì:
F1.4  PHT-00: HS điền được ___% · Ô bỏ trống nhiều nhất:
F1.5  Câu chuyển tiếp có tự nhiên không? Thay đổi đề xuất:
```

### PHẦN 2 — Hình thành kiến thức
```
F2.1  Kỹ thuật: ___ · Đánh giá [1–5]:
F2.2  Nhóm khó khăn nhất: ___ · Nguyên nhân:
F2.3  GV có giảng trực tiếp trước HS không? Có/Không · Thời điểm:
F2.4  GeoGebra/tool số: vấn đề kỹ thuật:
F2.5  KT HS tự xây dựng tốt: ___ · GV vẫn phải cứu:
```

### PHẦN 3 — Luyện tập
```
F3.1  PHT-03: Xanh___/Vàng___/Đỏ___ · Nhận xét phân bố:
F3.2  Top 3 lỗi sai:
      Lỗi 1: ___ (___HS) · Lỗi 2: ___ (___HS) · Lỗi 3: ___ (___HS)
F3.3  Chấm chéo: chính xác? HS trao đổi bất đồng?
F3.4  HS hoàn thành sớm: ___ · HS không hoàn thành: ___
F3.5  PHT cần điều chỉnh độ khó: Xanh(±)/Vàng(±)/Đỏ(±)
```

### PHẦN 4 — Vận dụng + NLS + AI
```
F4.1  DQ giải được: ___/___nhóm · Mắc kẹt ở đâu:
F4.2  AI usage:
      □ Đúng Prompt mẫu + kiểm chứng  □ Copy nguyên  □ Không dùng  □ Không kiểm chứng
F4.3  Rubric AI: trung thực khai báo? Trường hợp đáng ghi nhận:
F4.4  Sản phẩm số: chất lượng · Nhóm đáng trưng bày:
F4.5  BTVN 5W1H-RM: HS hiểu rõ? Câu hỏi phát sinh:
```

---

## OBSERVE REFINE — DELTA → ACTION

Gọi `#OBSERVE REFINE` sau QUICK hoặc FULL:

```
╔══════════════════════════════════════════════════════╗
║ DELTA REPORT — KH vs Thực tế                       ║
╠══════════════════════════════════════════════════════╣
║ HĐ1  KH: __' → TT: __' (±__') → Điều chỉnh: ___  ║
║ HĐ2  [Lỗi quan sát] → Điều chỉnh: ___             ║
║ HĐ3  Lỗi #1 [n HS] → Thêm câu B/PHT: ___          ║
║ HĐ4  DQ rate: __/__ → Thêm scaffold: ___           ║
║ NLS  [Sự cố kỹ thuật] → Phương án dự phòng: ___   ║
╠══════════════════════════════════════════════════════╣
║ Tổng thay đổi: __  →  #REFINE APPLY / SELECTIVE   ║
╚══════════════════════════════════════════════════════╝
```

**Lệnh tiếp theo:**
- `#REFINE APPLY` — áp dụng tất cả đề xuất
- `#REFINE SELECTIVE` — chọn từng thay đổi
- `#REFINE PREVIEW` — xem trước KHBD sau khi điều chỉnh
- `#REFINE DIFF` — so sánh KHBD cũ vs mới

---

## OBSERVE COMPARE

Sau ≥2 lần OBSERVE cùng bài:

```
#OBSERVE COMPARE [Lần 1] vs [Lần 2]
```

Đầu ra:
- Bảng so sánh 4 HĐ: thời gian · phân bố PHT · DQ rate
- Lỗi sai **chung** (cả 2 lớp) → ưu tiên sửa PHT-03
- Lỗi sai **riêng** (1 lớp) → nguyên nhân từ kiến thức nền
- Kỹ thuật hiệu quả hơn giữa 2 lớp

---

## OBSERVE REPORT

```
#OBSERVE REPORT WORD  → .docx (nộp hồ sơ tổ chuyên môn)
#OBSERVE REPORT MD    → Markdown (Notion / Google Docs cá nhân)
#OBSERVE REPORT JSON  → Lưu database tiết dạy dài hạn
```

Cấu trúc báo cáo:
```
1. Thông tin tiết dạy
2. Đánh giá tổng thể (⭐ /5)
3. Phân tích 4 HĐ (DELTA từng HĐ)
4. Dữ liệu HS (phân bố PHT · lỗi top 3 · danh sách can thiệp)
5. NLS + AI
6. Danh sách điều chỉnh KHBD
7. Ghi chú cho bài tiếp theo (Carry-Forward Notes)
```

---

## Quy tắc OBSERVE

| # | Quy tắc |
|---|---|
| O1 | QUICK trong 24h sau tiết — ký ức mờ nhanh |
| O2 | FULL trước khi rời trường — 10' ngay sau > 60' hôm sau |
| O3 | Lỗi sai ≥ 5 HS → bắt buộc vào REFINE |
| O4 | Không REFINE APPLY mà không đọc từng DELTA |
| O5 | Sau 3 OBSERVE cùng bài → chạy COMPARE |
| O6 | Không dùng OBSERVE để "chấm điểm bản thân" — dùng để cải tiến hệ thống |
| O7 | **Không soạn lại KHBD từ đầu sau mỗi tiết — chỉ tinh chỉnh 1–2 điểm cụ thể** (nguyên tắc cốt lõi, tránh REFINE quá tay làm mất cấu trúc đã ổn định) |
