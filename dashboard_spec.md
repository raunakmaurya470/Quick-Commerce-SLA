````markdown
# Dashboard Specification — Quick-Commerce Delivery SLA

## C1. Five Worksheets
1. **Overall SLA KPI Card**
   * **Question:** Are we hitting the 90% target? | **Chart:** Big Number (BAN) | **Shelves:** Text mark | **Colour:** Red (<90%) / Green (>=90%) | **Filters:** `status = delivered`, City | **Values:** 84.26% (vs 90.0% target).
2. **Weekly Compliance Trend**
   * **Question:** Is SLA improving or worsening? | **Chart:** Line chart with 90% reference line | **Cols:** `Week` | **Rows:** `Compliance %` | **Colour:** City | **Values:** W1 86.51%, W2 85.52%, W3 83.73%, W4 81.26%.
3. **Compliance by Day-Part**
   * **Question:** When do delays happen? | **Chart:** Vertical bar chart | **Cols:** `Day-Part` | **Rows:** `Compliance %` | **Colour:** Red (<90%) / Green (>=90%) | **Values:** Evening 70.26%, Morning 92.19%, Midday 92.62%, Afternoon 92.83%, Night 92.89%.
4. **Compliance by Cluster**
   * **Question:** Which clusters underperform? | **Chart:** Horizontal bar chart sorted by excess late orders | **Cols:** `Compliance %` | **Rows:** `Cluster` | **Colour:** Green (>=90%) / Red (<90%) | **Values:** Whitefield 74.46% up to HSR Layout 88.53%.
5. **Compliance by Category**
   * **Question:** Which categories lag? | **Chart:** Horizontal bar chart | **Cols:** `Compliance %` | **Rows:** `Category` | **Colour:** City | **Values:** Fruits & Veg 80.07% up to Snacks & Beverages 86.06%.

## C2. Interactivity
* **Global Filter:** `City` (All, Mumbai, Bengaluru) applied to all 5 worksheets.
* **Parameter:** `Top-N Clusters` (Integer, current value `5`, range `3` to `8`) filtering the Cluster worksheet by Top N `Excess Late Orders`.
* **Three Annotations:**
  1. *Mark (Day-Part chart):* "Evening (19-21): 70.26% compliance (+1,034 excess late orders)" on the Evening bar.
  2. *Point (Cluster chart):* "Whitefield: 74.46% — 14 pts below other Bengaluru clusters" on Whitefield.
  3. *Area (Weekly Trend):* "Steady 5.25-pt decline from W1 (86.51%) to W4 (81.26%)" spanning Weeks 1–4.

## C3. Layout & Refresh
* **1200 x 768 Canvas Order:** Top banner (Title + City Filter + Top-N Parameter) -> Top-left KPI Card + Top-right Weekly Trend -> Bottom row: Day-Part (left), Cluster (center), Category (right). Follows a top-down executive flow.
* **Refresh Frequency:** Daily (6:00 AM IST). Real-time streaming is unnecessary for strategic staffing/catchment decisions and incurs high compute costs.
````[cite: 3]
