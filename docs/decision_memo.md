## E1. Decision Memo

**To:** Regional Operations Director  
**From:** Regional Operations Analytics  
**Subject:** Top 3 Delivery SLA Bottlenecks — Mumbai & Bengaluru (Nov 2026)

### Decision Required
Approve targeted operational interventions across three priority areas—Evening peak hours (19:00–21:59), the Whitefield cluster in Bengaluru, and Fruits & Vegetables in Mumbai—to restore 10-minute delivery SLA compliance from 84.26% back to the 90.0% target in both cities.

### What We Found
Across 19,772 delivered orders (2–29 November 2026), overall SLA compliance stands at 84.26% against the 90.0% target (Mumbai 83.60%, Bengaluru 84.92%) and slid 5.25 percentage points from Week 1 (86.51%) to Week 4 (81.26%). Misses are highly concentrated rather than city-wide. All non-evening day-parts exceed the 90.0% target (92.19%–92.89%), while Evening (19–21) drops to 70.26% and drives 70.6% of all late orders. In Bengaluru, Whitefield (74.46%) trails the other three clusters (88.31%–88.53%) by ~14 percentage points; in Mumbai, all four clusters perform identically (83.43%–83.72%). At the category level, Mumbai Fruits & Vegetables drops to 74.34% versus 85.99% in Bengaluru. Crucially, Ice Cream & Frozen (83.07%) is an apparent bottleneck that is not real: outside Evening it reaches 93.67%, and its delivery-time gap versus Grocery & Staples vanishes (-0.11 min, 95% CI [-0.25, 0.02]).

### Evidence

| Rank | Bottleneck Pattern | Delivered Orders | Compliance vs. 90% Target | Excess Late Orders | Mean Delay Gap vs. Benchmark (95% CI) |
| :-: | :--- | --: | --: | --: | :--- |
| 1 | Evening (19–21) | 7,387 | 70.26% (-19.74 pp) | +1,034.0 | +2.08 min vs. other day-parts `[2.00, 2.15]` |
| 2 | Whitefield (Bengaluru) | 2,478 | 74.46% (-15.54 pp) | +242.9 | +1.34 min vs. other clusters `[1.23, 1.45]` |
| 3 | Mumbai \| Fruits & Vegetables | 1,968 | 74.34% (-15.66 pp) | +195.1 | +1.33 min vs. other Mumbai categories `[1.20, 1.45]` |

### Recommendation
- **Audit** Evening (19–21) dark-store picking and dispatch queues in both cities to pinpoint peak-hour slowdowns — *Owner: City Operations Heads (Mumbai & Bengaluru); Due: 11 Dec 2026.*
- **Review** Whitefield catchment radius, store capacity, and delivery routing against Koramangala/Indiranagar benchmarks — *Owner: Bengaluru Operations Head; Due: 15 Dec 2026.*
- **Inspect** Mumbai Fruits & Vegetables weighing, quality-check, and packing workflows across all four Mumbai clusters — *Owner: Mumbai Operations Head; Due: 15 Dec 2026.*
- **Exclude** Ice Cream & Frozen from emergency corrective action and keep current cold-chain processes unchanged — *Owner: Regional Operations Director; Due: Immediate.*

### Next Steps
Deploy the daily 06:00 IST regional SLA dashboard (`dashboard_spec.md`), collect floor-level prep and rider-wait timestamps during the two-week audit, and reconvene on 18 December 2026 to approve staffing or catchment changes.

### Limitations
This synthetic dataset contains no rider count, dark-store staffing, order-prep split, weather, or traffic columns. All underlying operational root causes are therefore **cause unknown** and require on-ground verification before capital or headcount commitments.
