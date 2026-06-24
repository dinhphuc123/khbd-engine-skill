# Quick Reference — KHBD Engine v3.1

## Luồng B0 → B7

```
B0 Thu thập    B1 Năng lực    B2 Giàn giáo   B3 Check
  5 câu hỏi     3 tầng KT      NL→Phương pháp  4 ô ✓
                5 NL Toán       Kỹ thuật/Game
                NLS + AI1–AI6
                    ↓
B4 Soạn KHBD   B5 Xuất docx   B6 Observe     B7 Validate
  4 HĐ × 4 tp   python + OMML   6 câu + Kho    11+6 tiêu chí
```

## Chọn nhanh phương pháp theo NL mục tiêu

```
NL1 Tư duy     → Bỏ phiếu Đúng/Sai + tranh luận · "Sai ở đâu?"
NL2 Mô hình    → DQ thực tế → PT → kiểm chứng thực tế
NL3 GQVĐ       → Bài toán mở không có mẫu · PHT-03 Thẻ Đỏ
NL4 Giao tiếp  → Mảnh ghép + Q&A + Chấm chéo có tiêu chí
NL5 Công cụ    → PHT-GeoGebra HS tự thao tác (không GV demo)
NLS5 GQVĐ số   → PHT-GeoGebra: thay tham số → ghi quan sát → đặt giả thuyết
NLS6 AI        → Prompt → output → kiểm chứng → phân tích chênh lệch
AI2 Prompt     → Viết prompt → output xấu → sửa prompt → cải thiện
AI3 Kiểm chứng → Tính tay trước, AI sau, so sánh bắt buộc
AI6 Đạo đức    → Phiếu khai báo AI trước khi nhận điểm
```

## 3 lỗi hay gặp nhất

1. Chọn phương pháp trước → xây NL sau (ngược quy trình B1→B2)
2. GV demo GeoGebra → HS xem (không phát triển NL5/NLS5)
3. Cho HS dùng prompt viết sẵn → không phát triển AI2

## Lệnh hay dùng

```bash
python3 examples/generate_khbd_example.py   # KHBD đầy đủ
python3 examples/generate_pht_example.py    # PHT 3 màu
python3 examples/generate_kwlh_example.py   # KWLH Flipped
python3 scripts/validate_khbd.py file.md    # Validate V1–V11
```

## Tham chiếu nhanh

```
ref/04   NLS + AI: kho prompt, rubric đạo đức AI
ref/11   NL→Cơ chế→Phương pháp: bảng One-page + PHT-GeoGebra + PHT-AI mẫu
ref/10   Flipped Classroom + KWLH đầy đủ
ref/05   OBSERVE QUICK/FULL/REFINE chi tiết
```
