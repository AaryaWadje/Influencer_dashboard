# 📊 Instagram Influencer Engagement Intelligence Dashboard

> **Primary Objective:** *To understand how actively an influencer's audience interacts with their content over time — tracked via the **60-Day Engagement Rate**.*

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app.streamlit.app)

---

## 🚀 Deploy in 3 Steps

```bash
# 1. Clone & enter repo
git clone https://github.com/YOUR_USERNAME/insta-engagement-dashboard.git
cd insta-engagement-dashboard

# 2. Install
pip install -r requirements.txt

# 3. Run locally
streamlit run app.py
```

**Deploy to cloud:** Push to GitHub → [share.streamlit.io](https://share.streamlit.io) → New App → select `app.py` → Deploy.

---

## 📁 Files

```
├── app.py                          ← Main dashboard (single file)
├── top_insta_influencers_data.csv  ← Dataset (200 influencers)
├── requirements.txt                ← Python dependencies
├── .streamlit/
│   └── config.toml                 ← Dark theme config
└── README.md
```

---

## 📊 Dashboard Tabs

| Tab | Analysis Type | Key Charts |
|---|---|---|
| 📋 Descriptive | What is happening? | Distribution, Donut drill-down, Bubble universe, Box plots, Stats table |
| 🔬 Diagnostic | Why is it happening? | Correlation heatmap, Scatter matrix, Outlier map, Sunburst drill-down, Violin plots |
| 🔮 Predictive | What will happen? | Model comparison (RF/GBM/Ridge), Feature importance, Actual vs Predicted, Live Simulator |
| 💡 Prescriptive | What should be done? | Radar profiles, Opportunity matrix, Waterfall decomposition, Action heatmap |
| 🗂️ Raw Table | Full data | Sortable intelligence table + CSV download |

---

## 🔑 Key Findings

- **Follower Penalty:** Engagement rate decreases as follower count grows (r ≈ −0.25)
- **Sweet Spot:** 50–80M follower accounts deliver the best engagement-to-reach ratio
- **Top Predictor:** Like/Follower Ratio is the strongest single predictor of 60-day engagement
- **Post Volume:** Posting more does NOT drive higher engagement rates
- **Viral Threshold:** Only ~15% of top-200 influencers exceed 6% engagement (Viral tier)

---

## 🛠 Tech Stack

`Streamlit` · `Plotly` · `Pandas` · `NumPy` · `Scikit-learn`

---

*Dataset: Top 200 Instagram Influencers · Note: country column contains a cyclical data quality issue in the source file; all engagement metrics are valid.*
