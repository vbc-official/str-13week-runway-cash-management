import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
