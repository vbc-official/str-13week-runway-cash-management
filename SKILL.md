---
name: str-13week-runway-cash-management
description: >-
  Use when: Managing cash tightly when runway is under 12 months or revenue collections are lumpy. Constructs a weekly direct cash-flow forecast and zero-cash-date runway tracker so founders manage real bank liquidity, payroll timing, and vendor payments without surprises. Produces: Rolling 13-week direct cash flow model (base case and downside stress case). | Kích hoạt khi cần: Lập dự báo dòng tiền 13 tuần cuốn chiếu và theo dõi đường băng tiền mặt - Xây dựng bảng dự báo dòng tiền trực tiếp hàng tuần và mốc cạn tiền giúp nhà sáng lập kiểm soát thanh khoản thực tế tại ngân hàng, kỳ trả lương và thanh toán nhà cung cấp..
---

# Building a Rolling 13-Week Cash Flow and Runway Forecast (Lập dự báo dòng tiền 13 tuần cuốn chiếu và theo dõi đường băng tiền mặt)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-13week-runway-cash-management`
> **VI Summary:** Xây dựng bảng dự báo dòng tiền trực tiếp hàng tuần và mốc cạn tiền giúp nhà sáng lập kiểm soát thanh khoản thực tế tại ngân hàng, kỳ trả lương và thanh toán nhà cung cấp.

## 1. When to Use / Khi nào kích hoạt
- Managing cash tightly when runway is under 12 months or revenue collections are lumpy.
- Replacing accrual P&L guesses with an exact week-by-week bank balance forecast.
- Preparing weekly cash review rituals for founders, CFOs, or board finance committees.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Track actual cash clearing the bank (direct method) rather than accrual revenue or booked invoices.
- Model payroll, taxes, rent, and debt service on exact calendar due dates to catch intra-month troughs.
- Roll the forecast forward every Monday and reconcile prior-week actuals against forecast to sharpen accuracy.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Opening Bank Balances** | Cleared cash across all operating, payroll, and reserve bank accounts. |
| **AR Aging & Expected Collections** | Open customer invoices with realistic expected collection weeks. |
| **Payroll & Tax Schedule** | Bi-weekly or semi-monthly gross payroll, benefits, and payroll tax draft dates. |
| **AP & Committed Spend** | Scheduled vendor bills, SaaS renewals, rent, debt repayments, and planned hires. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Ending Cash(t) = Beginning Cash(t) + Cash Receipts(t) - Cash Disbursements(t).
- Zero-Cash Date = First week where projected unrestricted Ending Cash falls below minimum payroll buffer.
- Monthly Average Burn Runway = Unrestricted Cash / Trailing 3-Month Average Net Cash Burn.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Forecasting on monthly averages and missing a mid-month payroll + rent collision that overdrafts the account.
- [!] Counting optimistic new sales bookings as immediate week-1 cash instead of applying realistic DSO lag.
- [!] Failing to update the sheet weekly, turning it into a stale static spreadsheet.

### Verification Checklist
- [ ] Rolling 13-week direct cash flow model (base case and downside stress case)
- [ ] Minimum cash buffer and zero-cash-date alert threshold
- [ ] Weekly variance reconciliation log (Forecast vs Bank Actuals)
- [ ] Action list of deferrable outflows and accelerated collection targets
