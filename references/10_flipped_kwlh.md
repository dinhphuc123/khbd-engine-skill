# Layer 12 — FLIPPED CLASSROOM + KWLH

> Khác biệt cốt lõi với KWLH truyền thống (skill `day-hoc-cap-2`): ở đó
> K+W làm đầu giờ, GV giảng bài giữa giờ, L+H làm cuối giờ — TRONG 1 tiết.
> Ở đây, K+W làm TẠI NHÀ trước tiết (cùng lúc xem video bài giảng), GV
> KHÔNG giảng bài trên lớp, toàn bộ thời gian lớp dành cho luyện tập sâu
> và vận dụng — đúng tinh thần "đảo ngược": tiếp nhận kiến thức ở nhà,
> xây dựng kỹ năng trên lớp.

---

## Kích hoạt

```
#FLIPPED [tên bài] [lớp] [n tiết]   → Soạn KHBD theo mô hình đảo ngược
#KWLH [tên bài]                      → Tạo riêng Phiếu KWLH 4 cột
#FLIPPED CHECK                        → Kiểm tra điều kiện khả thi trước khi soạn
```

---

## Điều kiện khả thi (`#FLIPPED CHECK`)

Lớp học đảo ngược **không phải lúc nào cũng phù hợp**. Hỏi trước khi soạn:

```
□ HS có thiết bị xem video tại nhà không? (điện thoại/máy tính + mạng)
□ HS có thói quen tự học tối thiểu không? (nếu lớp đầu cấp, có thể chưa quen)
□ Nội dung bài có phù hợp dạng video 8–12 phút không? (bài quá trừu tượng
  cần tương tác trực tiếp có thể không phù hợp đảo ngược hoàn toàn)
□ Có kênh giao bài trước được không? (Google Classroom, Zalo nhóm lớp)
```

Nếu ≥1 điều kiện KHÔNG đạt (đặc biệt với lớp DTNT thiếu thiết bị) →
chuyển sang **"Đảo ngược bán phần"**: phát tài liệu đọc giấy in thay video,
hoặc dành 10 phút đầu giờ cho HS đọc tại lớp (không đúng nghĩa "ở nhà"
nhưng vẫn giữ được cấu trúc K-W trước / L-H sau).

---

## Cấu trúc 3 giai đoạn — thay thế hoàn toàn 4 Trạm cũ

```
┌─────────────────────┐   ┌──────────────────────────┐   ┌─────────────────────┐
│  TRƯỚC GIỜ HỌC      │   │  TRONG GIỜ HỌC           │   │  SAU GIỜ HỌC        │
│  (Tại nhà, 15–20')  │   │  (Trên lớp, 45')         │   │  (Tại nhà)          │
├─────────────────────┤   ├──────────────────────────┤   ├─────────────────────┤
│  Xem video bài giảng│   │  KHÔNG giảng bài mới     │   │  Mở rộng vận dụng   │
│  Điền PHT-KWLH:     │   │  KIỂM TRA nhanh (5')     │   │  Hoàn thiện cột H   │
│    cột K + cột W    │   │  → xác nhận đã xem video │   │  của Phiếu KWLH     │
│                     │   │  LUYỆN TẬP SÂU (25-30')  │   │                     │
│                     │   │  → cá nhân + nhóm        │   │                     │
│                     │   │  VẬN DỤNG (10-15')       │   │                     │
│                     │   │  → bài toán thực tiễn    │   │                     │
│                     │   │  Điền PHT-KWLH: cột L    │   │                     │
└─────────────────────┘   └──────────────────────────┘   └─────────────────────┘
```

### Ánh xạ sang 4 Hoạt động CV 5512 (vẫn giữ cấu trúc hành chính bắt buộc)

| HĐ CV 5512 | Trong mô hình đảo ngược |
|---|---|
| **HĐ1 Mở đầu** | KHÔNG còn là warm-up tạo hứng thú — trở thành **kiểm tra nhanh mức độ tự học** (5 câu trắc nghiệm/đúng-sai về nội dung video) + chữa nhanh điểm hay sai |
| **HĐ2 Hình thành KT** | KHÔNG còn là khám phá từ đầu — trở thành **củng cố + đào sâu** điểm HS còn lờ mờ sau khi xem video (dựa trên cột W và kết quả kiểm tra HĐ1) |
| **HĐ3 Luyện tập** | Mở rộng thời lượng (vì không mất thời gian giảng) — PHT-03 phân hóa 3 tầng như cũ, có thể tăng độ khó vì nền đã có |
| **HĐ4 Vận dụng** | Giữ nguyên DQ + kết nối thực tiễn, thêm bước điền cột L của Phiếu KWLH ngay cuối giờ |

---

## PHT-KWLH — Cấu trúc 4 cột chuẩn

```
phieuKWLH:
  tieuDe: "Phiếu Tự học KWLH — [Tên bài]"
  k_thoi_diem: "Tại nhà, trước khi xem video"
  w_thoi_diem: "Tại nhà, sau khi xem video"
  l_thoi_diem: "Trên lớp, cuối giờ"
  h_thoi_diem: "Tại nhà, sau giờ học"
  cacCau:
    K:
      - "Em đã biết gì liên quan đến [chủ đề] trước khi xem video?"
      - "Vẽ nháp 1 hình/đồ thị em nhớ được (nếu có)."
    W:
      - "Sau khi xem video, 3 điều em còn thắc mắc:"
      - "Phần nào trong video em phải xem lại từ 2 lần trở lên?"
    L:
      - "Công thức/khái niệm quan trọng nhất em học được hôm nay: $...$"
      - "Điều làm em bất ngờ nhất trong giờ luyện tập."
    H:
      - "Bài toán thực tế em có thể giải bằng kiến thức này:"
      - "Kế hoạch ôn tập: hôm nay làm gì, mai ôn lại gì?"
```

### Mẫu PHT-KWLH — Bài Hàm số bậc hai

```
┌──────────────────────────────────────────────────────────────────┐
│  K – TÔI ĐÃ BIẾT          (Tại nhà, TRƯỚC khi xem video)        │
├──────────────────────────────────────────────────────────────────┤
│  1. Viết 2 điều em đã biết về hàm số bậc nhất $y=ax+b$:        │
│     _________________________________________________            │
│  2. Em nghĩ đồ thị hàm số bậc hai sẽ có hình dạng gì?            │
│     _________________________________________________            │
├──────────────────────────────────────────────────────────────────┤
│  W – TÔI MUỐN BIẾT        (Tại nhà, SAU khi xem video)          │
├──────────────────────────────────────────────────────────────────┤
│  1. Phần nào trong video em phải xem lại?                       │
│     _________________________________________________            │
│  2. Câu hỏi em muốn GV giải đáp thêm trên lớp:                  │
│     _________________________________________________            │
├──────────────────────────────────────────────────────────────────┤
│  L – TÔI ĐÃ HỌC ĐƯỢC      (Trên lớp, CUỐI giờ)                  │
├──────────────────────────────────────────────────────────────────┤
│  1. Công thức tọa độ đỉnh: $x_0 = $ __________                  │
│  2. Bài tập khó nhất em vừa giải đúng:                           │
│     _________________________________________________            │
├──────────────────────────────────────────────────────────────────┤
│  H – TÔI SẼ VẬN DỤNG      (Tại nhà, SAU giờ học)                │
├──────────────────────────────────────────────────────────────────┤
│  1. Bài toán thực tế dùng được kiến thức này:                   │
│     _________________________________________________            │
│  2. Kế hoạch ôn tập 3 ngày tới: ______________________            │
└──────────────────────────────────────────────────────────────────┘
```

---

## Quy trình triển khai cho GV (B0 mở rộng riêng cho FLIPPED)

```
TUẦN TRƯỚC TIẾT HỌC:
  1. Tạo video bài giảng 8–12 phút → gọi skill `video-bai-giang`
     (đã có sẵn "Kịch bản 3: Flipped Classroom")
  2. Giao video + PHT-KWLH (cột K+W) qua Google Classroom/Zalo,
     hạn nộp trước giờ học 1 ngày

TRƯỚC GIỜ HỌC (GV chuẩn bị):
  3. Đọc nhanh cột W của 5–10 HS → xác định điểm chung HS còn vướng
  4. Điều chỉnh trọng tâm HĐ2 (đào sâu) theo đúng điểm vướng đó —
     KHÔNG đào sâu dàn trải, chỉ tập trung đúng chỗ HS hỏi nhiều nhất

TRÊN LỚP:
  5. HĐ1: Kiểm tra nhanh 5 câu (Kahoot/giấy) — xác nhận đã xem video
  6. HĐ2: Đào sâu đúng trọng tâm đã xác định ở bước 4 (10-15')
  7. HĐ3: Luyện tập PHT-03 phân hóa (25-30' — DÀI HƠN bình thường)
  8. HĐ4: Vận dụng + giải DQ + điền cột L của PHT-KWLH

SAU GIỜ HỌC:
  9. HS điền cột H tại nhà, nộp lại cùng BTVN
  10. GV đọc nhanh cột H → đưa vào #OBSERVE để điều chỉnh video lần sau
```

---

## Khi nào dùng FLIPPED, khi nào không

| Phù hợp đảo ngược | Không nên đảo ngược |
|---|---|
| Bài có nội dung lý thuyết rõ ràng, dễ trình bày qua video (công thức, định lý) | Bài cần thao tác trực tiếp với GeoGebra/dụng cụ mà HS khó tự làm ở nhà |
| Lớp đã quen nề nếp tự học, có kênh giao bài ổn định | Lớp đầu cấp (10) tuần đầu — chưa quen quy trình |
| GV có thời gian chuẩn bị video trước ≥1 tuần | Bài đột xuất, không đủ thời gian chuẩn bị |
| Bài có nhiều dạng bài tập cần luyện sâu trên lớp | Bài chủ yếu là khám phá/thực nghiệm — phù hợp PBL hơn |

---

## Checklist chất lượng riêng cho FLIPPED + KWLH

| # | Tiêu chí | Fail → |
|---|---|---|
| F1 | Video bài giảng ≤ 12 phút, có chỗ dừng tương tác | Cắt ngắn / chia 2 video |
| F2 | HĐ1 là kiểm tra nhanh, KHÔNG phải warm-up game thông thường | Sửa lại HĐ1 |
| F3 | HĐ2 đào sâu dựa trên dữ liệu thật từ cột W, không đào sâu chung chung | Đọc lại PHT-KWLH trước khi soạn HĐ2 |
| F4 | Tuyệt đối không có "GV giảng bài mới" trên lớp | Chuyển nội dung đó vào video |
| F5 | PHT-KWLH đủ 4 cột, mỗi cột đúng thời điểm (nhà/lớp) | Bổ sung cột thiếu |
| F6 | Có kế hoạch dự phòng nếu >30% HS chưa xem video | Thêm bước B trong HĐ1: cho 5' xem lại tại lớp |
