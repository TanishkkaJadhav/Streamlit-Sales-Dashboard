# Sample Superstore Sales Dashboard

An interactive EDA dashboard built with Streamlit and Plotly for exploring sales performance across regions, states, and cities in the classic Superstore retail dataset.

## Overview

This app lets a user upload their own sales dataset (or fall back to a bundled sample file), then slice the data by date range and location to instantly see how sales break down by product category and region. It's built as a lightweight, no-code-required exploration tool — point it at a CSV and start filtering.

## Features

- **File upload** — drop in any CSV with the same column structure as the Superstore dataset, or run with the default sample data
- **Date range filter** — restrict the analysis to a specific Order Date window
- **Cascading location filters** — sidebar multiselects for Region, then State (scoped to the selected regions), then City (scoped to the selected states)
- **Category-wise Sales** — bar chart of total sales by product category, with dollar values labeled on each bar
- **Region-wise Sales** — donut chart showing each region's share of total sales

## Tech Stack

- **Streamlit** — app framework and UI
- **Plotly Express** — interactive bar and pie/donut charts
- **Pandas** — data loading, filtering, and aggregation

## Dataset

Expects a CSV or Excel file with at least these columns: `Order Date`, `Region`, `State`, `City`, `Category`, `Sales`. The classic [Sample Superstore dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) (also widely used in Tableau tutorials) works directly.

## Running Locally

1. Clone the repo and move into the project folder.
2. Install dependencies:
   ```
   pip install streamlit plotly pandas openpyxl
   ```
3. If you're not using the file uploader, update the hardcoded fallback path in `app.py` (currently a local Windows path) to point to wherever you keep `Superstore_sampledata.xlsx`, or just remove the fallback and rely on the uploader.
4. Run the app:
   ```
   streamlit run app.py
   ```
5. Open the local URL Streamlit prints in your terminal, then upload a CSV or use the bundled sample data.

## Possible Next Steps

- Add Sub-Category and time-series (monthly/yearly) sales trend charts
- Add Profit and Discount metrics alongside Sales
- Add a "Download filtered data" button for the current selection
- Deploy on Streamlit Community Cloud for a live, shareable link

## Author

**Tanzi** — B.Tech IT (AI & Data Science), Vishwakarma Institute of Technology
[LinkedIn] · [GitHub] · [Portfolio site]
