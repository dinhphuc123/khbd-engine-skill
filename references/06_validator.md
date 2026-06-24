# Validator — 11 tiêu chí chất lượng KHBD

## Nhóm A — PrBL (trọng số ×2)

| # | Tiêu chí | Kiểm tra | Fail → |
|---|---|---|---|
| V1 | Tình huống PrBL ở HĐ1 | Có "bài toán thực tế + vấn đề mở"? | Bổ sung DQ |
| V2 | DQ chuẩn Gold Standard | Vai trò + Quyết định + Câu hỏi mở? | Viết lại DQ |
| V3 | Sợi chỉ đỏ HĐ1↔HĐ4 | Cùng 1 bài toán xuất hiện ở cả 2? | Điều chỉnh HĐ4 |

## Nhóm B — Chất lượng dạy học (trọng số ×2)

| # | Tiêu chí | Kiểm tra | Fail → |
|---|---|---|---|
| V4 | Backward Design 3 tầng | Có đủ Nền tảng/Chuẩn/Mở rộng với động từ đo được? | Viết lại mục tiêu |
| V5 | HS tự khám phá ở HĐ2 | Không có "GV giảng trực tiếp trước"? | Đảo thứ tự HĐ2 |
| V6 | PHT-03 phân hóa 3 tầng | Có đủ 3 mức với số câu rõ ràng? | Chạy #PHT LT |
| V7 | Individual Accountability | HĐ3 có yêu cầu làm cá nhân + kiểm tra cá nhân? | Sửa HĐ3 |

## Nhóm C — NLS + AI (bắt buộc 2025–2026)

| # | Tiêu chí | Kiểm tra | Fail → |
|---|---|---|---|
| V8 | Mã NLS chuẩn TT 02/2025 | Có ≥1 mã X.Y.NC1z + địa chỉ tích hợp? | Chạy #NLS |
| V9 | Prompt AI mẫu cho HS | Có ≥1 prompt cụ thể trong KHBD? | Bổ sung prompt |
| V10 | Rubric Đạo đức AI | Rubric có 4 tiêu chí AI Ethics trong Phụ lục? | Bổ sung rubric |

## Nhóm D — Hành chính

| # | Tiêu chí | Kiểm tra | Fail → |
|---|---|---|---|
| V11 | BTVN đủ 5W1H-RM | Có đủ 8 yếu tố (What/Where/Why/Who/When/How/Result/Measure)? | Viết lại BTVN |

## Nhóm E — CV 5512 §4 + Năng lực Chương trình 2018 *(bổ sung 2025)*

| # | Tiêu chí | Kiểm tra | Fail → |
|---|---|---|---|
| V12 | Sản phẩm + Tiêu chí mỗi HĐ | Mỗi HĐ có cột 3: Sản phẩm cụ thể (không phải "HS làm bài") + Tiêu chí quan sát được? | Bổ sung cột 3 bảng HĐ |
| V13 | PHT-00 kiểm tra Điểm A | PHT-00 (3 câu, 5 phút) được thiết kế? Có xử lý 3 kịch bản: >70% / 50–70% / <50%? | Thêm PHT-00 + xử lý kịch bản |
| V14 | YCCĐ trích từ Chương trình 2018 | YCCĐ trong B1.1 khớp với `ref/14`? Không dùng "hiểu/biết/nắm"? | Tra `ref/14`, viết lại động từ |

## Thang điểm

```
14/14 ✅  →  Xuất file được (chuẩn chuyên nghiệp)
12–13/14 ⚠️  →  Xuất + ghi chú sửa sau
≤11/14 ❌  →  YÊU CẦU SỬA TRƯỚC khi xuất
```

## Lệnh

```
#VALIDATE          → Chạy đầy đủ V1–V14
#SCORE             → Báo cáo điểm từng tiêu chí (kèm nhóm E mới)
#FIX V12           → Bổ sung cột Sản phẩm + Tiêu chí cho tất cả HĐ
#FIX V13           → Sinh PHT-00 tự động từ YCCĐ đã có
#FIX V14           → Tra ref/14, viết lại YCCĐ bằng động từ đo được
#FIX ALL           → Sửa toàn bộ tiêu chí chưa đạt
```
