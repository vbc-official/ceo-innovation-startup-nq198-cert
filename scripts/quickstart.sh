#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="481"
SKILL_SLUG="ceo-innovation-startup-nq198-cert"
REPO_URL="https://github.com/vbc-official/ceo-innovation-startup-nq198-cert.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Hồ sơ pháp lý doanh nghiệp" "Giấy chứng nhận ĐKDN (kiểm tra thời gian thành lập, cơ cấu sở hữu, lĩnh vực kinh doanh)."
  printf '  - %s: %s\n' "Tài liệu chứng minh yếu tố ĐMST" "Bằng sáng chế, giải pháp hữu ích, bản quyền phần mềm, sản phẩm công nghệ mới hoặc mô hình kinh doanh đột phá."
  printf '  - %s: %s\n' "Báo cáo tài chính & Chỉ số tăng trưởng" "Doanh thu, chi phí R&D, tốc độ tăng trưởng hoặc văn bản cam kết đầu tư từ quỹ ĐMST/nhà đầu tư."
  printf '  - %s: %s\n' "Đề án/Thuyết minh dự án khởi nghiệp ĐMST" "Mô tả bài toán thị trường, giải pháp công nghệ, tính mới, khả năng mở rộng (scalability) và tác động kinh tế - xã hội."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tự đánh giá mức độ đáp ứng tiêu chí Startup ĐMST theo NQ 198/2025 & NĐ 80/2021."
  printf '%s\n' "2. [ ] Bản Thuyết minh dự án khởi nghiệp ĐMST chuẩn hóa phục vụ thẩm định."
  printf '%s\n' "3. [ ] Danh mục tài liệu chứng minh SHTT, R&D và hồ sơ năng lực đội ngũ."
  printf '%s\n' "4. [ ] Kế hoạch hạch toán thuế và danh sách các ưu đãi áp dụng sau khi có văn bản xác nhận."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
