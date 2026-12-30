# Egypt Inflation Dashboard

> **Ninety-five months of Egyptian prices, from 20,000 rows to a decision.**

An end-to-end analysis of Egypt's Consumer Price Index from January 2019 to November 2026: how fast prices moved, where the pressure came from, what it did to the purchasing power of 100 EGP, and what a household can actually do about it.

Built with **Excel**, **Python** and **Power BI**, with a bilingual (English / العربية) web dashboard.

---

## The question

Egypt's inflation has dominated every household budget since 2019. The headline number appears in the news every month, but it answers none of the questions that matter at the kitchen table:

- How fast are prices actually rising, and is that speed changing?
- Which divisions are driving it, and is the driver still the same one?
- What has it cost an ordinary family in real purchasing power?
- Does it look the same in rural and urban Egypt?
- And what can a household do about it?

This project answers those five questions from the primary data, in one reproducible pipeline.

---

## Headline numbers

*As of November 2026.*

| | |
|---|---|
| **Headline CPI index** | **301.0** (2018/19 = 100), up from 98.4 in January 2019, a **206%** rise |
| **Annual inflation (YoY)** | **14.1%** — urban 14.3%, rural 13.9% |
| **Monthly inflation (MoM)** | **1.66%** over October 2026 |
| **Peak annual inflation** | **40.3%** in September 2023 (rural 42.6%, urban 38.0%) |
| **What 100 EGP buys today** | What **32.69 EGP** bought in January 2019 |
| **Divisions above the headline** | **6 of 12** |

> Inflation has fallen 26 points from its peak. Prices are not falling. They are rising more slowly.

---

## The dashboard

![Inflation dashboard](screenshots/dashboard.png)

One page you can read in a minute: five KPI cards across the top, then the index over time, purchasing power, contributions by division, and inflation by division against the headline. Slicers for region, year, month and level take you from the headline down to a single sub-group.

A second view is a self-contained bilingual HTML dashboard with a purchasing power calculator, heatmaps, seasonality charts and an item explorer.

---

## What is in this repository

| File | Role |
| :--- | :--- |
| `clean Egypt_CPI.xlsx` | Data and verification layer: the cleaned master dataset, plus a pivot-table analysis sheet |
| `inflation_analysis.py` | Reproducible analysis: recomputes every headline, division, food and urban/rural metric from the raw index and weights |
| `Inflation Dashboard.pbix` | Primary dashboard in Power BI: KPI cards, drill-down from headline to sub-group, four slicers |
| `inflation dashboard - secondery view.html` | Secondary web view: bilingual English / العربية with RTL layout |
| `Report.pdf` | Executive report: data scope, pipeline, findings, the caveat, and ten recommendations |

---

## Key findings

### The index tripled in 95 months

From **98.4** in January 2019 to **301.0** in November 2026. Annual inflation peaked at **40.3%** in September 2023 and has since fallen to 14.1%, but that is still above the 12.2% of January 2019.

### Food built the surge, and it is still the largest single contributor

Since January 2020, the index gained **195.8 points**. Food and beverages alone added **82.5** of them — **42% of the entire increase** — ahead of housing (24.4), health care (15.3), tobacco (13.2), transport (12.5) and restaurants (11.1).

In 2023, food drove **64.09%** of annual inflation. Within food, **meat and poultry alone accounted for 37.59%**, and the five largest food groups together made up **83.88%**.

### But the driver has changed

By November 2026, food is no longer the fastest-rising division. **Housing, electricity and gas (22.2%)** and **education (20.0%)** now lead, followed by furnishings (18.1%), culture and recreation (16.2%) and transport (14.8%). Food sits at **12.8%**, below the 14.1% headline. **Six of twelve divisions** are rising faster than the headline, and food is not one of them.

### Inside food, vegetables broke away

Vegetables rose **40.5%** in a year, against **12.4%** for meat and poultry — a gap of 28 points inside the same division.

### Rural led the surge; urban leads now

Across the 87 comparable months from September 2019, rural inflation was higher in **45 of them**. But urban inflation has been higher **every month since March 2024**. The gap is usually small, and it moves.

---

## The caveat we did not hide

Multiplying the fixed 2018/19 basket weights by November 2026 annual changes gives contributions that add to **14.5 points** against a **14.1%** headline — a gap of 0.4.

The reason is real: weights date from 2018/19, and prices have since moved at different speeds, so each division's effective share has drifted. Adjusting every weight for its own price change since the base year reconciles the total to **14.1** exactly (food becomes 5.1, housing 3.0).

Both numbers are shown in the report, with the gap explained. The ranking of the top two contributors is the same either way.

---

## Ten steps for a household

The analysis ends where it should: with what a family can do.

**Protect what you have**

1. **Do not hold your savings in cash.** Inflation erodes it. Move it into assets that hold value.
2. **Set a monthly budget and keep to it.** Split income into essentials, extras and savings.
3. **Build an emergency fund** covering three to six months of expenses.
4. **Do not buy just because it is discounted.** Ask whether you need it now.
5. **Avoid consumer debt.** No instalments on things that earn you nothing.

**Make your money go further**

6. **Track and compare prices.** They differ from place to place, and the difference adds up.
7. **Invest in your skills.** Anything that raises your income beats any return you will find.
8. **Do not put everything in one place.** Spread savings across assets.
9. **Save first, then spend.** Move savings aside the day you are paid.
10. **Think long term.** Rushed decisions lose money; planning builds it.

---

## How to run

**The analysis**

```bash
pip install openpyxl
python3 inflation_analysis.py --data "clean Egypt_CPI.xlsx"
```

It prints the headline index, annual and monthly change, cumulative change since January 2019, the real value of 100 EGP, division-level contributions, the divisions above the headline, the food sub-group ranking, and the urban/rural comparison.

**The dashboards**

- Open `Inflation Dashboard.pbix` in Power BI Desktop.
- Open the HTML dashboard in any modern browser. It loads Chart.js and the Cairo font from a CDN, so it needs a connection.

---

## Data

Source: **Central Agency for Public Mobilization and Statistics (CAPMAS)**, rebased to 2018/19 = 100. January to August 2019 is back-spliced from the 2010 series to the 2018/19 base, with rural figures recovered through 2020 year-over-year rates. Each row covers one scope only, so urban and rural are directly comparable.

Structure: 20,407 rows across 95 months, three geographic scopes (total, urban, rural), and a hierarchy of headline, division (12), group and sub-group.

---

## Team and contribution

This was a team graduation project. We built the whole pipeline together, from the Excel data layer and the Python analysis to the Power BI report, the HTML dashboard and the presentation. This repository is the shared work of the team.

Data belongs to CAPMAS. The analysis, dashboards and report are shared for analytical and educational use.
