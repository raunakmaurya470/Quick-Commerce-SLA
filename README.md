
# Quick-Commerce Delivery SLA Diagnostic (Mumbai & Bengaluru)

## Part A: Clean Data and the Baseline

### A1. Clean the Data (`clean.py`)
Reconciliation output from `python clean.py`:
- **Raw rows:** 20,702
- **Exact duplicates removed:** 240 (*If skipped:* inflates order counts and distorts compliance.)
- **Test records removed (`customer_id = test_01`):** 30 (*If skipped:* 1.0-minute synthetic rows artificially inflate compliance.)
- **City standardized & cluster merged from `dark_stores.csv`:** (*If skipped:* 6 city spelling variants fragment totals and block cluster analysis.)
- **Clean rows:** 20,432 (**Cancelled:** 660 | **Delivered:** 19,772)

### A2. KPI Card — SLA Compliance
- **Name:** SLA Compliance
- **Definition:** Percentage of delivered orders reaching the customer within 10 minutes.
- **Formula:** `(Delivered orders with delivery_minutes <= 10) / (Total delivered orders) * 100`
- **Counted On:** Delivered orders only (`status = 'delivered'`).
- **Target:** 90.0% in every city | **Starting Point:** 84.26% overall (W1: 86.51% -> W4: 81.26%).
- **Boundary Check (`<= 10` vs `< 10`):** `<= 10` gives **84.26%** (16,659/19,772); `< 10` gives **83.38%** (16,486/19,772). Exactly **173 orders** sit at 10.0 minutes (0.88 percentage-point shift). Published version: `<= 10`.

### A3. Baseline (`sql/a3_baseline.sql` & Pandas)
- **Overall:** 19,772 delivered | **84.26%**
- **Bengaluru:** 9,825 delivered | **84.92%**
- **Mumbai:** 9,947 delivered | **83.60%**
- **Weekly:** W1: **86.51%** (4,936) | W2: **85.52%** (4,960) | W3: **83.73%** (4,935) | W4: **81.26%** (4,941)

### A4. Stakeholders
- **Manage Closely:** Regional Operations Director, City Operations Heads.
- **Keep Satisfied:** Finance.
- **Keep Informed:** Dark-Store Managers, Data Team.
- **Ask / Need / Build:** Find why SLA is falling -> Weekly Monday review by day-part, cluster, and category -> Automated pipeline, diagnostic memo, and Tableau dashboard.

---

## Part B: Segment and Diagnose

### B1. By Time of Day (`sql/b1_daypart.sql`)
| Day-Part | Orders (Late) | Compliance |
|---|---|---|
| **Evening (19-21)** | 7,387 (2,197) | **70.26%** |
| Morning (07-10) | 3,509 (274) | 92.19% |
| Midday (11-14) | 3,253 (240) | 92.62% |
| Afternoon (15-18) | 3,739 (268) | 92.83% |
| Night (22-23) | 1,884 (134) | 92.89% |

### B2. By Dark-Store Cluster (`sql/b2_clusters.sql`)
- **Bengaluru:** Whitefield **74.46%** (#1 worst, 633 late), Koramangala 88.31%, Indiranagar 88.50%, HSR Layout 88.53%.
- **Mumbai:** Lower Parel 83.43% (#1), Andheri West 83.62%, Powai 83.66%, Bandra 83.72% (tight 0.29-pt spread; ranks not operationally meaningful).

### B3. By Category (`analysis.py`)
- Fruits & Vegetables: **80.07%** (Mumbai: **74.34%**, Bengaluru: **85.99%**; Evening: 61.35%, Non-Evening: 88.77%).
- Ice Cream & Frozen: **83.07%** (Evening: 72.34%, Non-Evening: **93.67%** — Simpson's paradox; not a real category bottleneck).

### B4. Top 3 Bottleneck Patterns (Overall late rate = 15.7445%)
1. **Evening (19-21):** 7,387 orders | 70.26% compliance | **+1,034.0 excess late orders**.
2. **Whitefield Cluster:** 2,478 orders | 74.46% compliance | **+242.9 excess late orders**.
3. **Mumbai x Fruits & Vegetables:** 1,968 orders | 74.34% compliance | **+195.1 excess late orders**.

### B5. Evidence Check (95% Confidence Intervals)
- **Evening vs Other:** +2.08 min, 95% CI **[2.00, 2.15]** (Significant)
- **Whitefield vs Other Clusters:** +1.34 min, 95% CI **[1.23, 1.45]** (Significant)
- **Mumbai F&V vs Other Mumbai Cats:** +1.33 min, 95% CI **[1.20, 1.45]** (Significant)
- **Ice Cream vs Grocery (All Hours):** +0.23 min, 95% CI **[0.10, 0.36]** (Confounded by Evening)
- **Ice Cream vs Grocery (Outside Evening):** -0.11 min, 95% CI **[-0.25, 0.02]** (Includes 0 — NOT a bottleneck)

---

## Part C: Dashboard Specification
See [`dashboard_spec.md`](dashboard_spec.md) for full C1-C3 details.

---

## Part D: AI-Assisted Analysis with Verification

### D1. First-Read Prompt
- **Task:** Exploratory first read of `orders_raw.csv` for data quality and 10-minute SLA baseline.
- **Constraints:** Use only listed columns, compute all numbers in Python, list assumptions, never guess missing metrics.

### D2. Audit of 8 Errors
1. "20,702 orders" -> 20,432 real unique orders (240 dups + 30 tests).
2. "Mumbai delivered 3,380" -> 9,947 delivered (3,380 missed `mumbai` and `Mumbai `).
3. "CSAT 4.2/5" -> Hallucinated; no satisfaction column exists.
4. "Avg 7.7 min means promise met" -> 15.74% (3,113 orders) are late; average hides tail.
5. "Fastest 1.0 min" -> `test_01` artifact; real min is 2.6 min.
6. "12-point drop (86.5% to 81.3%)" -> Arithmetic error; actual drop is 5.25 percentage points.
7. "Rider shortage" -> Unsupported causal claim; no rider column exists.
8. "Close worst cluster" -> Overgeneralization; non-evening is >92% and closing destroys revenue.

### D3. Reusable Pipeline
Implemented in `pipeline.py` (`clean()`, `check()`, `summarize()`).

---

## Part E: Decision, Explainer, Extension, and Quality

### E1. Decision Memo (to Regional Operations Director)
- **Decision Required:** Approve targeted audits for Evening (19-21), Whitefield, and Mumbai Fruits & Vegetables to restore 90% SLA.
- **Recommendation:** Audit Evening picking/dispatch (City Ops Heads, 10 Dec 2026); review Whitefield catchment radius (Bengaluru Ops Head, 15 Dec 2026); inspect Mumbai F&V prep vs Bengaluru benchmark (Mumbai Ops Head, 12 Dec 2026).
- **Limitations:** No rider, staffing, or traffic columns—root causes remain **cause unknown** until on-ground audits.

### E2. Manager Explainer
84% compliance means 84 of 100 delivered orders arrive within 10 minutes. Averages under 8 minutes hide late orders (five 6-min orders + one 15-min order = 7.5 min average, yet one customer waited 15 min). A 95% confidence interval shows the plausible range of true delay; if it stays above zero (Evening: +2.00 to +2.15 min), the problem is real; if it crosses zero (Ice Cream outside Evening), it is random noise.

### E3. Extension — X3: Weekly Evening Trend
| Week | Evening Share | Evening Compliance | Non-Evening Compliance |
|---|---|---|---|
| Week 1 | 35.09% | 75.81% | 92.29% |
| Week 2 | 36.01% | 72.17% | 93.04% |
| Week 3 | 37.75% | 69.03% | 92.64% |
| Week 4 | 40.60% | 64.91% | 92.44% |

Both rising Evening share (+5.51 pts) and falling Evening compliance (-10.90 pts) drove the overall drop while non-evening stayed >92%.

### E4. AI-Use Log & Validation Note
Used Gemini to draft Python/SQL scripts and structure the report; verified all numbers locally by executing `make_data.py`, `clean.py`, `pipeline.py`, and `analysis.py`.

### E5. How to Run
```bash
python make_data.py && python clean.py && python pipeline.py && python analysis.py
