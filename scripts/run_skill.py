#!/usr/bin/env python3
"""Python runner and input validator for str-13week-runway-cash-management."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "378",
  "slug": "str-13week-runway-cash-management",
  "title": "Building a Rolling 13-Week Cash Flow and Runway Forecast",
  "description": "Constructs a weekly direct cash-flow forecast and zero-cash-date runway tracker so founders manage real bank liquidity, payroll timing, and vendor payments without surprises.",
  "category": "Startup, SaaS & Business Finance",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Opening Bank Balances",
      "detail": "Cleared cash across all operating, payroll, and reserve bank accounts."
    },
    {
      "field": "AR Aging & Expected Collections",
      "detail": "Open customer invoices with realistic expected collection weeks."
    },
    {
      "field": "Payroll & Tax Schedule",
      "detail": "Bi-weekly or semi-monthly gross payroll, benefits, and payroll tax draft dates."
    },
    {
      "field": "AP & Committed Spend",
      "detail": "Scheduled vendor bills, SaaS renewals, rent, debt repayments, and planned hires."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Set Up Weekly Calendar Grid",
      "actions": [
        "Create 13 consecutive weekly columns anchored to Friday week-ending dates plus a prior-week actuals column.",
        "Input starting cleared cash across all operating accounts, excluding restricted cash or security deposits."
      ]
    },
    {
      "stepTitle": "Schedule Expected Cash Inflows",
      "actions": [
        "Map expected customer collections by week based on historical payment lag rather than invoice issue date.",
        "Separate committed recurring inflows from probability-weighted pipeline or pending grant/tax refunds."
      ]
    },
    {
      "stepTitle": "Map Fixed and Variable Cash Outflows",
      "actions": [
        "Place payroll, contractor runs, rent, and loan payments in the exact weeks cash leaves the bank.",
        "Add vendor AP bills, variable COGS/ad spend, and credit card auto-pay sweeps."
      ]
    },
    {
      "stepTitle": "Calculate Weekly Net Cash and Trough Runway",
      "actions": [
        "Compute Ending Cash = Beginning Cash + Total Cash In - Total Cash Out for each of the 13 weeks.",
        "Identify the lowest intra-quarter cash trough and check against the minimum operating cash buffer."
      ]
    },
    {
      "stepTitle": "Run Downside Stress Case and Weekly Variance",
      "actions": [
        "Model a downside case with 20% slower collections and zero uncontracted sales to find the true zero-cash date.",
        "Establish a Monday reconciliation cadence comparing prior-week forecast vs bank statement actuals."
      ]
    }
  ],
  "rules": [
    "Ending Cash(t) = Beginning Cash(t) + Cash Receipts(t) - Cash Disbursements(t).",
    "Zero-Cash Date = First week where projected unrestricted Ending Cash falls below minimum payroll buffer.",
    "Monthly Average Burn Runway = Unrestricted Cash / Trailing 3-Month Average Net Cash Burn."
  ],
  "pitfalls": [
    "Forecasting on monthly averages and missing a mid-month payroll + rent collision that overdrafts the account.",
    "Counting optimistic new sales bookings as immediate week-1 cash instead of applying realistic DSO lag.",
    "Failing to update the sheet weekly, turning it into a stale static spreadsheet."
  ],
  "checklist": [
    "Rolling 13-week direct cash flow model (base case and downside stress case)",
    "Minimum cash buffer and zero-cash-date alert threshold",
    "Weekly variance reconciliation log (Forecast vs Bank Actuals)",
    "Action list of deferrable outflows and accelerated collection targets"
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
