#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="391"
SKILL_SLUG="agr-esg-report-sme-supplychain"
REPO_URL="https://github.com/vbc-official/agr-esg-report-sme-supplychain.git"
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
  printf '  - %s: %s\n' "Ngành nghề & khách hàng FDI" "Lĩnh vực hoạt động, quy mô nhân sự/doanh thu và yêu cầu cụ thể từ khách hàng (GRI, EcoVadis hay bảng câu hỏi riêng)."
  printf '  - %s: %s\n' "Số liệu Môi trường (E)" "Tiêu thụ điện, nước, nhiên liệu, lượng rác thải sinh hoạt/nguy hại, nước thải và các sáng kiến tiết kiệm năng lượng."
  printf '  - %s: %s\n' "Số liệu Xã hội (S)" "Cơ cấu nhân sự (nam/nữ), tỷ lệ tham gia BHXH, số giờ đào tạo bình quân, số vụ tai nạn lao động, chính sách phúc lợi."
  printf '  - %s: %s\n' "Tài liệu Quản trị (G)" "Bộ quy tắc ứng xử (Code of Conduct), chính sách chống hối lộ/tham nhũng, kênh tiếp nhận khiếu nại và bảo mật dữ liệu."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Ma trận Đánh giá trọng yếu (Materiality Matrix) và Bộ 15-20 chỉ số KPI E-S-G cho SME"
  printf '%s\n' "2. [ ] Bộ 04 Chính sách ESG cốt lõi (Môi trường, Lao động/Nhân quyền, Đạo đức, Chuỗi cung ứng)"
  printf '%s\n' "3. [ ] Đề cương và Mẫu Báo cáo ESG tinh gọn theo chuẩn GRI / VSME"
  printf '%s\n' "4. [ ] Checklist bằng chứng sẵn sàng nộp đánh giá EcoVadis / Sedex SMETA"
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
