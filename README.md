# Egypt CPI & Inflation Analysis (2019–2026)

An end-to-end data analysis project tracking Egypt's Consumer Price Index (CPI) and inflation dynamics over **95 months (January 2019 – November 2026)**, built with **Excel**, **Python**, **Power BI**, and an interactive **bilingual HTML dashboard**.

> **Source Data:** Central Agency for Public Mobilization and Statistics (CAPMAS), rebased to `2018/19 = 100`. January–August 2019 observations are back-spliced from the 2010 series to the 2018/19 base, with rural figures recovered via 2020 year-over-year rates.

---

## Project Overview & Pipeline

The project follows a single-source-of-truth workflow where no numbers are copied manually between steps:

```text
Excel (Verification & Data Layer)
   └── Python (Reproducible Computation)
          └── Power BI & HTML Dashboard (Interactive Views)
                 └── PDF Presentation (Executive Report)
```

| File | Role | Description |
| :--- | :--- | :--- |
| `clean Egypt_CPI.xlsx` | Data & Verification Layer | Cleaned master dataset (`Egypt_CPI_Data`, 20,407 rows × 22 columns) plus a `pivot table analysis` sheet. |
| `inflation_analysis.py` | Reproducible Analytics | Standalone Python script (`openpyxl`) that recomputes all headline, division, food, and urban/rural metrics strictly from raw `CPI_Index` and `Weight_Pct` columns. |
| `Inflation Dashboard.pbix` | Primary Dashboard | Interactive Power BI dashboard featuring Region, Year, Month, and Level filters, KPI cards, and drill-downs from headline to sub-group. |
| `inflation dashboard - secondery view.html` | Secondary Web View | Self-contained bilingual (**English / العربية** with RTL layout) interactive dashboard built with Chart.js 4.4.1, including a purchasing power calculator, heatmaps, seasonality charts, and an item explorer. |
| `Report.pdf` | Executive Presentation | 29-slide report covering data scope, pipeline methodology, key findings, the fixed-weight caveat, and 10 practical personal-finance recommendations. |

---

## Dataset Summary

- **Sheet `Egypt_CPI_Data`:** 20,407 data rows spanning **95 months** (January 2019 – November 2026).
- **Geographic Scopes (3):** `Total`, `Urban`, and `Rural` — each row covers one scope only for direct comparability.
- **Hierarchy:** `Headline` → `Division` (12 main divisions) → `Group` → `Sub-group`.
- **Key Columns:**
  - **Time:** `Date`, `Year_Month`, `Year`, `Quarter`, `Month_Num`, `Month_Name`
  - **Taxonomy (Bilingual):** `Region_EN` / `Region_AR`, `Level`, `Is_Headline`, `Division_EN` / `Division_AR`, `Item_EN` / `Item_AR`
  - **Metrics & Provenance:** `Weight_Pct`, `CPI_Index`, `MoM_Inflation`, `YoY_Inflation`, `Cumul_Inflation_vs_Jan2019`, `Real_Value_100_EGP`, `Series_Source`, `contribution to inflation`
- **Sheet `pivot table analysis`:** Four quick pivot summaries covering average annual purchasing power, urban/rural inflation history, cumulative inflation vs. January 2019, and 2023 food inflation contributions.

---

## Key Findings (as of November 2026)

### Headline Snapshot

| Metric | Value | Notes |
| :--- | :---: | :--- |
| **Headline CPI Index** | **301.0** | Up from **98.4** in January 2019 (**+206%** cumulative) |
| **Annual Inflation (YoY)** | **14.1%** | Urban: **14.3%** · Rural: **13.9%** |
| **Monthly Inflation (MoM)** | **1.66%** | Change vs. October 2026 |
| **Peak Annual Inflation** | **40.3%** | Reached in September 2023 (Rural: **42.6%**, Urban: **38.0%**) |
| **Real Value of 100 EGP** | **32.69 EGP** | At January 2019 prices (a 100 EGP basket from 2019 costs **306 EGP** today) |
| **Divisions Above Headline** | **6 of 12** | Rising faster than the 14.1% headline rate |

### Sector & Regional Insights

- **Inflation Drivers Shift (2023 vs. 2026):** Food & beverages drove **64.09%** of 2023 inflation (with Meat & poultry alone accounting for **37.59%** of food inflation, and the top 5 food groups totaling **83.88%**). By November 2026, **6 of 12** divisions are rising faster than the 14.1% headline — led by **Housing, electricity & gas (22.2%)**, **Education (20.0%)**, **Furnishings & home equipment (18.1%)**, **Culture & recreation (16.2%)**, **Transport (14.8%)**, and **Restaurants & hotels (14.3%)**, while Food & beverages sits at **12.8%**.
- **Long-Term Index Impact:** Since January 2020, the headline index gained **195.8 points**; Food & beverages alone added **82.5 points (42%)**.
- **Inside Food (November 2026 YoY):** **Vegetables (40.5%)** surged far ahead of Meat & poultry (**12.4%**), Coffee, tea & cocoa (**11.5%**), Oils & fats (**9.6%**), Fish & seafood (**9.2%**), Beverages (**8.8%**), Bread & cereals (**8.1%**), Fruit (**7.7%**), Other food (**7.7%**), Milk, cheese & eggs (**4.1%**), and Sugar & confectionery (**3.1%**).
- **Urban vs. Rural Dynamics:** Across the 87 comparable months (from September 2019), rural inflation was higher in **45 months**. However, urban inflation has exceeded rural inflation **every month since March 2024**.
- **Methodological Caveat (Contribution Gap):** Multiplying static `2018/19` basket weights by November 2026 YoY rates sums to **14.5 percentage points** vs. the **14.1%** headline (**0.4 pp** gap). Because prices grew at different speeds since 2018/19, effective weights have drifted; adjusting each weight for cumulative price changes reconciles the sum exactly to **14.1 pp** (Food: **5.1 pp**, Housing: **3.0 pp**), leaving the top two contributors unchanged.

---

## How to Run

### 1. Run the Python Analysis Script

Requires **Python 3** and `openpyxl`:

```bash
pip install openpyxl
```

Because the script defaults to `data/cpi_egypt_2019_2026.xlsx`, pass the uploaded workbook path explicitly with `--data` (or rename/move the Excel file to match the default path):

```bash
python3 inflation_analysis.py --data "clean Egypt_CPI.xlsx"
```

The script outputs:
1. Headline index, YoY, MoM, cumulative change since Jan 2019, and real value of 100 EGP.
2. Division-level index points added since January 2020 and current YoY contributions.
3. Divisions rising above the headline rate (ranked).
4. Food & non-alcoholic beverages sub-group YoY inflation (ranked).
5. Urban vs. Rural comparison and count of months where rural exceeded urban inflation.

### 2. Open the Interactive Dashboards

- **Power BI:** Open `Inflation Dashboard.pbix` in **Power BI Desktop**. Use the left slicers (`Region`, `Year`, `Month`, `Level`) to filter and drill down from headline figures to individual sub-groups.
- **Web Dashboard:** Open `inflation dashboard - secondery view.html` in any modern browser. Toggle between **English** and **العربية** in the header. *(Note: Chart.js 4.4.1 and the Cairo font load from CDN, so an active internet connection is recommended.)*

---
## Team and contribution

This was a team graduation project. We built the whole pipeline together, from the Excel data layer and the Python analysis to the Power BI report, the HTML dashboard and the presentation. This repository is the shared work of the team.

## License & Attribution

Data sourced from the **Central Agency for Public Mobilization and Statistics (CAPMAS)**, Egypt. Project code, dashboards, and report are provided for analytical and educational use.
