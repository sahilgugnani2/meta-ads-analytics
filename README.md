# Meta Ads Performance Analytics Dashboard

![Python](https://img.shields.io/badge/Python-3.9-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.0-green)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7-orange)
![Seaborn](https://img.shields.io/badge/Seaborn-0.12-red)

## Project Overview

End-to-end marketing analytics project analyzing **$4.2M in Meta Ads spend** across 15 SMB campaigns over 90 days. Built to mirror real-world performance marketing analytics at scale — similar to work done managing USD 1M+ advertising portfolios at Accenture Canada.

## Business Problem

SMB advertisers running Meta Ads campaigns struggle to:
- Identify which campaigns deliver the best ROAS
- Optimize budget allocation across objectives
- Understand performance trends over time
- Make data-driven decisions on scaling vs pausing campaigns

## Key Findings

| Metric | Value |
|--------|-------|
| Total Ad Spend | $4,220,661 |
| Total Revenue Generated | $16,607,087 |
| Overall ROAS | 3.93x |
| Overall CPA | $13.48 |
| Overall CTR | 2.43% |
| Total Conversions | 313,078 |

- **Best Campaign:** Education Calgary — 5.76x ROAS
- **Worst Campaign:** Real Estate Vancouver — 2.60x ROAS
- **Recommendation:** Reallocate 20% of Real Estate budget to Education campaigns to improve portfolio ROAS by ~0.4x

## Dashboards

### Performance Dashboard
![Dashboard](outputs/meta_ads_dashboard.png)

### Optimization Insights
![Insights](outputs/meta_ads_insights.png)

## Project Structure
```
meta-ads-analytics/
├── data/
│   └── meta_ads_data.csv       # Generated campaign dataset
├── src/
│   ├── generate_data.py        # Dataset generation script
│   └── analysis.py             # Analysis and visualization
├── outputs/
│   ├── meta_ads_dashboard.png  # Main performance dashboard
│   └── meta_ads_insights.png   # Optimization insights
└── README.md
```

## Tech Stack

- **Python 3.9** — Core analysis
- **Pandas** — Data manipulation and aggregation
- **Matplotlib & Seaborn** — Data visualization
- **NumPy** — Statistical calculations

## How to Run
```bash
# Clone the repo
git clone https://github.com/sahilgugnani2/meta-ads-analytics.git
cd meta-ads-analytics

# Install dependencies
pip3 install pandas numpy matplotlib seaborn

# Generate dataset
python3 src/generate_data.py

# Run analysis
python3 src/analysis.py
```

## Skills Demonstrated

- Performance marketing analytics (ROAS, CPA, CTR, CPM)
- Campaign efficiency analysis and budget optimization
- Data visualization and executive dashboard design
- Statistical trend analysis
- Business recommendations from data insights

## Author

**Sahil Gugnani**
- Marketing & Data Analyst at Accenture Canada
- [LinkedIn](https://www.linkedin.com/in/sahil-gugnani-03aa39164/)
- [GitHub](https://github.com/sahilgugnani2)