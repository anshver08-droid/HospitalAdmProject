# Hospital Admissions and Bed Occupancy Dashboard

## Abstract
Hospital Admissions and Bed Occupancy Dashboard is an interactive analytics application for exploring synthetic hospital admission and bed-occupancy data. It combines data processing with descriptive statistics and visualizations to summarize admission volume, average length of stay, capacity utilization, and differences between departments. A scenario tool demonstrates how additional licensed beds would change the observed occupancy ratio under a fixed-demand assumption.

## Introduction
Hospitals need to understand how patient admissions and discharges relate to available bed capacity. A clear view of operational indicators can help analysts identify periods and departments that merit further investigation. Hospital Admissions and Bed Occupancy Dashboard provides a compact dashboard for exploring these indicators.

## Problem statement
The project addresses the difficulty of reviewing admission records and occupancy measures across dates and departments using separate raw tables. It organizes the supplied synthetic records into a set of interactive summaries and searchable views.

## Objectives
1. Summarize admission volume and completed length of stay.
2. Calculate bed occupancy from occupied and licensed bed-days.
3. Compare utilization across departments.
4. Visualize admission mix and daily occupancy patterns.
5. Provide a simple, transparent capacity scenario calculator.
6. Make the analysis accessible through a responsive web dashboard.

## Dataset
The project includes three processed CSV files: `fact_admissions.csv`, `fact_daily_bed_occupancy.csv`, and `dim_department.csv`. The records are synthetic and were supplied in the reference archive. No real patient information is intended to be present. The application does not claim that the dataset represents a real hospital.

## Methodology
1. Load the prepared CSV tables using Pandas.
2. Parse admission and stay dates.
3. Filter records by department and reporting month.
4. Aggregate admission counts, bed-days, and completed length of stay.
5. Calculate occupancy as occupied bed-days divided by licensed bed-days.
6. Group the daily occupancy series and department measures for visualization.
7. Expose calculations through FastAPI endpoints.
8. Render charts and tables in a responsive browser interface.

## System architecture
The browser loads the static dashboard from `public/`. JavaScript requests data from the FastAPI API. The API calls functions in `src/analytics.py`, which reads the processed CSV data from `data/processed/`. Locally, Uvicorn hosts the application. On Vercel, `api/index.py` exposes the FastAPI application as a Python function and the static dashboard is served from `public/`.

## Technologies
Python, FastAPI, Pandas, NumPy, Plotly.js, HTML, CSS, JavaScript, and Vercel.

## Key calculations
- Occupancy percentage = (occupied bed-days / available bed-days) × 100.
- ALOS = average calendar length of stay among completed admissions.
- Capacity-watch days = count of daily occupancy values greater than or equal to 85%.
- Scenario occupancy = occupied beds / (licensed beds + additional beds) × 100 for each date, averaged over the selected period.

## Results and discussion
The dashboard displays calculated metrics from the included CSV data at runtime. Values are not hard-coded in the interface. Department rankings, trend lines, and insight cards update when the user changes the filters. The capacity scenario is illustrative and assumes the observed occupied-bed demand does not change when capacity is added.

## Limitations
- The dataset is synthetic, not a real hospital information system.
- The application provides descriptive analytics, not patient-level clinical guidance.
- The capacity scenario does not include staffing, ward configuration, acuity, or demand response.
- Rule-based insights are intended as prompts for investigation, not definitive operational recommendations.
- The supplied data preparation was completed before this application consumes the processed tables; the application does not reproduce every upstream data-cleaning step.

## Future scope
Possible extensions include role-based access, scheduled ingestion, data validation dashboards, forecast models evaluated on held-out data, staffing and acuity constraints, and exportable PDF reports.

## Dataset acknowledgement
The included synthetic CSV data came from the user-provided reference archive. Its provenance should be disclosed in the submitted coursework as required by the course instructor.
