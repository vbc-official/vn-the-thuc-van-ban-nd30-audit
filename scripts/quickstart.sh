#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="501"
SKILL_SLUG="vn-the-thuc-van-ban-nd30-audit"
REPO_URL="https://github.com/vbc-official/vn-the-thuc-van-ban-nd30-audit.git"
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
  printf '  - %s: %s\n' "Loại văn bản" "Công văn, Quyết định, Tờ trình, Báo cáo, Thông báo, Biên bản hoặc Quy chế."
  printf '  - %s: %s\n' "Cơ quan/Tổ chức ban hành" "Tên cơ quan chủ quản (nếu có) và tên đầy đủ của cơ quan/doanh nghiệp ban hành."
  printf '  - %s: %s\n' "Nội dung dự thảo" "Toàn văn nội dung dự thảo, danh sách căn cứ pháp lý, bảng biểu (nếu có) và nơi nhận."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Văn bản đạt chuẩn 100% thông số A4, lề, phông Times New Roman 13-14 và số trang ẩn trang 1"
  printf '%s\n' "2. [ ] Đầy đủ Quốc hiệu, Tiêu ngữ, Số/ký hiệu, Địa danh ngày tháng, Trích yếu, Nơi nhận kết thúc ./."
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
