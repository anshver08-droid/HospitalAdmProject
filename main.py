"""Hospital Admissions and Bed Occupancy Dashboard FastAPI application; serves locally and as a Vercel Python function."""
from __future__ import annotations
from fastapi import FastAPI, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from src import analytics

ROOT = Path(__file__).resolve().parent
app = FastAPI(title="Hospital Admissions and Bed Occupancy Dashboard API", version="1.0.0", description="Hospital flow and capacity analytics")

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(ROOT / "public" / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "application": "Hospital Admissions and Bed Occupancy Dashboard", "dataset": "synthetic hospital admissions"}

@app.get("/api/filters")
def get_filters():
    return analytics.filters()

@app.get("/api/overview")
def get_overview(department: str = "All", month: str = "All"):
    return analytics.overview(department, month)

@app.get("/api/trend")
def get_trend(department: str = "All", month: str = "All"):
    return analytics.daily_trend(department, month)

@app.get("/api/departments")
def get_departments(month: str = "All"):
    return analytics.department_performance(month)

@app.get("/api/admission-mix")
def get_admission_mix(department: str = "All", month: str = "All"):
    return analytics.admission_mix(department, month)

@app.get("/api/admissions")
def get_admissions(department: str = "All", month: str = "All", search: str = "", limit: int = Query(100, ge=1, le=500)):
    return analytics.admission_rows(department, month, search, limit)

@app.get("/api/insights")
def get_insights(department: str = "All", month: str = "All"):
    return analytics.insight_cards(department, month)

@app.get("/api/capacity-scenario")
def get_capacity_scenario(extra_beds: int = Query(0, ge=0, le=500), department: str = "All"):
    return analytics.capacity_scenario(extra_beds, department)

# Serve the static frontend in local development. Vercel serves public assets itself.
app.mount("/assets", StaticFiles(directory=ROOT / "public" / "assets"), name="assets")
