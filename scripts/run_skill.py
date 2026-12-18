#!/usr/bin/env python3
"""Python runner and input validator for agr-esg-report-sme-supplychain."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "391",
  "slug": "agr-esg-report-sme-supplychain",
  "title": "Lập Báo cáo phát triển bền vững (ESG) cho doanh nghiệp SME chuỗi FDI",
  "description": "Hướng dẫn doanh nghiệp vừa và nhỏ (SME) trong chuỗi cung ứng FDI và xuất khẩu xây dựng Báo cáo ESG tinh gọn theo chuẩn GRI / VSME, thiết lập bộ chỉ số E-S-G cốt lõi, chính sách nội bộ và trả lời bảng đánh giá nhà cung cấp (EcoVadis, Sedex SMETA).",
  "category": "Nông nghiệp, OCOP, HTX & ESG Xanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Ngành nghề & khách hàng FDI",
      "detail": "Lĩnh vực hoạt động, quy mô nhân sự/doanh thu và yêu cầu cụ thể từ khách hàng (GRI, EcoVadis hay bảng câu hỏi riêng)."
    },
    {
      "field": "Số liệu Môi trường (E)",
      "detail": "Tiêu thụ điện, nước, nhiên liệu, lượng rác thải sinh hoạt/nguy hại, nước thải và các sáng kiến tiết kiệm năng lượng."
    },
    {
      "field": "Số liệu Xã hội (S)",
      "detail": "Cơ cấu nhân sự (nam/nữ), tỷ lệ tham gia BHXH, số giờ đào tạo bình quân, số vụ tai nạn lao động, chính sách phúc lợi."
    },
    {
      "field": "Tài liệu Quản trị (G)",
      "detail": "Bộ quy tắc ứng xử (Code of Conduct), chính sách chống hối lộ/tham nhũng, kênh tiếp nhận khiếu nại và bảo mật dữ liệu."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Đánh giá trọng yếu (Materiality Assessment) cho quy mô SME",
      "actions": [
        "Khảo sát nhanh kỳ vọng của 3 nhóm bên liên quan chính: Khách hàng FDI/nhập khẩu, Người lao động và Cơ quan quản lý địa phương.",
        "Chọn lọc 6-10 chủ đề trọng yếu nhất (ví dụ: Phát thải KNK & Năng lượng, Quản lý nước/rác thải, An toàn vệ sinh lao động, Phúc lợi nhân sự, Đạo đức kinh doanh) thay vì ôm đồm hàng trăm chỉ số."
      ]
    },
    {
      "stepTitle": "Thiết lập bộ KPI E-S-G cốt lõi và thu thập dữ liệu năm cơ sở",
      "actions": [
        "Chuẩn hóa công thức đo lường cho các chỉ số bắt buộc: Cường độ năng lượng (kWh/sản phẩm), Tỷ lệ tái chế rác thải (%), Tần suất tai nạn lao động (LTIFR), Tỷ lệ nghỉ việc, Tỷ lệ lao động nữ.",
        "Thu thập số liệu thực tế tối thiểu 1-2 năm gần nhất từ các phòng ban (Nhân sự, EHS, Bảo trì, Kế toán)."
      ]
    },
    {
      "stepTitle": "Ban hành bộ Chính sách ESG nền tảng (ESG Policies)",
      "actions": [
        "Soạn thảo các chính sách ngắn gọn, có chữ ký ban hành của Giám đốc: Chính sách Môi trường, Chính sách Lao động & Nhân quyền (cấm lao động trẻ em/cưỡng bức), Bộ Quy tắc ứng xử nhà cung cấp và Chính sách chống tham nhũng.",
        "Truyền thông và lưu bằng chứng đào tạo các chính sách này cho toàn thể nhân viên."
      ]
    },
    {
      "stepTitle": "Soạn thảo Báo cáo ESG tinh gọn theo cấu trúc GRI / VSME",
      "actions": [
        "Viết báo cáo gồm 5 phần rõ ràng: Thông điệp lãnh đạo, Hồ sơ doanh nghiệp & Chuỗi giá trị, Phân tích trọng yếu, Kết quả thực hiện E-S-G (kèm bảng số liệu so sánh), và Mục tiêu năm tới.",
        "Đính kèm Bảng chỉ mục tham chiếu (GRI Content Index hoặc VSME Mapping) để đối tác FDI tra cứu nhanh."
      ]
    },
    {
      "stepTitle": "Chuyển hóa dữ liệu sang hồ sơ EcoVadis / Sedex và công bố",
      "actions": [
        "Đóng gói các chính sách, số liệu KPI và bằng chứng hành động (hóa đơn, chứng nhận, ảnh hiện trường) đúng định dạng mà cổng EcoVadis hoặc đánh giá viên SMETA yêu cầu.",
        "Xuất bản báo cáo dạng PDF/Web công khai và thiết lập lịch cập nhật dữ liệu ESG hàng quý."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc 3 lớp của EcoVadis/FDI Audit: Chính sách (Policies - chiếm ~25%) + Hành động thực tế (Actions - chiếm ~40%) + Kết quả đo lường được (Results/KPIs - chiếm ~35%). Chỉ có văn bản chính sách suông sẽ bị điểm rất thấp.",
    "Tỷ lệ tần suất tai nạn lao động nghỉ việc (LTIFR) = (Số vụ tai nạn lao động gây nghỉ việc x 1.000.000) / Tổng số giờ làm việc thực tế.",
    "Cường độ phát thải = Tổng phát thải KNK Scope 1 + 2 (tCO2e) / Doanh thu (tỷ đồng) hoặc Tổng sản lượng sản phẩm (tấn)."
  ],
  "pitfalls": [
    "Viết báo cáo ESG như một tài liệu quảng cáo PR nhiều mỹ từ ('xanh', 'bền vững', 'tuyệt đối') nhưng không có số liệu định lượng cụ thể hoặc giấu nhẹm số liệu tiêu cực.",
    "Chính sách ban hành không có ngày hiệu lực, không có chữ ký lãnh đạo và không có bằng chứng đã phổ biến cho công nhân.",
    "Số liệu nhân sự hoặc điện nước trong Báo cáo ESG không khớp với Báo cáo tài chính hoặc Báo cáo quan trắc môi trường đã nộp cho nhà nước."
  ],
  "checklist": [
    "Ma trận Đánh giá trọng yếu (Materiality Matrix) và Bộ 15-20 chỉ số KPI E-S-G cho SME",
    "Bộ 04 Chính sách ESG cốt lõi (Môi trường, Lao động/Nhân quyền, Đạo đức, Chuỗi cung ứng)",
    "Đề cương và Mẫu Báo cáo ESG tinh gọn theo chuẩn GRI / VSME",
    "Checklist bằng chứng sẵn sàng nộp đánh giá EcoVadis / Sedex SMETA"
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
