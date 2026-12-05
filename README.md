# India Equity Momentum Dashboard — Cloud Deployment

This app is packaged for deployment on Streamlit Community Cloud.

## Deploy to the cloud

### Step 1 — Create a GitHub repository
1. Sign in to GitHub and create a new **private** repository (recommended while the project is under development).
2. Extract this ZIP file on your computer.
3. Upload all files and folders inside the extracted folder to the repository. Make sure `.streamlit/config.toml` is included.
4. Commit the files to the `main` branch.

### Step 2 — Publish on Streamlit Community Cloud
1. Open https://share.streamlit.io/
2. Sign in using the GitHub account that owns the repository.
3. Select **Create app**.
4. Choose your repository, branch `main`, and main file path `app.py`.
5. Select **Deploy**. Streamlit will install `requirements.txt` and publish the app with a shareable HTTPS URL.

### Step 3 — Keep the app private / protect access
Before uploading sensitive or paid data:
- Keep the GitHub repository private.
- Review Streamlit's current app visibility and workspace controls.
- Do not place API keys, passwords, broker tokens or other credentials in `app.py`, CSV files or GitHub.
- Add credentials through Streamlit app **Settings → Secrets** if/when API integrations are implemented.
- Rotate any key that has accidentally been committed.

## Current implementation status

Included:
- Interactive ranking dashboard.
- Short-term, positional and long-term scoring horizons.
- Technical and fundamental score calculations from uploaded CSV inputs.
- Management and sector score input fields.
- Stock detail view, filters and CSV export.

Not yet connected:
- Live NSE/BSE market feed.
- Automated full Indian stock universe ingestion.
- Broker API.
- Actual quarterly/annual filing ingestion.
- AI concall and annual report extraction.
- RBI/MOSPI/global macro data feeds.
- Backtesting engine and daily scheduled refresh.

The dashboard currently displays a small **illustrative demo universe** until you upload a CSV of verified data. Do not use the sample figures to make investment decisions.

## CSV format

Use `stock_data_template.csv`. Required columns:
`symbol, company, sector, market_cap_cr, ret_1m, ret_3m, ret_6m, ret_12m, rsi, rel_volume, revenue_growth, ebitda_growth, pat_growth, debt_equity, management_input, sector_input`

Percent returns and growth values should be numeric percentage points (e.g. `12.5` means 12.5%), not decimal fractions (0.125).

## Local run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Important

This is a research prototype, not investment advice or a live market terminal. Verify every data point, timestamp, corporate action and source before relying on a ranking. Use only data you are authorised to access and display, and comply with exchange, vendor and broker terms.
