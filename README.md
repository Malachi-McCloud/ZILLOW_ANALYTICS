# Zillow Analytics (Virginia Housing Data)

This project provides a reproducible pipeline for analyzing Zillow housing data in Virginia.  
It includes Python scripts and Jupyter notebooks for cleaning, normalizing, and visualizing property values across cities.

## Features
- **Data ingestion**: Load Zillow CSVs and normalize geographic keys
- **Analysis scripts**: Modular Python code in `scripts/` for reproducible workflows
- **Visualization**: Jupyter notebooks for KPI dashboards and annotated charts
- **Environment management**: `requirements.txt` for reproducible installs
- **Clean repo**: `.gitignore` excludes venv, raw data, and outputs

## Getting Started
1. Clone the repo:
   ```bash
   git clone https://github.com/Malachi-McCloud/ZILLOW_ANALYTICS.git
   cd ZILLOW_ANALYTICS

2. Create a virtual environment
python3 -m venv venv
source venv/bin/activate


3. Install Dependencies
pip install -r requirements.txt

4. Run Analysis
python scripts/zillow_va_analytics.py


