# KHBD Engine Skill

Công cụ soạn thảo Kế hoạch bài dạy (KHBD) chuẩn Công văn 5512 môn Toán THPT theo phương pháp thiết kế ngược (Backward Design), tích hợp Năng lực số (TT 02/2025/TT-BGDĐT) và Năng lực AI (AI1-AI6).

## Tính năng chính
* **Thiết kế ngược (Backward Design)**: Xác định mục tiêu đầu ra 3 tầng Bloom trước khi thiết kế hoạt động học tập.
* **Quy tắc 4 hoạt động / Tiết dạy**: Đảm bảo mỗi tiết học đơn lẻ có đầy đủ 4 hoạt động riêng biệt (Khởi động, Hình thành kiến thức, Luyện tập, Vận dụng).
* **Kiểm định chất lượng tự động**: Công cụ `validate_khbd.py` kiểm tra tự động 15 tiêu chuẩn chất lượng sư phạm.
* **Xuất bản Equation Editor thực**: Chuyển đổi công thức Toán học từ LaTeX sang Office Math (OMML) chuẩn của Microsoft Word.
* **Căn chỉnh baseline vectơ**: Cải tiến căn chỉnh dấu toán học và mũi tên vectơ đẹp mắt.

## Cách chạy dự án
Cài đặt thư viện:
```bash
pip install python-docx latex2mathml mathml2omml lxml
```

Chạy ví dụ xuất giáo án:
```bash
python examples/generate_vecto_example.py
```
