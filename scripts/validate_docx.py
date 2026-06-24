#!/usr/bin/env python3
"""
validate_docx.py — Kiểm tra tính toàn vẹn và định dạng tệp DOCX xuất ra từ khbd-engine.
Hỗ trợ chạy độc lập trên Windows và Linux không phụ thuộc môi trường Sandbox.
"""
import sys
import os

# Đảm bảo in tiếng Việt không bị lỗi font trên Windows Console
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

try:
    from docx import Document
except ImportError:
    print("Lỗi: Chưa cài đặt thư viện 'python-docx'. Vui lòng chạy:")
    print("pip install python-docx")
    sys.exit(1)

def validate_docx(file_path):
    if not os.path.exists(file_path):
        print(f"Lỗi: Không tìm thấy tệp '{file_path}'")
        return False

    print("=" * 60)
    print(f"  BẮT ĐẦU KIỂM TRA TỆP: {os.path.basename(file_path)}")
    print("=" * 60)

    try:
        doc = Document(file_path)
    except Exception as e:
        print(f"❌ KHÔNG MỞ ĐƯỢC FILE DOCX: {e}")
        return False

    print("✅ Mở tệp DOCX thành công.")
    
    # Kiểm tra số lượng đoạn văn và bảng biểu
    num_paras = len(doc.paragraphs)
    num_tables = len(doc.tables)
    print(f"- Số lượng đoạn văn: {num_paras}")
    print(f"- Số lượng bảng biểu: {num_tables}")

    # Kiểm tra cấu trúc các bảng tổ chức hoạt động (đối với KHBD)
    invalid_tables = 0
    for idx, table in enumerate(doc.tables):
        # Bảng tổ chức hoạt động chuẩn 5512 mới có 3 cột
        num_cols = len(table.columns)
        if num_cols < 2 or num_cols > 3:
            print(f"⚠️ Cảnh báo: Bảng số {idx + 1} có {num_cols} cột (Kỳ vọng: 3 cột cho HĐ dạy học hoặc 2 cột GV/HS cũ)")
            invalid_tables += 1

    # Kiểm tra các công thức toán học thô chưa được render (dạng $...$)
    unrendered_formulas = []
    for p_idx, para in enumerate(doc.paragraphs):
        if "$" in para.text:
            # Kiểm tra xem có dấu $ lẻ loi chưa được render thành OMML không
            # (Trừ các trường hợp chú thích hoặc ký hiệu đô-la thực tế)
            text = para.text
            parts = text.split("$")
            if len(parts) > 1 and len(parts) % 2 == 0:
                unrendered_formulas.append((p_idx + 1, text[:50] + "..."))

    if unrendered_formulas:
        print(f"⚠️ Cảnh báo: Phát hiện {len(unrendered_formulas)} đoạn chứa dấu '$' chưa khớp cặp (có thể công thức chưa render):")
        for line, preview in unrendered_formulas[:5]:
            print(f"  - Đoạn dòng {line}: {preview}")

    print("-" * 60)
    if invalid_tables == 0:
        print("🎉 KẾT QUẢ: TỆP ĐẠT TIÊU CHUẨN ĐỊNH DẠNG CƠ BẢN!")
        print("=" * 60)
        return True
    else:
        print(f"⚠️ KẾT QUẢ: Hoàn thành với {invalid_tables} cảnh báo.")
        print("=" * 60)
        return True

def main():
    if len(sys.argv) < 2:
        print("Sử dụng: python validate_docx.py <path_to_file.docx>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    success = validate_docx(file_path)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
