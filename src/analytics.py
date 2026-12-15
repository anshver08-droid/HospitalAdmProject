"""Data loading and analytics for Hospital Admissions and Bed Occupancy Dashboard.

The supplied dataset contains synthetic hospital admission records. This module
keeps calculations explicit so students can inspect and explain every KPI.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"


def _read_csv(name: str) -> pd.DataFrame:
    path = DATA_DIR / name
    if not path.exists():
        raise FileNotFoundError(f"Required dataset not found: {path}")
    return pd.read_csv(path)


ADMISSIONS = _read_csv("fact_admissions.csv")
DAILY = _read_csv("fact_daily_bed_occupancy.csv")
DEPARTMENTS = _read_csv("dim_department.csv")

for frame, column in ((ADMISSIONS, "admission_dt"), (DAILY, "stay_date")):
    frame[column] = pd.to_datetime(frame[column], errors="coerce")
ADMISSIONS["year_month"] = ADMISSIONS["admission_dt"].dt.strftime("%Y-%m")
DAILY["year_month"] = DAILY["stay_date"].dt.strftime("%Y-%m")


def filtered_frames(department: str = "All", month: str = "All") -> tuple[pd.DataFrame, pd.DataFrame]:
    admissions = ADMISSIONS.copy()
    daily = DAILY.copy()
    if department and department != "All":
        admissions = admissions[admissions.department_name == department]
        daily = daily[daily.department_name == department]
    if month and month != "All":
        admissions = admissions[admissions.year_month == month]
        daily = daily[daily.year_month == month]
    return admissions, daily


def filters() -> dict[str, list[str]]:
    months = sorted(ADMISSIONS.year_month.dropna().unique().tolist())
    return {
        "departments": ["All", *sorted(ADMISSIONS.department_name.dropna().unique().tolist())],
        "months": ["All", *months],
        "admission_types": ["All", *sorted(ADMISSIONS.admission_type.dropna().unique().tolist())],
    }


def overview(department: str = "All", month: str = "All") -> dict[str, Any]:
    admissions, daily = filtered_frames(department, month)
    completed = admissions[admissions.missing_discharge_flag == 0]
    occupied = int(daily.occupied_beds.sum()) if not daily.empty else 0
    available = int(daily.licensed_beds.sum()) if not daily.empty else 0
    occupancy = round(occupied / available * 100, 2) if available else 0.0
    daily_rollup = daily.groupby("stay_date", as_index=False).agg(
        occupied_beds=("occupied_beds", "sum"), licensed_beds=("licensed_beds", "sum")
    ) if not daily.empty else pd.DataFrame(columns=["stay_date", "occupied_beds", "licensed_beds"])
    daily_rollup["occupancy_pct"] = np.where(
        daily_rollup.licensed_beds > 0,
        daily_rollup.occupied_beds / daily_rollup.licensed_beds * 100,
        0,
    )
    return {
        "admissions": int(admissions.admission_id.nunique()),
        "occupancy_pct": occupancy,
        "alos_days": round(float(completed.los_calendar_days.mean()), 2) if not completed.empty else 0.0,
        "active_stays": int((admissions.stay_status == "Active / Open").sum()),
        "peak_days": int((daily_rollup.occupancy_pct >= 85).sum()),
        "critical_days": int((daily_rollup.occupancy_pct >= 90).sum()),
        "occupied_bed_days": occupied,
        "available_bed_days": available,
        "departments": int(admissions.department_name.nunique()),
        "date_range": {
            "start": str(daily.stay_date.min().date()) if not daily.empty else None,
            "end": str(daily.stay_date.max().date()) if not daily.empty else None,
        },
    }


def daily_trend(department: str = "All", month: str = "All") -> list[dict[str, Any]]:
    _, daily = filtered_frames(department, month)
    if daily.empty:
        return []
    grouped = daily.groupby("stay_date", as_index=False).agg(
        occupied=("occupied_beds", "sum"), available=("licensed_beds", "sum"),
        admissions=("new_admissions", "sum"), discharges=("discharges_count", "sum")
    ).sort_values("stay_date")
    grouped["occupancy"] = np.where(grouped.available > 0, grouped.occupied / grouped.available * 100, 0)
    return [{"date": r.stay_date.strftime("%Y-%m-%d"), "occupancy": round(float(r.occupancy), 2),
             "admissions": int(r.admissions), "discharges": int(r.discharges)} for r in grouped.itertuples()]


def department_performance(month: str = "All") -> list[dict[str, Any]]:
    daily = DAILY if month == "All" else DAILY[DAILY.year_month == month]
    admissions = ADMISSIONS if month == "All" else ADMISSIONS[ADMISSIONS.year_month == month]
    occ = daily.groupby("department_name", as_index=False).agg(
        occupied=("occupied_beds", "sum"), available=("licensed_beds", "sum")
    )
    los = admissions[admissions.missing_discharge_flag == 0].groupby("department_name", as_index=False).agg(
        admissions=("admission_id", "nunique"), alos=("los_calendar_days", "mean")
    )
    result = occ.merge(los, on="department_name", how="left").fillna(0)
    result["occupancy"] = np.where(result.available > 0, result.occupied / result.available * 100, 0)
    result = result.sort_values("occupancy", ascending=False)
    return [{"department": r.department_name, "occupancy": round(float(r.occupancy), 2),
             "admissions": int(r.admissions), "alos": round(float(r.alos), 2),
             "occupied_bed_days": int(r.occupied), "available_bed_days": int(r.available)}
            for r in result.itertuples()]


def admission_mix(department: str = "All", month: str = "All") -> list[dict[str, Any]]:
    admissions, _ = filtered_frames(department, month)
    counts = admissions.groupby("admission_type").size().sort_values(ascending=False)
    return [{"type": str(k), "count": int(v)} for k, v in counts.items()]


def admission_rows(department: str = "All", month: str = "All", search: str = "", limit: int = 100) -> list[dict[str, Any]]:
    admissions, _ = filtered_frames(department, month)
    if search:
        term = search.strip().lower()
        mask = admissions.astype(str).apply(lambda col: col.str.lower().str.contains(term, na=False)).any(axis=1)
        admissions = admissions[mask]
    columns = ["admission_id", "patient_id", "department_name", "admission_type", "primary_diagnosis",
               "admission_dt", "stay_status", "los_calendar_days", "effective_bed_days"]
    rows = admissions[columns].sort_values("admission_dt", ascending=False).head(max(1, min(limit, 500))).copy()
    rows["admission_dt"] = rows.admission_dt.dt.strftime("%Y-%m-%d %H:%M")
    rows = rows.astype(object).where(pd.notna(rows), None)
    return rows.to_dict(orient="records")


def capacity_scenario(extra_beds: int = 0, department: str = "All") -> dict[str, Any]:
    _, daily = filtered_frames(department, "All")
    extra_beds = max(0, min(int(extra_beds), 500))
    if daily.empty:
        return {"current_average": 0, "scenario_average": 0, "peak_current": 0, "peak_scenario": 0, "extra_beds": extra_beds}
    by_day = daily.groupby("stay_date", as_index=False).agg(
        occupied=("occupied_beds", "sum"), available=("licensed_beds", "sum")
    )
    current = np.where(by_day.available > 0, by_day.occupied / by_day.available * 100, 0)
    scenario = np.where(by_day.available + extra_beds > 0, by_day.occupied / (by_day.available + extra_beds) * 100, 0)
    return {"current_average": round(float(np.mean(current)), 2),
            "scenario_average": round(float(np.mean(scenario)), 2),
            "peak_current": round(float(np.max(current)), 2),
            "peak_scenario": round(float(np.max(scenario)), 2), "extra_beds": extra_beds}


def insight_cards(department: str = "All", month: str = "All") -> list[dict[str, str]]:
    stats = overview(department, month)
    depts = department_performance(month)
    insights: list[dict[str, str]] = []
    if depts:
        top = depts[0]
        insights.append({"title": "Highest utilization", "body": f"{top['department']} recorded the highest occupancy at {top['occupancy']:.1f}% for the selected period."})
    if stats["peak_days"]:
        insights.append({"title": "Capacity pressure", "body": f"{stats['peak_days']} days reached at least 85% occupancy. Review staffing and discharge planning around high-demand periods."})
    else:
        insights.append({"title": "Capacity headroom", "body": "No days crossed the 85% occupancy watch threshold in this selection."})
    insights.append({"title": "Length of stay", "body": f"Average completed length of stay is {stats['alos_days']:.2f} calendar days. Compare departments before drawing operational conclusions."})
    return insights
