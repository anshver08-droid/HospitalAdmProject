# Dataset notes

The `processed/` directory contains the three CSV tables consumed by Hospital Admissions and Bed Occupancy Dashboard:

- `fact_admissions.csv`: admission-level synthetic records and calculated stay flags.
- `fact_daily_bed_occupancy.csv`: department-by-date occupied and licensed bed counts.
- `dim_department.csv`: department names, licensed bed counts, locations, and target utilization values.

The dataset was supplied in the user's reference archive and is synthetic. It is not a real patient dataset. Do not present its records or computed results as observations from a real hospital.
