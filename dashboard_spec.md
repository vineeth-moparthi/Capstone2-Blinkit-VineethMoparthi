# Regional Delivery SLA Diagnostic — Tableau Dashboard Specification

**Data Source:** `orders_clean.csv` (19,772 delivered orders, 2–29 November 2026, Mumbai & Bengaluru)  
**Target Benchmark:** 90.0% 10-minute SLA compliance (`delivery_minutes <= 10.0`)

---

## C1. Five Worksheets

| Worksheet | Question Answered | Chart Type | Columns Shelf | Rows Shelf | Marks (Colour) | Filters | Values Shown |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Overall SLA Compliance (KPI Card)** | Are we meeting the 90.0% 10-minute delivery promise overall? | Big Number (BAN) with variance subtitle | *(none)* | *(none)* | Text: `SLA Compliance %` and `Gap vs. 90% Target`; Colour: Red (`< 90.0%`) / Green (`>= 90.0%`) | `status = 'delivered'`, `City` (global) | **84.26%** overall (`16,659 / 19,772` delivered); **-5.74 pp** vs. 90.0% target (Mumbai: `83.60%`, Bengaluru: `84.92%`). |
| **2. Compliance by Week** | Is SLA compliance improving or deteriorating across the four weeks? | Line chart with 90.0% constant reference line | `Week No` (discrete: Week 1 to Week 4) | `SLA Compliance %` (continuous) | Line: Dark blue; Labels: compliance % on each point; Reference line: dashed grey at `90.0%` | `status = 'delivered'`, `City` (global) | **Week 1:** `86.51%`, **Week 2:** `85.52%`, **Week 3:** `83.73%`, **Week 4:** `81.26%` (a **-5.25 pp** decline). |
| **3. Compliance by Day-Part** | Which time of day drives the majority of SLA misses? | Horizontal bar chart with 90.0% reference line | `SLA Compliance %` | `Day-Part` (sorted ascending by compliance) | Bar colour: Red if `< 90.0%`, Grey/Blue if `>= 90.0%`; Label: compliance % and late order count | `status = 'delivered'`, `City` (global) | **Evening (19–21):** `70.26%` (`2,197` late); **Morning (07–10):** `92.19%` (`274` late); **Midday (11–14):** `92.62%` (`240` late); **Afternoon (15–18):** `92.83%` (`268` late); **Night (22–23):** `92.89%` (`134` late). |
| **4. Compliance by Cluster** | Which dark-store clusters fall below target and generate the most excess late orders? | Horizontal bar chart with 90.0% reference line | `SLA Compliance %` | `Cluster` (sorted descending by `Excess Late Orders`) | Colour calculated field: `IF [SLA Compliance %] >= 0.90 THEN 'Green' ELSE 'Red' END` (all 8 clusters currently render **Red**); Tooltip/Label: `Excess Late Orders` | `status = 'delivered'`, `City` (global), `Top N Clusters` (by Excess Late Orders) | **Whitefield:** `74.46%` (`+242.9` excess late); **Lower Parel:** `83.43%` (`+21.0`); **Andheri West:** `83.62%` (`+15.7`); **Powai:** `83.66%` (`+14.7`); **Bandra:** `83.72%` (`+13.4`); **Koramangala:** `88.31%` (`-100.4`); **HSR Layout:** `88.50%` (`-101.7`); **Indiranagar:** `88.53%` (`-105.7`). |
| **5. Compliance by Category** | Which product categories underperform the SLA target? | Horizontal bar chart with 90.0% reference line | `SLA Compliance %` | `Category` (sorted ascending by compliance) | Bar colour: Amber for `< 84.0%`, Grey for `>= 84.0%`; Tooltip: city split and Evening vs. non-Evening split | `status = 'delivered'`, `City` (global) | **Fruits & Vegetables:** `80.07%` (Mumbai `74.34%`, Bengaluru `85.99%`); **Ice Cream & Frozen:** `83.07%` (Evening confound); **Personal Care & Household:** `84.82%`; **Grocery & Staples:** `85.56%`; **Dairy & Bakery:** `85.95%`; **Snacks & Beverages:** `86.06%`. |

---

## C2. Interactivity

### 1. Global City Filter
* **Field:** `city` (`All`, `Mumbai`, `Bengaluru`).
* **Control Type:** Single-value dropdown (default: `All`).
* **Scope:** Applied to **all five worksheets** ("Apply to Worksheets → All Using This Data Source") so regional heads can toggle from the combined 2-city view (`84.26%`) to Mumbai (`83.60%`) or Bengaluru (`84.92%`) simultaneously.

### 2. Top-N Cluster Parameter
* **Parameter Name:** `Top N Clusters`
* **Data Type:** Integer
* **Current Value:** `5`
* **Allowable Values:** Range — Minimum `3`, Maximum `8`, Step size `1`.
* **Implementation:** Applied as a Top-N filter on `Cluster` in **Worksheet 4 (Compliance by Cluster)** using `Top [Top N Clusters] by SUM([Excess Late Orders])`. At the default value of `5`, the view surfaces the five clusters with positive excess late orders: Whitefield (`+242.9`), Lower Parel (`+21.0`), Andheri West (`+15.7`), Powai (`+14.7`), and Bandra (`+13.4`).

### 3. Three Annotations
1. **Mark Annotation (on Worksheet 3 — Day-Part, attached to the `Evening (19–21)` bar):**
   * **Exact Text:** *"Primary bottleneck: Evening (19–21) drops to 70.26% compliance (+1,034.0 excess late orders), generating 70.6% of all SLA misses."*
   * **Values Referenced:** Evening compliance `70.26%`, excess late orders `+1,034.0`, late share `2,197 / 3,113` (`70.6%`).
2. **Point Annotation (on Worksheet 2 — Compliance by Week, attached to the Week 4 data point):**
   * **Exact Text:** *"Week 4 hits a 4-week low of 81.26%—down 5.25 pp from Week 1 (86.51%) and 8.74 pp below the 90.0% target."*
   * **Values Referenced:** Week 4 compliance `81.26%`, Week 1 compliance `86.51%`, 4-week drop `-5.25 pp`, gap to target `-8.74 pp`.
3. **Area Annotation (on Worksheet 4 — Compliance by Cluster, placed in the whitespace beside the `Whitefield` bar and `90%` reference line):**
   * **Exact Text:** *"Whitefield (74.46%, +242.9 excess late) is the lone cluster outlier; all 4 Mumbai clusters cluster tightly at 83.43%–83.72%."*
   * **Values Referenced:** Whitefield compliance `74.46%` and `+242.9` excess late orders; Mumbai cluster range `83.43%` (Lower Parel) to `83.72%` (Bandra).

---

## C3. Layout and Refresh

### Canvas Placement Order (`1200 × 768` Fixed Desktop Canvas)
1. **Top Header Banner (`1200 × 80`, y: 0–80):** Dashboard title ("Blinkit Regional Delivery SLA Diagnostic — Nov 2026") on the left; **Global `City` Filter** and **`Top N Clusters` Parameter** controls on the right.
2. **Top-Left KPI Card (`360 × 220`, y: 80–300):** **Worksheet 1 (Overall SLA Compliance Big Number)** showing `84.26%` vs. `90.0%` target.
3. **Top-Right Trend Chart (`840 × 220`, y: 80–300):** **Worksheet 2 (Compliance by Week)** showing the Week 1 to Week 4 downward trajectory.
4. **Bottom-Left Chart (`400 × 468`, y: 300–768):** **Worksheet 3 (Compliance by Day-Part)** highlighting the Evening (19–21) collapse.
5. **Bottom-Middle Chart (`400 × 468`, y: 300–768):** **Worksheet 4 (Compliance by Cluster)** highlighting Whitefield and Top-N excess late clusters.
6. **Bottom-Right Chart (`400 × 468`, y: 300–768):** **Worksheet 5 (Compliance by Category)** highlighting Mumbai Fruits & Vegetables (and noting the Ice Cream & Frozen confound in tooltip).

**Reason for Placement Order:** This follows a top-to-bottom, left-to-right executive reading flow—establishing the headline SLA gap (`84.26%`) and worsening weekly trend first, then immediately breaking down the root-cause segments (when, where, and what) below so regional heads can diagnose all three bottlenecks in one screen without scrolling.

### Refresh Frequency & Cost Justification
* **Recommended Refresh Frequency:** **Daily at 06:00 IST** (prior to the 07:00 store opening and morning regional ops stand-up), using an automated scheduled extract refresh.
* **Why Not Real-Time:** This dashboard is built for tactical and weekly regional diagnostics (staffing shifts, cluster catchment reviews, and category prep workflows), not live rider dispatch; streaming real-time queries against production order tables would incur significantly higher database compute costs, warehouse I/O contention during peak evening traffic, and engineering maintenance overhead with no operational benefit for daily/weekly planning decisions.
