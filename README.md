# Rice Production Data Mining Project

A simple Streamlit dashboard for exploring anonymized survey responses from local rice farmers in Nueva Era, Veruela, Agusan del Sur.

## Files
- `app.py` — Streamlit dashboard source code
- `rice_farmers.csv` — anonymized survey data
- `requirements.txt` — Python dependencies
- `README.md` — project instructions

## Run locally
1. Install Python.
2. Open a terminal in this folder.
3. Install dependencies: `pip install -r requirements.txt`
4. Run the dashboard: `streamlit run app.py`

## Deploy on Streamlit Community Cloud
Upload all four files to a GitHub repository. In Streamlit Community Cloud, select that repository, branch `main`, and main file path `app.py`.

## Data note
The included dataset contains 10 anonymized survey responses and 18 survey variables. The dashboard provides descriptive summaries only; it does not train or validate a predictive model. Confirm the sample size, data collection, and research requirements with your adviser before making research claims.
