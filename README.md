# UniClave: Student Housing Market Screener
Market research tool that ranks university markets for student housing.

Version 1 ranks about 25 university markets using free public data: Census ACS
(income, rent, population) and College Scorecard / IPEDS (enrollment). It starts as
a Jupyter notebook and becomes a Streamlit app later.
See [docs/PLAN.md](docs/PLAN.md) for the v1 plan.

## Project layout

```
notebooks/             Jupyter notebooks (v1 analysis starts here)
app.py                 Streamlit dashboard (later stage of v1)
uniclave/              The project's Python code
  geography.py         University-to-ZIP-area matching
  scoring.py           Turns metrics into 0-100 scores with adjustable weights
  sources/             One file per data source (download + clean)
                       v1 uses census_acs.py and universities.py
scripts/
  refresh_data.py      Downloads and cleans all data into data/processed/
data/
  raw/                 Untouched downloads (not committed to git)
  processed/           Cleaned tables the notebook/app read (not committed to git)
  reference/           Small lookup files, e.g. the list of markets
tests/                 Automated checks
.streamlit/config.toml Dashboard colors and theme
.env.example           Template for your free API keys
```

## First-time setup (Windows)

1. Install Python 3.14 from https://www.python.org/downloads/windows/ using the
   **"Windows installer (64-bit)"** file. During installation, tick
   **"Add python.exe to PATH"**.
   On an ARM64 laptop (for example Snapdragon), still use the 64-bit (x64)
   installer, not the ARM64 one: `pyarrow`, which Streamlit requires, has no
   Windows ARM64 build, so `pip install` fails on ARM64 Python. Windows runs x64
   Python on ARM through built-in emulation.
2. Open a terminal in this folder and create a virtual environment (a private
   space for this project's packages):
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. Install the packages:
   ```
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and paste in your free API keys.
5. Open the notebook:
   ```
   jupyter lab
   ```
   Later, when the app exists, start it with `streamlit run app.py`
   (it opens at http://localhost:8501).

## Free API keys
- Census: https://api.census.gov/data/key_signup.html
- College Scorecard (api.data.gov): https://api.data.gov/signup/
