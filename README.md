# Building a Rolling 13-Week Cash Flow and Runway Forecast (Lập dự báo dòng tiền 13 tuần cuốn chiếu và theo dõi đường băng tiền mặt)

> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-13week-runway-cash-management` | **License:** MIT

- **EN:** Constructs a weekly direct cash-flow forecast and zero-cash-date runway tracker so founders manage real bank liquidity, payroll timing, and vendor payments without surprises.
- **VI:** **Lập dự báo dòng tiền 13 tuần cuốn chiếu và theo dõi đường băng tiền mặt** - Xây dựng bảng dự báo dòng tiền trực tiếp hàng tuần và mốc cạn tiền giúp nhà sáng lập kiểm soát thanh khoản thực tế tại ngân hàng, kỳ trả lương và thanh toán nhà cung cấp.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Building a Rolling 13-Week Cash Flow and Runway Forecast** (**Lập dự báo dòng tiền 13 tuần cuốn chiếu và theo dõi đường băng tiền mặt**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Managing cash tightly when runway is under 12 months or revenue collections are lumpy.
- Replacing accrual P&L guesses with an exact week-by-week bank balance forecast.
- Preparing weekly cash review rituals for founders, CFOs, or board finance committees.

**Sample Prompts (EN / VI):**
- *"Use `str-13week-runway-cash-management` to execute Building a Rolling 13-Week Cash Flow and Runway Forecast for my current project."*
- *"Áp dụng skill `str-13week-runway-cash-management` (Lập dự báo dòng tiền 13 tuần cuốn chiếu và theo dõi đường băng tiền mặt) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Building a Rolling 13-Week Cash Flow and Runway Forecast."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Track actual cash clearing the bank (direct method) rather than accrual revenue or booked invoices.
- Model payroll, taxes, rent, and debt service on exact calendar due dates to catch intra-month troughs.
- Roll the forecast forward every Monday and reconcile prior-week actuals against forecast to sharpen accuracy.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Opening Bank Balances** | Cleared cash across all operating, payroll, and reserve bank accounts. |
| **AR Aging & Expected Collections** | Open customer invoices with realistic expected collection weeks. |
| **Payroll & Tax Schedule** | Bi-weekly or semi-monthly gross payroll, benefits, and payroll tax draft dates. |
| **AP & Committed Spend** | Scheduled vendor bills, SaaS renewals, rent, debt repayments, and planned hires. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Opening Bank Balances": "<Cleared cash across all operating, payroll, and >",
  "AR Aging & Expected Collections": "<Open customer invoices with realistic expected c>",
  "Payroll & Tax Schedule": "<Bi-weekly or semi-monthly gross payroll, benefit>",
  "AP & Committed Spend": "<Scheduled vendor bills, SaaS renewals, rent, deb>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Set Up Weekly Calendar Grid
  - Create 13 consecutive weekly columns anchored to Friday week-ending dates plus a prior-week actuals column.
  - Input starting cleared cash across all operating accounts, excluding restricted cash or security deposits.

### Step 2: Schedule Expected Cash Inflows
  - Map expected customer collections by week based on historical payment lag rather than invoice issue date.
  - Separate committed recurring inflows from probability-weighted pipeline or pending grant/tax refunds.

### Step 3: Map Fixed and Variable Cash Outflows
  - Place payroll, contractor runs, rent, and loan payments in the exact weeks cash leaves the bank.
  - Add vendor AP bills, variable COGS/ad spend, and credit card auto-pay sweeps.

### Step 4: Calculate Weekly Net Cash and Trough Runway
  - Compute Ending Cash = Beginning Cash + Total Cash In - Total Cash Out for each of the 13 weeks.
  - Identify the lowest intra-quarter cash trough and check against the minimum operating cash buffer.

### Step 5: Run Downside Stress Case and Weekly Variance
  - Model a downside case with 20% slower collections and zero uncontracted sales to find the true zero-cash date.
  - Establish a Monday reconciliation cadence comparing prior-week forecast vs bank statement actuals.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Ending Cash(t) = Beginning Cash(t) + Cash Receipts(t) - Cash Disbursements(t).
- Zero-Cash Date = First week where projected unrestricted Ending Cash falls below minimum payroll buffer.
- Monthly Average Burn Runway = Unrestricted Cash / Trailing 3-Month Average Net Cash Burn.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Forecasting on monthly averages and missing a mid-month payroll + rent collision that overdrafts the account.
- [!] Counting optimistic new sales bookings as immediate week-1 cash instead of applying realistic DSO lag.
- [!] Failing to update the sheet weekly, turning it into a stale static spreadsheet.

### Verification Checklist
- [ ] Rolling 13-week direct cash flow model (base case and downside stress case)
- [ ] Minimum cash buffer and zero-cash-date alert threshold
- [ ] Weekly variance reconciliation log (Forecast vs Bank Actuals)
- [ ] Action list of deferrable outflows and accelerated collection targets

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/str-13week-runway-cash-management.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\str-13week-runway-cash-management` (Windows) or `~/.gemini/config/plugins/str-13week-runway-cash-management` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/str-13week-runway-cash-management/` into `.agents/skills/str-13week-runway-cash-management` or `.claude/skills/str-13week-runway-cash-management`.

### Repository Layout / Cấu trúc tệp
```text
str-13week-runway-cash-management/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/str-13week-runway-cash-management/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
