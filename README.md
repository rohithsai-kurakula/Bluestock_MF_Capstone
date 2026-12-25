# Bluestock Mutual Fund Capstone

## Project Overview
Analysis of Indian Mutual Fund data including NAV history, AUM, SIP inflows, investor transactions, and scheme performance.

## Folder Structure
- data/raw - Raw CSV files and live NAV data
- data/processed - Cleaned data
- notebooks - EDA notebooks
- sql - SQL queries and database
- dashboard - Power BI dashboard
- reports - Final reports and PDFs

## Datasets
10 CSV files: fund master, NAV history, AUM by fund house, monthly SIP, category inflows, industry folio, scheme performance, investor transactions, portfolio holdings, benchmark indices.

## Live NAV Fetch
Fetched live NAV for 6 large cap schemes using mfapi.in API.

## How to Run
python data_ingestion.py
python live_nav_fetch.py
python data_cleaning.py
python eda_analysis.py
python performance_analytics.py
python advanced_analytics.py
python make_final_report.py
python make_pdf.py
python make_ppt.py