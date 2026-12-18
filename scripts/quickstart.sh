#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="378"
SKILL_SLUG="str-13week-runway-cash-management"
REPO_URL="https://github.com/vbc-official/str-13week-runway-cash-management.git"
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
  printf '  - %s: %s\n' "Opening Bank Balances" "Cleared cash across all operating, payroll, and reserve bank accounts."
  printf '  - %s: %s\n' "AR Aging & Expected Collections" "Open customer invoices with realistic expected collection weeks."
  printf '  - %s: %s\n' "Payroll & Tax Schedule" "Bi-weekly or semi-monthly gross payroll, benefits, and payroll tax draft dates."
  printf '  - %s: %s\n' "AP & Committed Spend" "Scheduled vendor bills, SaaS renewals, rent, debt repayments, and planned hires."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Rolling 13-week direct cash flow model (base case and downside stress case)"
  printf '%s\n' "2. [ ] Minimum cash buffer and zero-cash-date alert threshold"
  printf '%s\n' "3. [ ] Weekly variance reconciliation log (Forecast vs Bank Actuals)"
  printf '%s\n' "4. [ ] Action list of deferrable outflows and accelerated collection targets"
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
