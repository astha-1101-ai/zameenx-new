# ZameenX: Land Intelligence Platform (demo prototype)

Checks a land deal for six common risks (owner name, court cases, mutation, mortgage, area, legal-heir consent)
against a **fictional sample dataset**. Not a government service. Not legal advice.

## Run locally
```bash
# 1. Go into the project folder
cd zameenx

# 2. (Recommended) create a virtual environment
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 3. Install
pip install -r requirements.txt

# 4. Start
streamlit run app.py
```
Open http://localhost:8501

## Folder structure
```
zameenx/
  app.py                 entry point: sidebar navigation + language switch
  requirements.txt
  .streamlit/config.toml theme + upload limit
  assets/                logo and favicon
  data/land_records.csv  fictional sample records (district/tehsil columns added)
  core/                  logic, no page layout
    risk.py              the six checks and the score (original rules kept)
    data.py              CSV loading, validation, search
    messages.py          plain-language risk text, English + Hindi
    i18n.py              interface text, English + Hindi
    report.py            PDF report (ReportLab)
    ui.py                design system: CSS, icons, reusable HTML components
    charts.py            interactive Altair charts (Altair comes with Streamlit)
    store.py, config.py
  views/                 one file per page
    home.py  check.py  search.py  dashboard.py  map.py  documents.py  about.py
  tests/                 python -m pytest tests
```

## Before the demo
- Set `CONTACT_EMAIL` in `core/config.py` so the footer shows a contact address.
- Run `python -m pytest tests` (should pass).
- Set your team contact in `core/config.py`; open every page once in Hindi and English.
- The map needs internet (map tiles and the Leaflet library load from the web).

## Deploy (free): Streamlit Community Cloud
1. Put the project in a GitHub repository (`git init`, `git add .`, `git commit`, push). Keep `requirements.txt` at the repo root.
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **Create app**, pick the repository and branch, set **Main file path** to `app.py`, click **Deploy**.
4. After 2 to 3 minutes you get a public `*.streamlit.app` link to put on your slides.
Alternatives: Hugging Face Spaces (choose the Streamlit SDK) or Render.
Cloud tip: the first load after inactivity can take ~30 seconds, so open the link once before presenting.
