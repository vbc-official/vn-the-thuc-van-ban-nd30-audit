#!/usr/bin/env python3
"""Python runner and input validator for vn-the-thuc-van-ban-nd30-audit."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "501",
  "slug": "vn-the-thuc-van-ban-nd30-audit",
  "title": "Kiểm tra và Chuẩn hóa Kỹ thuật Trình bày Văn bản Hành chính theo Nghị định 30/2020/NĐ-CP",
  "description": "Kiểm soát 100% thông số khổ giấy A4 (210 x 297 mm), định lề (trên/dưới 20-25 mm, trái 30-35 mm, phải 15-20 mm), phông Times New Roman Unicode TCVN 6909:2001 cỡ 13-14 chữ đen, đánh số trang Ả Rập canh giữa lề trên ẩn trang 1 và 9 thành phần thể thức Phụ lục I Nghị định 30/2020/NĐ-CP.",
  "category": "Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Loại văn bản",
      "detail": "Công văn, Quyết định, Tờ trình, Báo cáo, Thông báo, Biên bản hoặc Quy chế."
    },
    {
      "field": "Cơ quan/Tổ chức ban hành",
      "detail": "Tên cơ quan chủ quản (nếu có) và tên đầy đủ của cơ quan/doanh nghiệp ban hành."
    },
    {
      "field": "Nội dung dự thảo",
      "detail": "Toàn văn nội dung dự thảo, danh sách căn cứ pháp lý, bảng biểu (nếu có) và nơi nhận."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chuẩn hóa khổ giấy, định hướng và lề trang A4",
      "actions": [
        "Thiết lập khổ giấy A4 (210 mm x 297 mm) trình bày theo chiều dài (portrait); chỉ xoay ngang (297 mm x 210 mm) đối với bảng biểu rộng không tách phụ lục riêng.",
        "Cài đặt lề trang: lề trên 20-25 mm, lề dưới 20-25 mm, lề trái 30-35 mm, lề phải 15-20 mm."
      ]
    },
    {
      "stepTitle": "Thiết lập phông chữ, bảng mã và kỹ thuật đánh số trang",
      "actions": [
        "Áp dụng phông chữ Times New Roman, bảng mã Unicode (TCVN 6909:2001), màu chữ đen tuyệt đối.",
        "Nội dung chính dùng cỡ chữ 13 hoặc 14, kiểu chữ đứng; lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; giãn đoạn tối thiểu 6 pt.",
        "Đánh số trang bằng chữ số Ả Rập (2, 3, 4...), cỡ 13-14, kiểu đứng, canh giữa lề trên và ẩn số trang 1."
      ]
    },
    {
      "stepTitle": "Kiểm tra 9 thành phần thể thức Phụ lục I Nghị định 30/2020/NĐ-CP",
      "actions": [
        "Kiểm tra Quốc hiệu (12-13 pt in hoa đậm) và Tiêu ngữ (13-14 pt đậm) kèm đường kẻ ngang nét liền bằng độ dài dòng chữ.",
        "Kiểm tra Tên cơ quan ban hành (12-13 pt in hoa đậm, đường kẻ ngang dưới dài 1/3 đến 1/2), Số/ký hiệu (13 pt đứng), Địa danh và ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0 phía trước).",
        "Kiểm tra phần Ký ban hành, Chức vụ người ký, Nơi nhận (11 pt đứng, kết thúc bằng dấu ./.) và xuất bản in PDF kiểm tra tràn trang."
      ]
    }
  ],
  "rules": [
    "Lề trang chuẩn: Trên 20-25 mm | Dưới 20-25 mm | Trái 30-35 mm | Phải 15-20 mm.",
    "Số trang: chữ số Ả Rập, cỡ 13-14, đứng, canh giữa lề trên, ẩn số trang 1 (Different First Page).",
    "Ngày tháng năm: ngày 01-09 và tháng 01, 02 bắt buộc viết 2 chữ số (ví dụ: ngày 05 tháng 02 năm 2026)."
  ],
  "pitfalls": [
    "Quên ẩn số trang 1 hoặc đặt số trang ở lề dưới thay vì canh giữa lề trên.",
    "Dùng phông Arial/Calibri/VNI-Times hoặc gõ sai cỡ chữ trích yếu Công văn (12-13 pt đứng).",
    "Đánh số chữ ký hoặc để chữ ký mồ côi đứng một mình sang trang mới."
  ],
  "checklist": [
    "Văn bản đạt chuẩn 100% thông số A4, lề, phông Times New Roman 13-14 và số trang ẩn trang 1",
    "Đầy đủ Quốc hiệu, Tiêu ngữ, Số/ký hiệu, Địa danh ngày tháng, Trích yếu, Nơi nhận kết thúc ./."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
