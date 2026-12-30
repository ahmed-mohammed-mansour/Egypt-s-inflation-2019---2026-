<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=200&section=header&text=Egypt%20Inflation%20%26%20Purchasing%20Power&fontSize=40&fontColor=ffffff&desc=2019%20%E2%80%93%202026&descAlignY=72&descSize=20&animation=fadeIn" width="100%" alt="Egypt Inflation and Purchasing Power Analysis 2019-2026" />

</div>

# 📉 Egypt Inflation & Purchasing Power Analysis (2019–2026)

> **🏆 1st Place Winner — Graduation Project**
>
> **From 20,407 Rows of CPI Data to Actionable Financial Decisions**

![Excel](https://img.shields.io/badge/Excel-Data_Verification-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)
![Python](https://img.shields.io/badge/Python-Analytics_%26_AI-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-Executive_Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Web View](https://img.shields.io/badge/Web_View-Interactive_Dashboard-0F1830?style=for-the-badge&logo=html5&logoColor=white)
![First Place](https://img.shields.io/badge/1st_Place-Graduation_Project-C9A227?style=for-the-badge)

---
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=60&section=header&animation=twinkling" width="100%" alt="" />

</div>

## 📑 Contents

- [💡 The Core Question](#-the-core-question)
- [📊 Executive Power BI Dashboard](#-executive-power-bi-dashboard)
- [🔍 Key Analytical Findings](#-key-analytical-findings-jan-2019--nov-2026)
- [🏗️ End-to-End Pipeline Architecture](#️-end-to-end-pipeline-architecture)
- [📂 Repository Structure](#-repository-structure)
- [📈 The Findings in Detail](#-the-findings-in-detail)
- [⚖️ Methodology and the Caveat We Did Not Hide](#️-methodology-and-the-caveat-we-did-not-hide)
- [🎯 10 Actionable Recommendations](#-10-actionable-recommendations)
- [▶️ How to Run It](#️-how-to-run-it)
- [📦 Data and Source](#-data-and-source)
- [👥 Team](#-team)

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=60&section=header&animation=twinkling" width="100%" alt="" />

</div>

## 💡 The Core Question

> *"If you pull a 100 EGP bill out of your pocket today, is it the same 100 EGP from 2019?"*
> Same paper. Same color. Same design. **Completely different value.**

By November 2026, the real purchasing power of **100 EGP** dropped to **32.69 EGP** in January 2019 prices — meaning what cost **100 EGP** in January 2019 requires **306 EGP** today.

The headline number in the news every month answers none of the questions that matter at the kitchen table. This project answers five of them from the data itself:

1. ❓ **How fast are prices actually rising, and is that speed changing?** Ninety-five months of index levels, not one headline rate.
2. 🧩 **Which divisions are driving it, and is the driver still the same one?** Weights and contributions, division by division, in 2023 and again in 2026.
3. 💸 **What has it cost a family in real purchasing power?** The index restated as what 100 EGP actually buys.
4. 🏙️ **Does it look the same in rural and urban Egypt?** Three scopes kept separate and directly comparable.
5. 🛠️ **And what can a household actually do about it?** Ten steps built from the numbers, not from feeling.

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=60&section=header&animation=twinkling" width="100%" alt="" />

</div>

## 📊 Executive Power BI Dashboard

![Egypt Inflation Power BI Dashboard](dashboard.jpg)

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=60&section=header&animation=twinkling" width="100%" alt="" />

</div>

## 🔍 Key Analytical Findings (Jan 2019 – Nov 2026)

| Metric | Value | Context |
| :--- | :---: | :--- |
| **Dataset Scope** | **20,407 rows** | 95 months · 12 CPI divisions · 3 scopes (Total, Urban, Rural) |
| **Headline CPI Index (Nov 2026)** | **301.0** | Tripled since Jan 2019 (+206% cumulative increase) |
| **Annual Inflation (YoY)** | **14.1%** | Down from the **40.3%** peak in September 2023 |
| **Monthly Inflation (MoM)** | **1.66%** | Single-month change vs. October 2026 |
| **Real Value of 100 EGP** | **32.69 EGP** | In January 2019 prices (306 EGP needed to match the 2019 basket) |
| **Top Current Drivers (YoY)** | **Housing (22.2%) & Education (20.0%)** | Both now outpace Food & Beverages (12.8% YoY) |
| **Largest Historical Driver** | **Food & Beverages (42%)** | Lifted the CPI by 82.5 of 195.8 points since 2020 (64.09% of 2023 inflation) |
| **Urban vs. Rural Shift** | **Urban 14.3% vs. Rural 13.9%** | Rural led during the surge (45 of 87 months); Urban led every month since March 2024 |
| **Divisions Above Headline** | **6 of 12** | Food & Beverages is not one of them |

> [!IMPORTANT]
> Inflation has fallen 26 points from its peak. **Prices are not falling — they are rising more slowly.**

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=60&section=header&animation=twinkling" width="100%" alt="" />

</div>

## 🏗️ End-to-End Pipeline Architecture

1. **Excel (Single Source of Truth & Verification Layer):** Consolidated 95 months of CAPMAS monthly CPI data (2019–2026), linked the 2010 and 2018/19 series, recovered missing rural records, and documented every row's series origin.
2. **Python Script (Repeatable Analytics Engine):** Automated all five core analytical modules (General Index, Division Contributions, Food Sub-groups, Real Purchasing Power, and Urban vs. Rural comparisons) with zero manual copy-paste.
3. **Power BI (Interactive Executive Dashboard):** KPI cards, analytical visuals, and dynamic slicers for Region, Year, Month, and CPI Hierarchy Level (Headline → Division → Group → Sub-group).
4. **HTML (Interactive Web View):** A standalone, self-contained page that runs in any browser, with an Arabic interface alongside the English one.
5. **Report (Executive Narrative):** Data scope, pipeline, findings, the caveat, and the ten practical personal-finance recommendations.

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=60&section=header&animation=twinkling" width="100%" alt="" />

</div>

## 📂 Repository Structure

```text
Egypt-s-inflation-2019---2026-/
├── README.md                                 # This file
├── dashboard.jpg                             # The Power BI dashboard, as a preview
├── clean Egypt_CPI.xlsx                      # Master dataset + pivot-table analysis sheet
├── inflation_analysis.py                     # Repeatable analytics script
├── Inflation Dashboard.pbix                  # The Power BI report
├── inflation dashboard - secondery view.html # Standalone web view, Arabic + English
└── Report.pdf                                # The executive report
```

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=60&section=header&animation=twinkling" width="100%" alt="" />

</div>

## 📈 The Findings in Detail

### 📈 The index tripled in 95 months

From **98.4** in January 2019 to **301.0** in November 2026. Annual inflation peaked at **40.3%** in September 2023 and has since fallen to **14.1%** — still above the **12.2%** of January 2019. The country returned to a level above the one it started from.

### 🍞 Food built the surge, and it is still the largest contributor

Since January 2020 the index gained **195.8 points**. Food and beverages alone added **82.5** of them — **42% of the entire increase** — ahead of housing (24.4), health care (15.3), tobacco (13.2), transport (12.5) and restaurants (11.1).

> [!NOTE]
> In 2023, food drove **64.09%** of annual inflation. Within food, meat and poultry alone accounted for **37.59%**, and the five largest food groups together made up **83.88%**.

### 🔄 But the driver has changed

By November 2026 food is no longer the fastest-rising division.

| Division | Annual change |
| :--- | ---: |
| 🏠 Housing, electricity and gas | **22.2%** |
| 🎓 Education | **20.0%** |
| 🛋️ Furnishings and home equipment | **18.1%** |
| 🎭 Culture and recreation | **16.2%** |
| 🚌 Transport | **14.8%** |
| 🍽️ Restaurants and hotels | **14.3%** |
| 👕 Clothing and footwear | **14.1%** |
| 🥖 Food and beverages | **12.8%** |

> [!TIP]
> **Six of twelve divisions** are now rising faster than the headline — and food is not one of them.

### 🥬 Inside food, vegetables broke away

Vegetables rose **40.5%** in a year against **12.4%** for meat and poultry — a gap of **28 points inside the same division**.

### 🏙️ Rural led the surge; urban leads now

Across the 87 comparable months from September 2019, rural inflation was higher in **45 of them**. But urban inflation has been higher **every month since March 2024**. The gap is usually small, and it moves.

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=60&section=header&animation=twinkling" width="100%" alt="" />

</div>

## ⚖️ Methodology and the Caveat We Did Not Hide

> [!WARNING]
> Multiplying the fixed 2018/19 basket weights by November 2026 annual changes gives contributions that add to **14.5 points** against a **14.1%** headline — a gap of **0.4**.
>
> The reason is real: weights date from 2018/19, and prices have since moved at different speeds, so each division's effective share has drifted. Adjusting every weight for its own price change since the base year reconciles the total to **14.1** exactly — food becomes **5.1**, housing **3.0**.

Both numbers are shown in the report, with the gap explained. The ranking of the top two contributors is the same either way.

**Primary source:** Central Agency for Public Mobilization and Statistics (**CAPMAS**) Monthly Consumer Price Index, base 2018/2019 = 100.

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=60&section=header&animation=twinkling" width="100%" alt="" />

</div>

## 🎯 10 Actionable Recommendations

1. **Avoid Holding Cash** — Convert idle cash into value-preserving assets such as gold.
2. **Maintain a Disciplined Monthly Budget** — Track Food & Housing first, then essentials, extras and savings.
3. **Build an Emergency Fund** — Target 3–6 months of core living expenses.
4. **Buy for Need, Not for Discounts** — Avoid impulse spending disguised as sales.
5. **Avoid Consumer Debt** — High interest compounds purchasing-power erosion.
6. **Compare Prices Regularly** — Price dispersion widens sharply during inflation waves.
7. **Invest in High-Income Skills** — Grow earning power faster than annual inflation (14.1%).
8. **Diversify Assets** — Avoid concentration in a single asset class.
9. **Save First** — Pay yourself first before discretionary spending.
10. **Think Long-Term** — Base financial decisions on data, not short-term emotions.

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=60&section=header&animation=twinkling" width="100%" alt="" />

</div>

## ▶️ How to Run It

<details>
<summary><b>🐍 The Python analysis</b></summary>

<br/>

```bash
pip install openpyxl
python3 inflation_analysis.py --data "clean Egypt_CPI.xlsx"
```

It prints the headline index, annual and monthly change, cumulative change since January 2019, the real value of 100 EGP, division-level contributions, the divisions above the headline, the food sub-group ranking, and the urban/rural comparison.

</details>

<details>
<summary><b>📊 The dashboards</b></summary>

<br/>

Open `Inflation Dashboard.pbix` in Power BI Desktop.

Open `inflation dashboard - secondery view.html` in any modern browser. It loads Chart.js and the Cairo font from a CDN, so it needs a connection.

</details>

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=60&section=header&animation=twinkling" width="100%" alt="" />

</div>

## 📦 Data and Source

* **Primary Source:** Central Agency for Public Mobilization and Statistics (**CAPMAS**) Monthly Consumer Price Index (Base 2018/2019 = 100).
* **Coverage:** 20,407 rows · 95 months (January 2019 – November 2026) · 3 scopes (Total, Urban, Rural) · hierarchy from headline to division (12), group and sub-group.
* **Splicing:** January to August 2019 is back-spliced from the 2010 series to the 2018/19 base, with rural figures recovered through 2020 year-over-year rates.
* **Comparability:** Each row covers one scope only, so urban and rural are directly comparable.

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:C9A227,100:8A6D14&height=60&section=header&animation=twinkling" width="100%" alt="" />

</div>

## 👥 Team

<div align="center">

### 🥇 1st Place Winner — Graduation Project

Ahmed Mansour
<br/>
Abdallah Saad
<br/>
Mahmoud Abo Seeda
<br/>
Saad Ezzat

</div>

Built with pride by our 1st-place graduation project team. We built the whole pipeline together, from the Excel data layer and the Python analysis to the Power BI report, the HTML dashboard and the presentation. This repository is the shared work of the team.

---

<div align="center">

<sub>Data belongs to CAPMAS. The analysis, dashboards and report are shared for analytical and educational use.</sub>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=110&section=footer" width="100%" alt="" />

</div>
