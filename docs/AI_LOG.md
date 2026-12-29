## E4. AI-Use Log

AI (Gemini) was used as a coding, SQL-review, and formatting assistant across cleaning, diagnostics, visualization, and documentation. All numbers were independently executed and verified in Google Colab against `orders_raw.csv` and `dark_stores.csv`.

### AI-Use Table

| Tool | Task | Prompt Summary | What It Got Wrong | What You Changed |
| :--- | :--- | :--- | :--- | :--- |
| Gemini | A1 Cleaning (`clean.py`) | Write `clean.py` to deduplicate, drop `test_01`, merge `dark_stores.csv`, and print reconciliation. | No logic errors, though initial column ordering placed `cluster` at the end. | Reordered columns to keep `city` and `cluster` adjacent and verified all 6 checkpoints (`20,702 → 20,432`). |
| Gemini | B1–B5 Diagnostics (`analysis.py` & SQL) | Audit B5 95% CI formula (`_ci_row`) and verify SQL vs. pandas outputs. | Used 4 day-parts in an earlier dashboard draft instead of B1's required 5 day-parts (`07–10`, `11–14`, `15–18`, `19–21`, `22–23`). | Enforced the exact 5 day-part bins in `analysis.py` and `sql/b1_dayparts.sql` and confirmed SQL–pandas parity. |
| Gemini | C1–C3 Dashboard Spec & Charts | Draft `dashboard_spec.md` and generate Matplotlib / Colab HTML dashboards. | First Matplotlib render had clipped category labels and overlapping legends; NumPy generator rewrite shifted SLA% (`83.98%` vs. `84.26%`). | Kept original `orders_raw.csv`, adjusted `GridSpec` margins/legends, and verified every spec figure against SQL output. |
| Gemini | E3 (X3) Trend Script | Create a standalone script for weekly Evening share and compliance. | Generated a pandas-only script (`run_e3.py`) instead of running the existing `sql/e3_x3_trend.sql`. | Replaced with `e3_x3_trend.py` to execute `sql/e3_x3_trend.sql` directly in SQLite and cross-checked with pandas. |

### Validation Note

* **Sources:** `orders_raw.csv` (`20,702` rows), `dark_stores.csv` (`16` stores, `8` clusters), and `orders_clean.csv` (`20,432` clean / `19,772` delivered orders).
* **AI Usage:** Code scaffolding, SQL/statistical formula verification, Matplotlib/HTML layout, and Markdown formatting.
* **Manual Checks:** Ran `clean.py`, `analysis.py`, `pipeline.py`, and `e3_x3_trend.py` in Colab; verified SQL vs. pandas agreement (`84.26%` overall, `83.60%` Mumbai, `84.92%` Bengaluru), `173` orders at `10.0` min, and all five B5 95% CIs.
* **Changes Made:** Standardized to 5 day-parts, executed `sql/e3_x3_trend.sql` directly, fixed chart label overlaps, and retained original raw data for exact rubric checkpoints.
* **Analysis Limits:** Four weeks of synthetic November data without rider-count, traffic, or store-staffing logs; causal hypotheses (prep vs. distance) require operational telemetry to confirm.
