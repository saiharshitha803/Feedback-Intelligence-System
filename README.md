# 📊 Multi-Source Feedback Intelligence System

## Overview

The Multi-Source Feedback Intelligence System is a Python-based analytics solution that collects customer feedback from multiple sources, performs sentiment analysis, identifies trends, and generates actionable insights through an interactive Streamlit dashboard and automated PDF reports.

This project helps product managers and customer experience teams monitor user feedback, detect recurring issues, and track customer satisfaction over time.

---

## Features

### ✅ Multi-Source Data Integration
- Google Play Store Reviews
- Survey CSV Feedback Data

### ✅ Sentiment Analysis
- Positive Reviews
- Negative Reviews
- Neutral Reviews
- Confidence Scores
- Sentiment Polarity

### ✅ Trend Analysis
- Track sentiment changes over time
- Identify customer satisfaction trends

### ✅ Interactive Dashboard
- KPI Metrics
- Date Range Filters
- Source Filters
- Sentiment Distribution Charts
- Review Source Distribution Charts
- Trend Analysis Visualization
- Review Data Table

### ✅ PDF Report Generation
- Weekly Feedback Summary
- Review Statistics
- Sentiment Breakdown

### ✅ Data Export
- Download filtered review data as CSV

---

## Project Architecture

```text
Google Play Reviews
        |
        |
Survey CSV Data
        |
        v

Data Aggregation
        |
        v

Sentiment Analysis
        |
        v

Trend Detection
        |
        v

Streamlit Dashboard
        |
        v

PDF Report Generation
```

---

## Project Structure

```text
feedback-intelligence-system/
│
├── data/
│   └── survey.csv
│
├── fetch_reviews.py
├── sentiment_analysis.py
├── dashboard.py
├── report_generator.py
│
├── google_reviews.csv
├── combined_reviews.csv
├── analyzed_reviews.csv
├── Weekly_Report.pdf
│
├── requirements.txt
└── README.md
```
git remote add origin https://github.com/saiharshitha803/Feedback-Intelligence-System-Dashboard.git

---

## Technologies Used

- Python
- Pandas
- Streamlit
- TextBlob
- Google Play Scraper API
- ReportLab
- Matplotlib

---

## Installation

### Clone Repository

```bash
git clone <your-repository-url>
cd feedback-intelligence-system
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## How to Run

### Step 1: Fetch Reviews

```bash
python fetch_reviews.py
```

Creates:

```text
combined_reviews.csv
```

### Step 2: Perform Sentiment Analysis

```bash
python sentiment_analysis.py
```

Creates:

```text
analyzed_reviews.csv
```

### Step 3: Generate PDF Report

```bash
python report_generator.py
```

Creates:

```text
Weekly_Report.pdf
```

### Step 4: Launch Dashboard

```bash
python -m streamlit run dashboard.py
```

---

## Dashboard Features

### KPI Metrics
- Total Reviews
- Positive Reviews
- Negative Reviews
- Neutral Reviews

### Filters
- Date Range Filter
- Source Filter

### Visualizations
- Sentiment Distribution
- Source Distribution
- Sentiment Trend Analysis

### Data Table
- Complete Review Dataset

---

## Sample Output

### Dashboard
- Interactive Streamlit Dashboard
- Real-time filtering
- Trend visualization

### PDF Report
- Weekly review summary
- Sentiment statistics
- Stakeholder-ready reporting

---

## Future Improvements

- Apple App Store Review Integration
- Topic Modeling
- Word Cloud Visualization
- Advanced Issue Prioritization
- Real-Time Review Monitoring
- Email Alert System
- Machine Learning Sentiment Models

---

## Learning Outcomes

This project demonstrates:

- API Integration
- Data Aggregation
- Data Cleaning
- Sentiment Analysis
- Trend Analysis
- Dashboard Development
- PDF Report Automation
- Customer Experience Analytics
- Product Analytics

---

## Author

**Harshitha Sai**

Data Analytics | Python | Power BI | SQL | Customer Experience Analytics