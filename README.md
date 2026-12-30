<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=190&section=header&text=Egypt%20Inflation%20Dashboard&fontSize=44&fontColor=ffffff&desc=From%2020%2C000%20rows%20to%20a%20decision&descAlignY=70&descSize=18&animation=fadeIn" width="100%" alt="Egypt Inflation Dashboard" />

<img src="https://readme-typing-svg.demolab.com?font=Cairo&size=20&duration=3200&pause=900&color=14505C&center=true&vCenter=true&width=780&lines=95+months+of+CPI+data+%C2%B7+Jan+2019+%E2%80%93+Nov+2026;14.1%25+annual+inflation+%C2%B7+301.0+index+%C2%B7+6+of+12+divisions+above;From+20%2C000+rows+to+a+decision" alt="" />

![Excel](https://img.shields.io/badge/Excel-217346?logo=microsoftexcel&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?logo=powerbi&logoColor=black)
![First Place](https://img.shields.io/badge/First%20Place-Graduation%20Project-C9A227?style=flat-square)

</div>

![Egypt Inflation Dashboard](dashboard.jpg)

---

## 📑 Contents

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Cairo&size=18&duration=3000&pause=800&color=14505C&center=true&vCenter=true&width=760&lines=Jump+to+any+section;9+sections+%C2%B7+under+a+minute+to+read" alt="" />

</div>

- [🎯 The question](#-the-question)
- [📊 At a glance](#-at-a-glance)
- [🗂️ The repository](#️-the-repository)
- [🔍 Key findings](#-key-findings)
- [⚖️ The caveat we did not hide](#️-the-caveat-we-did-not-hide)
- [💡 Ten steps for a household](#-ten-steps-for-a-household)
- [▶️ How to run](#️-how-to-run)
- [📦 Data](#-data)
- [👥 Team](#-team)

---

## 🎯 The question

Egypt's inflation has dominated every household budget since 2019. The headline number appears in the news every month, but it answers none of the questions that matter at the kitchen table:

**❓ How fast are prices actually rising, and is that speed changing?**
Ninety-five months of index levels answer it. One headline rate does not.

**🧩 Which divisions are driving it, and is the driver still the same one?**
Weights and contributions, division by division, in 2023 and again in 2026.

**💸 What has it cost a family in real purchasing power?**
The index restated as what 100 EGP actually buys.

**🏙️ Does it look the same in rural and urban Egypt?**
Three scopes kept separate and directly comparable.

**🛠️ And what can a household actually do about it?**
Ten steps built from the numbers, not from feeling.

---

## 📊 At a glance

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Cairo&size=18&duration=3000&pause=800&color=14505C&center=true&vCenter=true&width=760&lines=November+2026+%C2%B7+301.0+index+%C2%B7+14.1%25+annual" alt="" />

</div>

*As of November 2026.*

| | |
| :--- | :--- |
| 📈 **Headline CPI index** | **301.0** &nbsp;·&nbsp; 2018/19 = 100 |
| 📅 **Annual inflation (YoY)** | **14.1%** &nbsp;·&nbsp; urban 14.3% &nbsp;·&nbsp; rural 13.9% |
| 🗓️ **Monthly inflation (MoM)** | **1.66%** over October 2026 |
| 🔺 **Peak annual inflation** | **40.3%** &nbsp;·&nbsp; September 2023 |
| 🚀 **Cumulative rise since Jan 2019** | **206%** — from 98.4 to 301.0 |
| 💰 **Real value of 100 EGP** | **32.69 EGP** at January 2019 prices |
| ⚖️ **Divisions above headline** | **6 of 12** |

> [!IMPORTANT]
> Inflation has fallen 26 points from its peak. **Prices are not falling — they are rising more slowly.**

---

## 🗂️ The repository

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Cairo&size=18&duration=3000&pause=800&color=14505C&center=true&vCenter=true&width=760&lines=5+files+%C2%B7+Excel%2C+Python%2C+Power+BI%2C+HTML%2C+PDF" alt="" />

</div>

📊 **`clean Egypt_CPI.xlsx`** — the data and verification layer. The cleaned master dataset, plus a pivot-table analysis sheet.

🐍 **`inflation_analysis.py`** — the reproducible analysis. Recomputes every headline, division, food and urban/rural metric from the raw index and weights.

📈 **`Inflation Dashboard.pbix`** — the primary dashboard. KPI cards, drill-down from headline to sub-group, four filters.

🌐 **`inflation dashboard - secondery view.html`** — the secondary web view. A self-contained page that runs in any browser, with an Arabic interface alongside the English one.

📄 **`Report.pdf`** — the executive report. Data scope, pipeline, findings, the caveat, and the ten recommendations.

---

## 🔍 Key findings

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Cairo&size=18&duration=3000&pause=800&color=14505C&center=true&vCenter=true&width=760&lines=4+findings+%C2%B7+the+driver+changed+in+2026" alt="" />

</div>

### 📈 The index tripled in 95 months

From **98.4** in January 2019 to **301.0** in November 2026. Annual inflation peaked at **40.3%** in September 2023 and has since fallen to 14.1% — still above the 12.2% of January 2019.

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

---

## ⚖️ The caveat we did not hide

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Cairo&size=18&duration=3000&pause=800&color=14505C&center=true&vCenter=true&width=760&lines=A+0.4+point+gap%2C+explained+not+hidden" alt="" />

</div>

> [!WARNING]
> Multiplying the fixed 2018/19 basket weights by November 2026 annual changes gives contributions that add to **14.5 points** against a **14.1%** headline — a gap of **0.4**.
>
> The reason is real: weights date from 2018/19, and prices have since moved at different speeds, so each division's effective share has drifted. Adjusting every weight for its own price change since the base year reconciles the total to **14.1** exactly — food becomes **5.1**, housing **3.0**.

Both numbers are shown in the report, with the gap explained. The ranking of the top two contributors is the same either way.

---

## 💡 Ten steps for a household

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Cairo&size=18&duration=3000&pause=800&color=14505C&center=true&vCenter=true&width=760&lines=10+steps+a+family+can+actually+use" alt="" />

</div>

The analysis ends where it should: with what a family can do.

### 🛡️ Protect what you have

1. 💵 **Do not hold your savings in cash.** Inflation erodes it — move it into assets that hold value.
2. 📋 **Set a monthly budget and keep to it.** Essentials, extras and savings, so you know where it goes.
3. 🏦 **Build an emergency fund** covering three to six months of expenses.
4. 🏷️ **Do not buy just because it is discounted.** Ask whether you need it now.
5. 🚫 **Avoid consumer debt.** No instalments on things that earn you nothing.

### 💰 Make your money go further

6. 🛒 **Track and compare prices.** They differ from place to place, and the difference adds up.
7. 📚 **Invest in your skills.** Anything that raises your income beats any return you will find.
8. 🧺 **Do not put everything in one place.** Spread savings across assets.
9. 🪙 **Save first, then spend.** Move savings aside the day you are paid.
10. 🎯 **Think long term.** Rushed decisions lose money; planning builds it.

---

## ▶️ How to run

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Cairo&size=18&duration=3000&pause=800&color=14505C&center=true&vCenter=true&width=760&lines=Two+commands+and+it+reproduces+every+number" alt="" />

</div>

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

Open the HTML dashboard in any modern browser. It loads Chart.js and the Cairo font from a CDN, so it needs a connection.

</details>

---

## 📦 Data

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Cairo&size=18&duration=3000&pause=800&color=14505C&center=true&vCenter=true&width=760&lines=20%2C407+rows+%C2%B7+95+months+%C2%B7+3+scopes" alt="" />

</div>

> **Source:** Central Agency for Public Mobilization and Statistics (CAPMAS), rebased to 2018/19 = 100.

January to August 2019 is back-spliced from the 2010 series to the 2018/19 base, with rural figures recovered through 2020 year-over-year rates.

| | |
| :--- | :--- |
| 🔢 **Rows** | 20,407 |
| 🗓️ **Months** | 95 — January 2019 to November 2026 |
| 🗺️ **Scopes** | Total, urban, rural |
| 🧱 **Hierarchy** | Headline → division (12) → group → sub-group |

Each row covers one scope only, so urban and rural are directly comparable.

---

## 👥 Team

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Cairo&size=18&duration=3000&pause=800&color=C9A227&center=true&vCenter=true&width=760&lines=Four+people%2C+one+pipeline%2C+first+place" alt="" />

### 🥇 First place — Graduation Project

Ahmed Mansour
<br/>
Abdallah Saad
<br/>
Mahmoud Abo Seeda
<br/>
Saad Ezzat

</div>

This was a team graduation project, and it took first place. We built the whole pipeline together, from the Excel data layer and the Python analysis to the Power BI report, the HTML dashboard and the presentation. This repository is the shared work of the team.

---

<div align="center">

<sub>Data belongs to CAPMAS. The analysis, dashboards and report are shared for analytical and educational use.</sub>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1B2B,100:14505C&height=110&section=footer" width="100%" alt="" />

</div>
