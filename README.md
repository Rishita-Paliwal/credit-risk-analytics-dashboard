# Credit Risk Analytics Dashboard

A business intelligence and data analytics project that analyzes customer credit behavior and classifies customers into risk categories using SQL, Python, PostgreSQL, Power BI, and Google Cloud Platform.

## Project Overview

Financial institutions need to identify customers who pose a higher credit risk. This project analyzes customer financial data, payment behavior, credit utilization, income levels, and debt metrics to generate actionable insights through an interactive Power BI dashboard.

The dashboard helps stakeholders understand customer risk distribution, identify high-risk segments, and explore customer characteristics through dynamic filtering and KPI metrics.

---

## Technologies Used

* Python
* PostgreSQL
* SQL
* Power BI
* Google Cloud Platform (Planned Enhancement)
* Pandas
* Matplotlib
* Git & GitHub

---

## Project Workflow

Raw Credit Risk Dataset

↓

Python Data Cleaning & Processing

↓

PostgreSQL Database Storage

↓

Risk Segmentation & SQL Analysis

↓

Power BI Dashboard & Business Insights

---

## Dashboard Features

### KPI Cards

* Total Customers
* Average Credit Score
* Average Income
* High Risk Customers

### Visualizations

* Customer Risk Distribution
* Employment Status Distribution
* Credit Card Type Distribution
* Average Credit Score by Risk Segment
* Average Income by Risk Segment

### Interactive Filters

* Risk Segment Filter
* Location Filter

---

## Project Structure

```text
credit-risk-analytics-dashboard/
│
├── data/
│   ├── credit_risk_dataset_utf8.csv
│   └── processed_credit_risk.csv
│
├── python/
│   ├── database_connection.py
│   ├── export_dataset.py
│   ├── risk_analysis.py
│   ├── risk_chart.py
│   └── requirements.txt
│
├── powerbi/
│   ├── Credit_Risk_Analytics_Dashboard.pbix
│   └── dashboard_screenshots/
│
├── README.md
├── LICENSE
└── .gitignore
```

---

## Dashboard Screenshots

### Dashboard Overview

![Dashboard Overview](powerbi/dashboard_screenshots/dashboard_overview.png)

### High Risk Filter

![High Risk Filter](powerbi/dashboard_screenshots/dashboard_high_risk_filter.png)

### Location Filter

![Location Filter](powerbi/dashboard_screenshots/dashboard_location_filter.png)

---

## Key Business Insights

* High Risk customers form the largest risk category.
* Customers with lower risk profiles generally maintain higher credit scores.
* Income levels vary significantly across customer risk segments.
* Employment status influences customer risk distribution.
* Interactive filtering enables location-based and risk-based analysis.

---

## Security Improvements

* Removed hardcoded database credentials from source code.
* Rotated PostgreSQL credentials after repository security review.
* Configured `.gitignore` to prevent sensitive files from being tracked.

---

## Future Enhancements

* Google Cloud Storage (GCS) integration
* BigQuery integration
* Machine Learning-based credit risk prediction
* Automated data refresh pipelines
* Real-time business dashboards

---

## Author

**Rishita Paliwal**

