"""
Egypt CPI & Inflation Analysis (2019-2026)
==========================================
Reproduces all core figures behind the Egypt CPI 2019-2026 presentation and
Power BI dashboard directly from two raw columns in `data/cpi_egypt_2019_2026.xlsx`:
`CPI_Index` and `Weight_Pct` (no pre-computed inflation columns are used).

Usage:
    python3 python/inflation_analysis.py
    python3 python/inflation_analysis.py --data path/to/another_workbook.xlsx
"""

import argparse
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

import openpyxl

DEFAULT_DATA = Path(__file__).resolve().parent.parent / "data" / "cpi_egypt_2019_2026.xlsx"
HEADLINE = ("Headline", "All Items", "All Items")


def format_month(value) -> str:
    """Convert an Excel Date cell or string into 'YYYY-MM'."""
    if isinstance(value, (datetime, date)):
        return f"{value.year:04d}-{value.month:02d}"
    return str(value).strip()[:7]


def load(data_path: Path = DEFAULT_DATA):
    """Load CPI series by header name -> {(region, level, division, item): [(month, weight, index), ...]}."""
    if not data_path.exists():
        raise FileNotFoundError(f"Dataset not found: {data_path}")

    wb = openpyxl.load_workbook(data_path, read_only=True, data_only=True)
    try:
        sheet = wb["Egypt_CPI_Data"]
        rows = sheet.iter_rows(values_only=True)
        headers = [str(h).strip() if h is not None else "" for h in next(rows)]
        col = {name: i for i, name in enumerate(headers)}

        date_i = col["Date"]
        region_i = col["Region_EN"]
        level_i = col["Level"]
        div_i = col["Division_EN"]
        item_i = col["Item_EN"]
        weight_i = col.get("Weight_Pct", col.get("weight_Pct"))
        index_i = col["CPI_Index"]

        series = defaultdict(list)
        for row in rows:
            raw_date, raw_index = row[date_i], row[index_i]
            if raw_date is None or raw_index is None:
                continue
            month = format_month(raw_date)
            raw_weight = row[weight_i]
            weight = float(raw_weight) if raw_weight is not None else 0.0
            # Handle weights stored either as decimals (0-1) or percentages (0-100)
            if weight > 1.0:
                weight /= 100.0
            key = (row[region_i], row[level_i], row[div_i], row[item_i])
            series[key].append((month, weight, float(raw_index)))
    finally:
        wb.close()

    for points in series.values():
        points.sort()
    return series


def by_month(points):
    return {month: (weight, index) for month, weight, index in points}


def year_before(month: str) -> str:
    """'2026-11' -> '2025-11'."""
    return f"{int(month[:4]) - 1}{month[4:]}"


def annual_change(data, month: str) -> float:
    return data[month][1] / data[year_before(month)][1] - 1


def pct(value: float) -> str:
    return f"{value * 100:.2f}%"


def main(data_path: Path = DEFAULT_DATA):
    series = load(data_path)
    total = by_month(series[("Total",) + HEADLINE])
    months = sorted(total)
    now, start = months[-1], months[0]

    index_now, index_start = total[now][1], total[start][1]

    print(f"EGYPT CPI - {now}")
    print(f"Headline index            {index_now:,.3f}")
    print(f"Annual change (YoY)       {pct(annual_change(total, now))}")
    print(f"Monthly change (MoM)      {pct(index_now / total[months[-2]][1] - 1)}")
    print(f"Cumulative since Jan 2019 {pct(index_now / index_start - 1)}")
    print(f"Real value of 100 EGP     {100 * index_start / index_now:.2f}")
    print()

    # 1. Index points added since January 2020 + current YoY contribution
    divisions = []
    for (region, level, division, _), points in series.items():
        if (region, level) != ("Total", "Division"):
            continue
        data = by_month(points)
        if "2020-01" in data and now in data:
            weight, index = data[now]
            yoy = annual_change(data, now)
            divisions.append((division, weight * (index - data["2020-01"][1]), yoy, weight * yoy * 100))
    divisions.sort(key=lambda row: -row[1])

    points_total = sum(row[1] for row in divisions)
    yoy_contrib_total = sum(row[3] for row in divisions)
    print(f"DIVISIONS - INDEX POINTS ADDED SINCE JANUARY 2020 (total {points_total:.2f})")
    for name, points, change, contrib_pp in divisions:
        print(f"{name:<56} {points:>6.2f}   annual {pct(change):>7}   YoY contrib {contrib_pp:>4.2f} pp")
    print(f"Sum of current YoY division contributions: {yoy_contrib_total:.2f} pp")
    print()

    # 2. Divisions above the headline annual rate (sorted highest to lowest)
    headline_change = annual_change(total, now)
    above = sorted((row for row in divisions if row[2] > headline_change), key=lambda row: -row[2])
    print(f"DIVISIONS ABOVE THE {pct(headline_change)} HEADLINE: {len(above)} of {len(divisions)}")
    print(", ".join(f"{name} {pct(change)}" for name, _, change, _ in above))
    print()

    # 3. Food sub-groups annual inflation
    food = []
    for (region, level, division, item), points in series.items():
        if (region, level, division) != ("Total", "Sub-group", "Food and Non-Alcoholic Beverages"):
            continue
        data = by_month(points)
        if now in data and year_before(now) in data:
            food.append((item, annual_change(data, now)))
    food.sort(key=lambda row: -row[1])
    print("FOOD SUB-GROUPS - ANNUAL CHANGE")
    for name, change in food:
        print(f"{name:<56} {pct(change)}")
    print()

    # 4. Urban vs Rural comparison
    print("URBAN VS RURAL - ANNUAL CHANGE")
    scopes = {region: by_month(series[(region,) + HEADLINE]) for region in ("Urban", "Rural", "Total")}
    for region, data in scopes.items():
        print(f"{region:<6} {pct(annual_change(data, now))}")
    shared = [
        month
        for month in sorted(set(scopes["Urban"]) & set(scopes["Rural"]))
        if year_before(month) in scopes["Urban"] and year_before(month) in scopes["Rural"]
    ]
    # Compare at one decimal place, the precision CAPMAS publishes.
    rural_ahead = sum(
        1 for month in shared
        if round(annual_change(scopes["Rural"], month), 3) > round(annual_change(scopes["Urban"], month), 3)
    )
    print(f"Rural was above urban in {rural_ahead} of the {len(shared)} months both have a year-earlier base.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compute Egypt CPI 2019-2026 headline & division analytics.")
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA, help="Path to cpi_egypt_2019_2026.xlsx")
    args = parser.parse_args()
    main(args.data)
