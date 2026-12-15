<<<<<<< HEAD
# Hospital Admissions and Bed Occupancy Dashboard

Hospital Admissions and Bed Occupancy Dashboard is a Python-based hospital operations analytics application. It explores admission patterns, bed occupancy, length of stay, department performance, and simple capacity scenarios through an interactive dashboard.

> **Dataset note:** The included admission data is synthetic and was supplied in the reference archive. It does not represent real patients or a real hospital. Preserve this disclosure when presenting or publishing the project.

## Features

- Hospital overview KPIs: admissions, bed occupancy, average length of stay, and capacity-watch days.
- Daily occupancy trend with an 85% watch threshold.
- Admission-type mix visualization.
- Department performance comparison.
- Searchable admission-level records.
- CSV export for the overview and displayed records.
- Capacity what-if simulator for adding beds.
- Responsive dashboard layout for desktop and mobile.
- FastAPI JSON API and automated calculation tests.

## Technology

- Python 3.11+
- FastAPI
- Pandas and NumPy
- Plotly.js for interactive charts
- HTML, CSS, and JavaScript
- Vercel Python Functions for deployment

## Run locally in VS Code

1. Extract the ZIP and open the `Hospital Admissions and Bed Occupancy Dashboard` folder in VS Code.
2. Open a terminal in the project folder.
3. Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
5. Start the server:
   ```bash
   uvicorn main:app --reload
   ```
6. Open `http://127.0.0.1:8000`.

API health check: `http://127.0.0.1:8000/api/health`

## Run tests

```bash
python -m unittest discover -s tests -v
```

## GitHub

Create an empty repository on GitHub, then run these commands from the project folder:

```bash
git init
git add .
git commit -m "Build Hospital Admissions and Bed Occupancy Dashboard hospital analytics dashboard"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your own repository URL. Do not upload `.venv` or secrets.

## Deploy to Vercel

This project includes `vercel.json` and a Vercel Python entry point at `api/index.py`.

1. Push the project to GitHub.
2. Sign in to Vercel and choose **Add New → Project**.
3. Import your Hospital Admissions and Bed Occupancy Dashboard GitHub repository.
4. Keep the project root as the repository root.
5. Use the included `vercel.json`; no frontend build command is required.
6. Deploy.

The Python function reads the CSV files from `data/processed/`, which are included through the `includeFiles` setting in `vercel.json`.

If Vercel reports a build/runtime issue, check its deployment build log and confirm that the project is using Python 3.11 or a supported Python runtime. Hosting-provider settings and runtime availability can change independently of this repository.

## API endpoints

| Endpoint | Purpose |
|---|---|
| `/api/health` | Service status |
| `/api/filters` | Department and month options |
| `/api/overview` | Main KPI summary |
| `/api/trend` | Daily occupancy trend |
| `/api/departments` | Department comparison |
| `/api/admission-mix` | Admission type distribution |
| `/api/admissions` | Searchable admission records |
| `/api/insights` | Rule-based observations |
| `/api/capacity-scenario` | Additional-bed scenario calculation |

Most endpoints accept `department` and/or `month` query parameters. Example:

`/api/overview?department=Cardiology&month=2026-03`

## Project structure

```text
Hospital Admissions and Bed Occupancy Dashboard/
├── api/index.py                 # Vercel Python entry point
├── main.py                      # FastAPI application and API routes
├── src/analytics.py             # Data loading and analytics calculations
├── data/processed/              # Included synthetic CSV datasets
├── public/index.html            # Dashboard page
├── public/assets/styles.css     # Responsive visual design
├── public/assets/app.js         # Dashboard interactions and charts
├── tests/test_analytics.py      # Unit tests
├── documentation/               # Project report and viva notes
├── requirements.txt
├── vercel.json
└── README.md
```

## Analytical definitions

- **Bed occupancy:** Sum of occupied bed-days divided by sum of licensed bed-days, multiplied by 100.
- **Average length of stay (ALOS):** Mean `los_calendar_days` for completed admissions (`missing_discharge_flag = 0`).
- **Capacity-watch day:** A date with daily occupancy at or above 85%.
- **Critical day:** A date with daily occupancy at or above 90%.
- **Capacity scenario:** Recalculates daily occupancy with the same observed occupied beds and a user-selected number of additional beds. It is an illustrative scenario, not a demand forecast.

## Academic integrity and limitations

The data is synthetic and its provenance should be acknowledged in coursework according to the instructor's requirements. The insights are descriptive, not clinical recommendations. The capacity simulator assumes observed demand stays constant and does not model staffing, patient acuity, or operational constraints. Review the formulas and explain the analysis in your own words before presenting.
=======
# HospitalAdmProject
>>>>>>> 4fc9106d516f246cebd30f1585955332908a8751
