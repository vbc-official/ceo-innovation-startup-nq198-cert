#!/usr/bin/env python3
"""Python runner and input validator for ceo-innovation-startup-nq198-cert."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "481",
  "slug": "ceo-innovation-startup-nq198-cert",
  "title": "Lập hồ sơ xác nhận Doanh nghiệp khởi nghiệp ĐMST hưởng ưu đãi NQ 198/2025",
  "description": "Hướng dẫn rà soát điều kiện, chuẩn bị hồ sơ chứng minh yếu tố đổi mới sáng tạo và thực hiện thủ tục đề nghị xác nhận Doanh nghiệp khởi nghiệp sáng tạo (Startup ĐMST) để tiếp cận các chính sách ưu đãi thuế, mặt bằng và hỗ trợ theo Nghị quyết 198/2025/QH15.",
  "category": "Chiến lược CEO, Quản trị & Khởi nghiệp",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Hồ sơ pháp lý doanh nghiệp",
      "detail": "Giấy chứng nhận ĐKDN (kiểm tra thời gian thành lập, cơ cấu sở hữu, lĩnh vực kinh doanh)."
    },
    {
      "field": "Tài liệu chứng minh yếu tố ĐMST",
      "detail": "Bằng sáng chế, giải pháp hữu ích, bản quyền phần mềm, sản phẩm công nghệ mới hoặc mô hình kinh doanh đột phá."
    },
    {
      "field": "Báo cáo tài chính & Chỉ số tăng trưởng",
      "detail": "Doanh thu, chi phí R&D, tốc độ tăng trưởng hoặc văn bản cam kết đầu tư từ quỹ ĐMST/nhà đầu tư."
    },
    {
      "field": "Đề án/Thuyết minh dự án khởi nghiệp ĐMST",
      "detail": "Mô tả bài toán thị trường, giải pháp công nghệ, tính mới, khả năng mở rộng (scalability) và tác động kinh tế - xã hội."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Đối chiếu điều kiện tiêu chuẩn Startup ĐMST theo quy định hiện hành",
      "actions": [
        "Kiểm tra thời gian hoạt động (thường không quá 05 năm kể từ ngày cấp ĐKDN lần đầu theo chuẩn DNNVV khởi nghiệp sáng tạo) và không thuộc trường hợp sáp nhập/chia tách biến tướng.",
        "Đánh giá căn cứ chứng minh tính đổi mới sáng tạo: sở hữu tài sản trí tuệ, sản phẩm mới chưa từng có trên thị trường, hoặc đã được quỹ đầu tư khởi nghiệp sáng tạo/tổ chức hỗ trợ ĐMST uy tín lựa chọn đầu tư."
      ]
    },
    {
      "stepTitle": "Hoàn thiện bộ hồ sơ chứng minh quyền sở hữu trí tuệ và R&D",
      "actions": [
        "Tập hợp Giấy chứng nhận đăng ký bản quyền tác giả phần mềm, đơn/bằng độc quyền sáng chế, giải pháp hữu ích hoặc hợp đồng chuyển giao công nghệ.",
        "Hạch toán tách bạch chi phí R&D, chi phí phát triển sản phẩm mới trên sổ sách kế toán để chứng minh tỷ trọng đầu tư cho ĐMST."
      ]
    },
    {
      "stepTitle": "Soạn thảo Thuyết minh dự án khởi nghiệp sáng tạo",
      "actions": [
        "Trình bày rõ 5 phần: Tính cấp thiết của vấn đề, Công nghệ/Mô hình kinh doanh lõi khác biệt, Bằng chứng thị trường (Traction/Pilot), Năng lực đội ngũ sáng lập và Kế hoạch sử dụng ưu đãi.",
        "Đảm bảo số liệu kỹ thuật và tài chính nhất quán tuyệt đối với báo cáo thuế và hồ sơ gọi vốn."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ đề nghị xác nhận tại cơ quan có thẩm quyền",
      "actions": [
        "Xác định đầu mối tiếp nhận tại địa phương (Sở Khoa học và Công nghệ hoặc Trung tâm Đổi mới sáng tạo / Ban quản lý khu công nghệ cao tùy cơ chế địa phương).",
        "Nộp hồ sơ trực tiếp hoặc qua Cổng dịch vụ công, chuẩn bị phiên giải trình trực tiếp trước Hội đồng thẩm định nếu được yêu cầu."
      ]
    },
    {
      "stepTitle": "Kích hoạt các gói ưu đãi sau khi được xác nhận",
      "actions": [
        "Làm việc với bộ phận kế toán - thuế để áp dụng đúng thời điểm các ưu đãi miễn, giảm thuế TNDN/TNCN (như miễn thuế cho thu nhập từ chuyển nhượng cổ phần, phần vốn góp vào doanh nghiệp khởi nghiệp ĐMST theo NQ 198/2025).",
        "Theo dõi nghĩa vụ báo cáo định kỳ và lưu giữ hồ sơ chứng minh điều kiện ưu đãi để phục vụ thanh tra, quyết toán thuế."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc chứng minh tính ĐMST: Phải gắn với tài sản trí tuệ hợp pháp hoặc sản phẩm/mô hình kinh doanh mới có khả năng tăng trưởng nhanh, không phải kinh doanh thương mại thuần túy.",
    "Quy tắc hạch toán riêng: Thu nhập và chi phí từ hoạt động khởi nghiệp ĐMST được hưởng ưu đãi thuế phải hạch toán riêng biệt với các hoạt động kinh doanh thông thường khác.",
    "Lưu ý hiệu lực văn bản hướng dẫn: Luôn đối chiếu Nghị định/Thông tư hướng dẫn thi hành mới nhất của NQ 198/2025/QH15 tại thời điểm nộp hồ sơ."
  ],
  "pitfalls": [
    "Chỉ sao chép ý tưởng kinh doanh truyền thống hoặc mở đại lý bán hàng nhưng lại nộp hồ sơ xin xác nhận Startup ĐMST.",
    "Không tách bạch chi phí và doanh thu ĐMST trên sổ sách kế toán, dẫn đến bị cơ quan thuế xuất toán khi quyết toán ưu đãi.",
    "Chưa đăng ký quyền sở hữu trí tuệ (bản quyền phần mềm, nhãn hiệu, sáng chế) đứng tên pháp nhân công ty mà vẫn đứng tên cá nhân founder."
  ],
  "checklist": [
    "Bảng tự đánh giá mức độ đáp ứng tiêu chí Startup ĐMST theo NQ 198/2025 & NĐ 80/2021.",
    "Bản Thuyết minh dự án khởi nghiệp ĐMST chuẩn hóa phục vụ thẩm định.",
    "Danh mục tài liệu chứng minh SHTT, R&D và hồ sơ năng lực đội ngũ.",
    "Kế hoạch hạch toán thuế và danh sách các ưu đãi áp dụng sau khi có văn bản xác nhận."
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
