#!/usr/bin/env python3
"""
validate_khbd.py — Kiểm định 11 tiêu chí chất lượng KHBD
Chạy: python3 validate_khbd.py khbd.md
Hoặc: python3 validate_khbd.py khbd.json
"""
import sys, json, re

# Đảm bảo in tiếng Việt không bị lỗi font trên Windows Console
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

CRITERIA = [
    ("V1",  "A", "PrBL",   "Tình huống PrBL có ở Mở đầu"),
    ("V2",  "A", "PrBL",   "Driving Question theo Gold Standard"),
    ("V3",  "A", "PrBL",   "Sợi chỉ đỏ HĐ1↔HĐ4"),
    ("V4",  "B", "DH",     "Backward Design 3 tầng có động từ đo được"),
    ("V5",  "B", "DH",     "HS tự khám phá trước ở HTKT"),
    ("V6",  "B", "DH",     "PHT-03 phân hóa 3 tầng"),
    ("V7",  "B", "DH",     "Individual Accountability ở Luyện tập"),
    ("V8",  "C", "NLS",    "Mã NLS chuẩn TT 02/2025"),
    ("V9",  "C", "AI",     "Prompt AI mẫu cho HS"),
    ("V10", "C", "AI",     "Rubric Đạo đức AI trong Phụ lục"),
    ("V11", "D", "HC",     "BTVN đủ 5W1H-RM"),
    ("V12", "E", "5512",   "Sản phẩm + Tiêu chí mỗi HĐ (cột 3)"),
    ("V13", "E", "5512",   "PHT-00 kiểm tra Điểm A (3 kịch bản)"),
    ("V14", "E", "5512",   "YCCĐ trích từ Chương trình 2018 và đo được"),
    ("V15", "E", "5512",   "Mỗi tiết dạy soạn đầy đủ 4 hoạt động"),
]

DOUBLE_WEIGHT = {"A", "B"}  # Nhóm A và B tính ×2

def check_4_activities_per_period(text):
    periods = re.split(r'tiết\s+\d+', text, flags=re.IGNORECASE)
    if len(periods) <= 1:
        text_lower = text.lower()
        return (
            all(hd in text_lower for hd in ["hoạt động 1", "hoạt động 2", "hoạt động 3", "hoạt động 4"]) or
            all(hd in text_lower for hd in ["hđ1", "hđ2", "hđ3", "hđ4"]) or
            all(hd in text_lower for hd in ["trạm 1", "trạm 2", "trạm 3", "trạm 4"])
        )
    for part in periods[1:]:
        part_lower = part.lower()
        has_all_4 = (
            all(hd in part_lower for hd in ["hoạt động 1", "hoạt động 2", "hoạt động 3", "hoạt động 4"]) or
            all(hd in part_lower for hd in ["hđ1", "hđ2", "hđ3", "hđ4"]) or
            all(hd in part_lower for hd in ["trạm 1", "trạm 2", "trạm 3", "trạm 4"])
        )
        if not has_all_4:
            return False
    return True

# Từ khóa kiểm tra (heuristic) cho file Markdown
KEYWORD_CHECKS = {
    "V1":  lambda t: any(x in t for x in ["prbl","driving question","dq","tình huống","bài toán thực"]),
    "V2":  lambda t: "driving question" in t.lower() or "dq" in t.lower(),
    "V3":  lambda t: ("hđ4" in t.lower() or "vận dụng" in t.lower()) and ("dq" in t.lower() or "driving" in t.lower()),
    "V4":  lambda t: all(x in t.lower() for x in ["nền tảng","chuẩn","mở rộng"]) or all(x in t.lower() for x in ["bloom","tầng"]),
    "V5":  lambda t: "hs tự" in t.lower() or "khám phá" in t.lower(),
    "V6":  lambda t: all(x in t.lower() for x in ["xanh","vàng","đỏ"]),
    "V7":  lambda t: "cá nhân" in t.lower() and ("luyện tập" in t.lower() or "hđ3" in t.lower()),
    "V8":  lambda t: bool(re.search(r'\d+\.\d+\.NC1[a-z]', t)),
    "V9":  lambda t: "prompt" in t.lower() and ("ai" in t.lower() or "gemini" in t.lower() or "chatgpt" in t.lower()),
    "V10": lambda t: "đạo đức" in t.lower() and "ai" in t.lower() or "rubric" in t.lower() and "ai" in t.lower(),
    "V11": lambda t: all(x in t.lower() for x in ["what","when","how","result","measure"]) or
                     all(x in t.lower() for x in ["5w1h","btvn"]),
    "V12": lambda t: "sản phẩm" in t.lower() and "tiêu chí" in t.lower() and "đánh giá" in t.lower(),
    "V13": lambda t: "pht-00" in t.lower() or ("điểm a" in t.lower() and (">70%" in t or "50-70%" in t)),
    "V14": lambda t: "yccd" in t or "yccđ" in t or "chương trình 2018" in t.lower(),
    "V15": check_4_activities_per_period,
}

def validate_text(text):
    results = {}
    text_lower = text.lower()
    for code, grp, cat, desc in CRITERIA:
        check_fn = KEYWORD_CHECKS.get(code)
        if code == "V15":
            passed = check_fn(text)
        else:
            passed = check_fn(text_lower) if check_fn else False
        results[code] = {"group": grp, "cat": cat, "desc": desc, "passed": passed}
    return results

def validate_json(data):
    results = {}
    for code, grp, cat, desc in CRITERIA:
        # JSON validation is more precise
        if code == "V1":  passed = bool(data.get("dq"))
        elif code == "V2": passed = len(data.get("dq","")) > 20
        elif code == "V3": passed = bool(data.get("dq")) and len(data.get("hoat_dong",[])) >= 4
        elif code == "V4": d=data.get("diem_b",{}); passed = all(d.get(k) for k in ["tang1","tang2","tang3"])
        elif code == "V5": passed = not any("giang" in str(hd).lower() or "gv giải thích trước" in str(hd).lower() for hd in data.get("hoat_dong",[]))
        elif code == "V6": passed = bool(data.get("pht_3_tang"))
        elif code == "V7": passed = any("cá nhân" in str(hd).lower() for hd in data.get("hoat_dong",[]))
        elif code == "V8": passed = bool(data.get("nls")) and len(data.get("nls",[])) >= 1
        elif code == "V9": passed = bool(data.get("ai_prompt_mau"))
        elif code == "V10": passed = bool(data.get("rubric_ai"))
        elif code == "V11": btvn=data.get("btvn",{}); passed = all(btvn.get(k) for k in ["what","when","how","result","measure"])
        elif code == "V12": passed = all("san_pham" in str(hd).lower() and "tieu_chi" in str(hd).lower() for hd in data.get("hoat_dong",[])) if data.get("hoat_dong") else False
        elif code == "V13": passed = bool(data.get("pht_00"))
        elif code == "V14": passed = bool(data.get("yccd_2018"))
        elif code == "V15":
            hoat_dongs = data.get("hoat_dong", [])
            tiets = set()
            for hd in hoat_dongs:
                t = hd.get("tiet") or hd.get("period")
                if t:
                    tiets.add(t)
            if not tiets:
                passed = len(hoat_dongs) >= 4
            else:
                passed = True
                for t in tiets:
                    t_hds = [hd for hd in hoat_dongs if (hd.get("tiet") or hd.get("period")) == t]
                    if len(t_hds) < 4:
                        passed = False
                        break
        else: passed = False
        results[code] = {"group": grp, "cat": cat, "desc": desc, "passed": passed}
    return results

def score_and_report(results):
    total_score = 0
    max_score = 0
    lines = []
    for code, grp, cat, desc in CRITERIA:
        r = results[code]
        weight = 2 if grp in DOUBLE_WEIGHT else 1
        pts = weight if r["passed"] else 0
        total_score += pts
        max_score += weight
        status = "✅" if r["passed"] else "❌"
        lines.append(f"  {status} {code} [{grp}·{cat}] {desc}")

    pct = round(total_score / max_score * 100)
    if total_score == max_score:       verdict = "✅ XUẤT FILE ĐƯỢC"
    elif total_score >= max_score*0.8: verdict = "⚠️  XUẤT + CẦN SỬA SAU"
    else:                              verdict = "❌ SỬA TRƯỚC KHI XUẤT"

    print("=" * 55)
    print("  KHBD VALIDATOR — 14 Tiêu chí CV 5512")
    print("=" * 55)
    for l in lines: print(l)
    print("-" * 55)
    print(f"  Điểm: {total_score}/{max_score} ({pct}%)  →  {verdict}")
    print("=" * 55)

    failed = [c for c,r in results.items() if not r["passed"]]
    if failed:
        print("\n  Lệnh sửa nhanh:")
        for c in failed:
            print(f"    #FIX {c}  — {results[c]['desc']}")
    return total_score == max_score

# Tiêu chí bổ sung cho FLIPPED CLASSROOM (F1-F6)
FLIPPED_CRITERIA = [
    ("F1", "FLIPPED", "Video bài giảng ≤12 phút"),
    ("F2", "FLIPPED", "HĐ1 là kiểm tra nhanh, không phải warm-up"),
    ("F3", "FLIPPED", "HĐ2 dựa trên dữ liệu cột W của PHT-KWLH"),
    ("F4", "FLIPPED", "Không có 'GV giảng bài mới' trên lớp"),
    ("F5", "FLIPPED", "PHT-KWLH đủ 4 cột K-W-L-H đúng thời điểm"),
    ("F6", "FLIPPED", "Có kế hoạch dự phòng nếu HS chưa xem video"),
]

FLIPPED_CHECKS = {
    "F1": lambda t: ("video" in t.lower() or "flipped" in t.lower()),
    "F2": lambda t: ("kiểm tra" in t.lower() and "hđ1" in t.lower()),
    "F3": lambda t: ("cột w" in t.lower() or "kwlh" in t.lower()),
    "F4": lambda t: "gv giảng bài mới" not in t.lower(),
    "F5": lambda t: all(x in t.lower() for x in ["cột k", "cột w", "cột l", "cột h"])
                    or all(x in t.lower() for x in ["know", "want", "learned", "how"]),
    "F6": lambda t: "dự phòng" in t.lower() or "plan b" in t.lower(),
}


def main():
    if len(sys.argv) < 2:
        print("Dùng: python3 validate_khbd.py <file.md|file.json>")
        sys.exit(1)
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        content = f.read()
    if path.endswith(".json"):
        data = json.loads(content)
        results = validate_json(data)
    else:
        results = validate_text(content)
    ok = score_and_report(results)
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
