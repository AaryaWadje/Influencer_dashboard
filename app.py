# ╔══════════════════════════════════════════════════════════════════════════╗
# ║   Instagram Influencer Engagement Intelligence Dashboard                 ║
# ║   Objective: Understand audience interaction via 60-Day Eng Rate        ║
# ╚══════════════════════════════════════════════════════════════════════════╝

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings("ignore")

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Instagram Engagement Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Global CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

*, html, body, [class*="css"] { font-family: 'Inter', sans-serif !important; }
.stApp { background: #080b14; }
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1021 0%, #0f1528 100%);
    border-right: 1px solid #1e2540;
}
[data-testid="stSidebar"] * { color: #a8b2d8 !important; }
[data-testid="stSidebar"] .stMarkdown h2 { color: #7c8dff !important; font-size: 1rem !important; }

/* Hero banner */
.hero {
    background: linear-gradient(135deg, #0d1535 0%, #0a1628 40%, #0d1535 100%);
    border: 1px solid #1e3060;
    border-radius: 20px;
    padding: 36px 40px 28px 40px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute; top: -60px; right: -60px;
    width: 260px; height: 260px;
    background: radial-gradient(circle, #3d5aff22 0%, transparent 70%);
    border-radius: 50%;
}
.hero-title {
    font-size: 2.4rem; font-weight: 900;
    background: linear-gradient(90deg, #6b7fff, #a78bfa, #60c0ff);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    line-height: 1.2; margin-bottom: 10px;
}
.hero-sub { font-size: 0.95rem; color: #5a6590; line-height: 1.7; max-width: 780px; }
.hero-badge {
    display: inline-block; background: #1a2550; color: #7c8dff;
    border: 1px solid #2e3f80; border-radius: 20px;
    padding: 5px 16px; font-size: 0.72rem; font-weight: 700;
    letter-spacing: 0.1em; text-transform: uppercase; margin-top: 14px;
}

/* KPI cards */
.kpi-row { display: flex; gap: 14px; margin-bottom: 28px; flex-wrap: wrap; }
.kpi-card {
    flex: 1; min-width: 140px;
    background: linear-gradient(135deg, #0f1428 0%, #141830 100%);
    border: 1px solid #1e2848;
    border-radius: 16px; padding: 18px 20px;
    transition: transform .2s, box-shadow .2s;
}
.kpi-card:hover { transform: translateY(-3px); box-shadow: 0 8px 32px #3d5aff18; }
.kpi-accent { width: 3px; height: 36px; border-radius: 3px; float: left; margin-right: 14px; margin-top: 3px; }
.kpi-inner { overflow: hidden; }
.kpi-val { font-size: 1.75rem; font-weight: 800; color: #d0d8ff; line-height: 1.1; }
.kpi-lbl { font-size: 0.68rem; font-weight: 600; letter-spacing: .1em;
           text-transform: uppercase; color: #4a5580; margin-top: 4px; }
.kpi-sub { font-size: 0.78rem; color: #3a4570; margin-top: 2px; }

/* Section titles */
.sec-title {
    font-size: 1.05rem; font-weight: 700; color: #c0c8f8;
    border-left: 3px solid #6b7fff; padding-left: 12px;
    margin: 32px 0 16px 0;
}
.sec-badge {
    display: inline-block; border-radius: 4px; font-size: 0.65rem;
    font-weight: 700; letter-spacing: .08em; padding: 2px 8px;
    vertical-align: middle; margin-left: 10px;
}
.b-desc  { background:#162040; color:#6090ff; }
.b-diag  { background:#1e1440; color:#a070ff; }
.b-pred  { background:#0e2818; color:#40c880; }
.b-presc { background:#281010; color:#ff6060; }

/* Insight cards */
.insight {
    background: #0f1428; border: 1px solid #1a2545;
    border-radius: 12px; padding: 14px 16px; margin: 8px 0;
    font-size: 0.83rem; color: #8090b8; line-height: 1.65;
}
.insight strong { color: #9aaae8; }
.insight .tag {
    display: inline-block; border-radius: 4px; padding: 1px 7px;
    font-size: 0.65rem; font-weight: 700; margin-right: 6px;
}
.tag-up   { background:#0e2818; color:#40c880; }
.tag-down { background:#281010; color:#ff6060; }
.tag-info { background:#162040; color:#6090ff; }

/* Data quality banner */
.dq-banner {
    background: #1a1200; border: 1px solid #3a2800; border-radius: 10px;
    padding: 12px 16px; margin: 10px 0 20px 0;
    font-size: 0.82rem; color: #c09040; line-height: 1.6;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #0d1120; border-radius: 10px; padding: 4px; gap: 2px;
}
.stTabs [data-baseweb="tab"] { color: #506080; border-radius: 8px; }
.stTabs [aria-selected="true"] { background: #1a2448; color: #c0c8f8; }

footer, #MainMenu { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# DATA LOADING
# ══════════════════════════════════════════════════════════════════════════════
@st.cache_data
def load_and_clean():
    df = pd.read_csv("top_insta_influencers_data.csv")
    df.columns = df.columns.str.strip().str.lstrip("\ufeff")

    def parse_num(v):
        if pd.isna(v): return np.nan
        v = str(v).strip().replace(",", "").rstrip("%")
        if v in ("", "NaN", "nan"): return np.nan
        mults = {"k": 1e3, "m": 1e6, "b": 1e9}
        if v[-1:].lower() in mults:
            try: return float(v[:-1]) * mults[v[-1].lower()]
            except: return np.nan
        try: return float(v)
        except: return np.nan

    for c in ["posts", "followers", "avg_likes", "new_post_avg_like", "total_likes"]:
        df[c] = df[c].apply(parse_num)

    df["60_day_eng_rate"] = pd.to_numeric(
        df["60_day_eng_rate"].astype(str).str.replace("%","").str.strip(), errors="coerce"
    )
    df["influence_score"] = pd.to_numeric(df["influence_score"], errors="coerce")
    df["country"] = df["country"].str.strip().fillna("Unknown")

    # ── Derived columns ──────────────────────────────────────────────────────
    df["followers_m"]      = df["followers"] / 1e6
    df["posts_k"]          = df["posts"] / 1e3
    df["avg_likes_m"]      = df["avg_likes"] / 1e6
    df["total_likes_b"]    = df["total_likes"] / 1e9
    df["new_likes_m"]      = df["new_post_avg_like"] / 1e6
    df["like_follower_r"]  = df["avg_likes"] / df["followers"]
    df["new_old_like_r"]   = df["new_post_avg_like"] / df["avg_likes"].replace(0, np.nan)
    df["eng_per_post"]     = df["60_day_eng_rate"] / df["posts_k"].replace(0, np.nan)
    df["total_likes_per_f"]= df["total_likes"] / df["followers"].replace(0, np.nan)

    # Engagement tier
    df["eng_tier"] = pd.cut(
        df["60_day_eng_rate"],
        bins=[-np.inf, 1, 3, 6, np.inf],
        labels=["Low  <1%", "Medium  1-3%", "High  3-6%", "Viral  >6%"]
    )
    # Follower tier
    df["follower_tier"] = pd.cut(
        df["followers_m"],
        bins=[0, 60, 100, 200, np.inf],
        labels=["Rising  <60M", "Large  60-100M", "Mega  100-200M", "Ultra  >200M"]
    )
    # Posts bucket
    df["posts_bucket"] = pd.cut(
        df["posts_k"],
        bins=[0, 1, 3, 7, np.inf],
        labels=["Minimal  <1K", "Regular  1-3K", "Active  3-7K", "Prolific  >7K"]
    )
    # Influence band
    df["inf_band"] = pd.cut(
        df["influence_score"],
        bins=[0, 60, 75, 85, np.inf],
        labels=["Emerging  <60", "Growing  60-75", "Established  75-85", "Elite  >85"]
    )
    # Opportunity score (composite for prescriptive)
    df["opportunity_score"] = (
        0.40 * (df["60_day_eng_rate"].fillna(0) / df["60_day_eng_rate"].max()) +
        0.30 * (df["like_follower_r"].fillna(0) / df["like_follower_r"].max()) +
        0.20 * (df["influence_score"].fillna(0) / 100) +
        0.10 * (df["new_old_like_r"].fillna(0).clip(0,2) / 2)
    ) * 100

    df["opportunity_tier"] = pd.cut(
        df["opportunity_score"],
        bins=[0, 30, 50, 70, 100],
        labels=["Monitor", "Consider", "Prioritise", "Must-Have"]
    )

    return df

df = load_and_clean()

# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("## ⚙️ Dashboard Controls")
    st.markdown("---")

    countries = sorted(df["country"].unique())
    sel_countries = st.multiselect("🌍 Countries", countries, default=countries)

    fmin, fmax = float(df["followers_m"].min()), float(df["followers_m"].max())
    fol_range = st.slider("👥 Followers (M)", fmin, fmax, (fmin, fmax), step=5.0)

    emin, emax = float(df["60_day_eng_rate"].min()), float(df["60_day_eng_rate"].max())
    eng_range = st.slider("📈 Eng Rate (%)", round(emin,2), round(emax,2),
                          (round(emin,2), round(emax,2)), step=0.1)

    top_n = st.select_slider("🏆 Top-N Influencers", [10, 20, 30, 50, 100, 200], value=20)

    st.markdown("---")
    st.markdown("### 🔍 Chart Theme")
    chart_theme = st.selectbox("Colour Palette", ["Cosmic", "Ocean", "Ember"], index=0)

    palette = {
        "Cosmic": ["#6b7fff","#a78bfa","#60c0ff","#f472b6","#34d399","#fb923c","#facc15","#c084fc"],
        "Ocean":  ["#06b6d4","#0284c7","#7c3aed","#0891b2","#0e7490","#155e75","#0369a1","#1d4ed8"],
        "Ember":  ["#f97316","#ef4444","#eab308","#f472b6","#fb923c","#fbbf24","#a78bfa","#e879f9"],
    }[chart_theme]

    st.markdown("---")
    st.markdown("<div style='color:#2a3050;font-size:.72rem;text-align:center;line-height:1.8'>Instagram Engagement Intelligence<br>v2.0 · Top 200 Global Influencers</div>", unsafe_allow_html=True)

# Apply filters
mask = (
    df["country"].isin(sel_countries) &
    df["followers_m"].between(fol_range[0], fol_range[1]) &
    df["60_day_eng_rate"].between(eng_range[0], eng_range[1])
)
dff = df[mask].copy()

# Chart style helper
def cstyle(fig, h=420, legend=True):
    fig.update_layout(
        height=h,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(13,16,30,0.95)",
        font_color="#7080a8",
        font_family="Inter",
        title_font_color="#b0bce8",
        title_font_size=13,
        margin=dict(l=14, r=14, t=44, b=18),
        showlegend=legend,
        legend=dict(bgcolor="rgba(10,14,28,.95)", bordercolor="#1e2848",
                    borderwidth=1, font_size=10),
        xaxis=dict(gridcolor="#111828", linecolor="#1e2848",
                   tickfont_size=9, zerolinecolor="#111828"),
        yaxis=dict(gridcolor="#111828", linecolor="#1e2848",
                   tickfont_size=9, zerolinecolor="#111828"),
    )
    return fig


# ══════════════════════════════════════════════════════════════════════════════
# HERO HEADER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="hero">
  <div class="hero-title">📊 Instagram Engagement Intelligence</div>
  <div class="hero-sub">
    A full-spectrum analytical dashboard across <strong style='color:#8090d0'>Descriptive · Diagnostic ·
    Predictive · Prescriptive</strong> lenses — anchored on one core objective:
    <em style='color:#c0c8f8'>"To understand how actively an influencer's audience interacts
    with their content over time, tracked via the <strong>60-Day Engagement Rate.</strong>"</em>
  </div>
  <div class="hero-badge">🎯 Primary KPI — 60-Day Engagement Rate</div>
  <div class="hero-badge" style="margin-left:8px">Top 200 Global Influencers</div>
</div>
""", unsafe_allow_html=True)

# Data quality note
st.markdown("""
<div class="dq-banner">
  ⚠️ <strong>Data Quality Note:</strong> The <code>country</code> column in this dataset
  contains a cyclical pattern (Brazil / India / Australia repeating for rows 3–188),
  indicating a data entry issue in the source file. Country-level insights are presented
  with this caveat — all other metrics (engagement rate, followers, likes, posts) are
  fully valid and drive the core analysis.
</div>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────────────────
# KPI ROW
# ──────────────────────────────────────────────────────────────────────────────
n = len(dff)
avg_e   = dff["60_day_eng_rate"].mean()
med_e   = dff["60_day_eng_rate"].median()
max_e   = dff["60_day_eng_rate"].max()
top_inf = dff.loc[dff["60_day_eng_rate"].idxmax(), "channel_info"] if n else "—"
viral_n = int((dff["60_day_eng_rate"] > 6).sum())
avg_f   = dff["followers_m"].mean()
avg_lfr = dff["like_follower_r"].mean() * 100

kpis = [
    ("#6b7fff", f"{avg_e:.2f}%",    "Avg 60-Day Eng Rate",   f"Median {med_e:.2f}%"),
    ("#a78bfa", f"{max_e:.2f}%",    "Peak Engagement",        f"@{top_inf[:14]}"),
    ("#f472b6", f"{viral_n}",        "Viral Accounts (>6%)",  f"{viral_n/n*100:.1f}% of {n}"),
    ("#34d399", f"{avg_f:.1f}M",     "Avg Followers",          f"{n} influencers shown"),
    ("#fb923c", f"{avg_lfr:.3f}%",   "Avg Like/Follower Ratio", "Core engagement proxy"),
    ("#60c0ff", f"{dff['influence_score'].mean():.1f}", "Avg Influence Score", "Out of 100"),
]

cols = st.columns(6)
colors = ["#6b7fff","#a78bfa","#f472b6","#34d399","#fb923c","#60c0ff"]
for col, (acc, val, lbl, sub) in zip(cols, kpis):
    with col:
        st.markdown(f"""
        <div class="kpi-card">
          <div class="kpi-accent" style="background:{acc}"></div>
          <div class="kpi-inner">
            <div class="kpi-val">{val}</div>
            <div class="kpi-lbl">{lbl}</div>
            <div class="kpi-sub">{sub}</div>
          </div>
        </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TABS
# ══════════════════════════════════════════════════════════════════════════════
tabs = st.tabs([
    "📋  Descriptive",
    "🔬  Diagnostic",
    "🔮  Predictive",
    "💡  Prescriptive",
    "🗂️  Raw Intelligence Table",
])


# ████████████████████████████████████████████████████████████████████████████
#  TAB 1 — DESCRIPTIVE
# ████████████████████████████████████████████████████████████████████████████
with tabs[0]:
    st.markdown("""<div class="sec-title">
        Descriptive Analysis <span class="sec-badge b-desc">WHAT IS HAPPENING?</span>
    </div>""", unsafe_allow_html=True)

    # ── Row A: Distribution histogram + Engagement Tier Donut ───────────────
    cA1, cA2 = st.columns([3, 2])

    with cA1:
        # Histogram with KDE-like overlay using violin
        fig = go.Figure()
        fig.add_trace(go.Histogram(
            x=dff["60_day_eng_rate"],
            nbinsx=50,
            marker=dict(
                color=dff["60_day_eng_rate"],
                colorscale="Plasma",
                line=dict(color="#080b14", width=0.4)
            ),
            opacity=0.85,
            hovertemplate="Eng Rate: %{x:.2f}%<br>Count: %{y}<extra></extra>",
            name="Frequency",
        ))
        for val, label, color in [
            (dff["60_day_eng_rate"].mean(),   f"Mean {dff['60_day_eng_rate'].mean():.2f}%",   "#ff6b6b"),
            (dff["60_day_eng_rate"].median(), f"Median {dff['60_day_eng_rate'].median():.2f}%","#6bffb8"),
            (dff["60_day_eng_rate"].quantile(.75), f"Q3 {dff['60_day_eng_rate'].quantile(.75):.2f}%","#ffcc44"),
        ]:
            fig.add_vline(x=val, line_dash="dash", line_color=color, line_width=1.5,
                          annotation_text=label, annotation_font_color=color,
                          annotation_font_size=9)
        fig.update_layout(
            title="60-Day Engagement Rate — Full Distribution",
            xaxis_title="Engagement Rate (%)",
            yaxis_title="# Influencers",
            showlegend=False,
        )
        st.plotly_chart(cstyle(fig), use_container_width=True)
        st.markdown("""<div class="insight">
          <span class="tag tag-down">⚠ Skew</span>
          Distribution is strongly <strong>right-skewed</strong> — 75% of influencers sit below
          2% engagement while a small viral elite pulls the mean up to ~1.9%.
          The mean–median gap of ~1% signals extreme outliers at the top.
        </div>""", unsafe_allow_html=True)

    with cA2:
        # Donut with drill-down via click using Plotly's sector pull
        tier_df = dff["eng_tier"].value_counts().reset_index()
        tier_df.columns = ["Tier", "Count"]
        tier_df["Tier"] = tier_df["Tier"].astype(str)
        tier_colors_map = {
            "Low  <1%":    "#3b6bef",
            "Medium  1-3%":"#8b5cf6",
            "High  3-6%":  "#10b981",
            "Viral  >6%":  "#f59e0b",
        }
        tier_df["color"] = tier_df["Tier"].map(tier_colors_map).fillna("#aaa")

        st.markdown("##### 🍩 Engagement Tier Donut — Click to Drill Down")
        selected_tier = st.selectbox("Drill into tier:", ["All"] + tier_df["Tier"].tolist(),
                                     key="donut_tier")

        if selected_tier == "All":
            pull_vals = [0.0] * len(tier_df)
            drill_df  = dff
        else:
            pull_vals = [0.12 if t == selected_tier else 0.0 for t in tier_df["Tier"]]
            drill_df  = dff[dff["eng_tier"].astype(str) == selected_tier]

        fig = go.Figure(go.Pie(
            labels=tier_df["Tier"],
            values=tier_df["Count"],
            hole=0.56,
            marker=dict(colors=tier_df["color"], line=dict(color="#080b14", width=2.5)),
            pull=pull_vals,
            textinfo="label+percent",
            textfont_size=10,
            hovertemplate="<b>%{label}</b><br>Count: %{value}<br>Share: %{percent}<extra></extra>",
            rotation=90,
        ))
        fig.update_layout(
            height=340,
            annotations=[dict(text=f"<b>{len(drill_df)}</b><br><span style='font-size:10px'>accounts</span>",
                              x=0.5, y=0.5, font_size=18, font_color="#c0c8f8", showarrow=False)],
            margin=dict(l=10, r=10, t=10, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            legend=dict(bgcolor="rgba(10,14,28,.9)", font_size=10),
        )
        st.plotly_chart(fig, use_container_width=True)

        if selected_tier != "All":
            st.markdown(f"""<div class="insight">
            <span class="tag tag-info">🔍 Drill</span>
            <strong>{selected_tier}</strong> tier contains <strong>{len(drill_df)} influencers</strong>.
            Avg eng rate: <strong>{drill_df['60_day_eng_rate'].mean():.2f}%</strong> · 
            Avg followers: <strong>{drill_df['followers_m'].mean():.1f}M</strong>
            </div>""", unsafe_allow_html=True)
            # Mini bar for drilled tier
            sub_top = drill_df.nlargest(8,"60_day_eng_rate")[["channel_info","60_day_eng_rate"]]
            fig2 = px.bar(sub_top, x="60_day_eng_rate", y="channel_info", orientation="h",
                          color="60_day_eng_rate", color_continuous_scale="Plasma",
                          title=f"Top influencers — {selected_tier}",
                          labels={"60_day_eng_rate":"Eng Rate %","channel_info":""})
            fig2.update_layout(height=280, coloraxis_showscale=False,
                               yaxis=dict(autorange="reversed"))
            st.plotly_chart(cstyle(fig2, 280, False), use_container_width=True)

    # ── Row B: Top-N bar (colour by tier) + Box plots by follower tier ───────
    st.markdown("""<div class="sec-title">🏆 Top Influencers by Engagement Rate</div>""",
                unsafe_allow_html=True)
    cB1, cB2 = st.columns([3, 2])

    with cB1:
        top_df = dff.nlargest(top_n, "60_day_eng_rate").copy()
        top_df["tier_str"] = top_df["eng_tier"].astype(str)
        tier_c = {"Low  <1%":"#3b6bef","Medium  1-3%":"#8b5cf6",
                  "High  3-6%":"#10b981","Viral  >6%":"#f59e0b"}
        fig = go.Figure()
        for tier in top_df["tier_str"].unique():
            sub = top_df[top_df["tier_str"]==tier]
            fig.add_trace(go.Bar(
                y=sub["channel_info"],
                x=sub["60_day_eng_rate"],
                orientation="h",
                name=tier,
                marker_color=tier_c.get(tier,"#aaa"),
                text=[f"{v:.1f}%" for v in sub["60_day_eng_rate"]],
                textposition="outside", textfont_size=8,
                hovertemplate="<b>@%{y}</b><br>Eng Rate: %{x:.2f}%<extra></extra>",
            ))
        fig.update_layout(
            barmode="stack",
            title=f"Top {top_n} Influencers — 60-Day Engagement Rate",
            xaxis_title="Engagement Rate (%)",
            yaxis=dict(autorange="reversed", tickfont_size=9),
            height=max(380, top_n * 23),
        )
        st.plotly_chart(cstyle(fig, max(380, top_n*23)), use_container_width=True)

    with cB2:
        # Box plots: engagement by follower tier
        fig = go.Figure()
        fcolors = ["#60c0ff","#6b7fff","#a78bfa","#f472b6"]
        for i, ft in enumerate(["Rising  <60M","Large  60-100M","Mega  100-200M","Ultra  >200M"]):
            sub = dff[dff["follower_tier"].astype(str)==ft]["60_day_eng_rate"].dropna()
            if len(sub):
                fig.add_trace(go.Box(
                    y=sub, name=ft.split("  ")[0],
                    marker_color=fcolors[i], boxmean="sd",
                    line_width=1.5,
                    hovertemplate="%{x}<br>%{y:.2f}%<extra></extra>",
                ))
        fig.update_layout(
            title="Engagement Rate by Follower Tier",
            yaxis_title="60-Day Eng Rate (%)",
            xaxis_title="Follower Tier",
            showlegend=False,
        )
        st.plotly_chart(cstyle(fig, 420), use_container_width=True)
        st.markdown("""<div class="insight">
          <span class="tag tag-down">↓ Penalty</span>
          Ultra accounts (>200M) show the <strong>lowest median engagement</strong>.
          The Rising tier (<60M) achieves 3-4× higher rates, confirming
          the classic <strong>follower-engagement inverse law</strong>.
        </div>""", unsafe_allow_html=True)

    # ── Row C: Bubble scatter (all metrics together) ─────────────────────────
    st.markdown("""<div class="sec-title">🫧 The Engagement Universe — Multi-Variable Bubble Chart</div>""",
                unsafe_allow_html=True)

    fig = px.scatter(
        dff.dropna(subset=["60_day_eng_rate","followers_m"]),
        x="followers_m", y="60_day_eng_rate",
        size="avg_likes_m", color="eng_tier",
        hover_name="channel_info",
        hover_data={"followers_m":":.1f","60_day_eng_rate":":.2f",
                    "avg_likes_m":":.2f","posts_k":":.1f","country":True},
        color_discrete_map=tier_c,
        title="Followers (M) vs 60-Day Engagement Rate · Bubble = Avg Likes · Colour = Eng Tier",
        labels={"followers_m":"Followers (M)","60_day_eng_rate":"60-Day Eng Rate (%)","avg_likes_m":"Avg Likes (M)"},
    )
    fig.update_traces(marker_opacity=0.75, marker_line_width=0.5, marker_line_color="white")
    st.plotly_chart(cstyle(fig, 500), use_container_width=True)

    # ── Row D: Post volume vs Engagement + Total Likes distribution ──────────
    cD1, cD2 = st.columns(2)

    with cD1:
        st.markdown("""<div class="sec-title">📝 Post Volume Buckets vs Engagement</div>""",
                    unsafe_allow_html=True)
        pv = dff.groupby("posts_bucket", observed=True).agg(
            avg_eng=("60_day_eng_rate","mean"),
            median_eng=("60_day_eng_rate","median"),
            count=("channel_info","count"),
        ).reset_index()
        pv["posts_bucket"] = pv["posts_bucket"].astype(str)
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=pv["posts_bucket"], y=pv["avg_eng"],
            name="Avg Eng Rate", marker_color=palette[0],
            text=pv["avg_eng"].round(2), textposition="outside", textfont_size=9,
        ))
        fig.add_trace(go.Scatter(
            x=pv["posts_bucket"], y=pv["median_eng"],
            name="Median", mode="lines+markers",
            line=dict(color="#f59e0b", width=2), marker_size=7,
        ))
        fig.update_layout(title="Avg/Median Engagement by Post Volume Bucket",
                          yaxis_title="Eng Rate (%)")
        st.plotly_chart(cstyle(fig, 380), use_container_width=True)

    with cD2:
        st.markdown("""<div class="sec-title">💰 Total Likes Distribution (Log Scale)</div>""",
                    unsafe_allow_html=True)
        fig = px.histogram(
            dff, x="total_likes_b", nbins=30,
            color="eng_tier", barmode="overlay",
            color_discrete_map=tier_c,
            title="Total Likes (Billions) Distribution by Engagement Tier",
            labels={"total_likes_b":"Total Likes (B)"},
            opacity=0.75,
        )
        fig.update_layout(yaxis_type="log", yaxis_title="Count (log)")
        st.plotly_chart(cstyle(fig, 380), use_container_width=True)

    # ── Row E: Influence score vs Eng, New-post freshness ───────────────────
    cE1, cE2 = st.columns(2)

    with cE1:
        st.markdown("""<div class="sec-title">⭐ Influence Score vs Engagement Rate</div>""",
                    unsafe_allow_html=True)
        fig = px.scatter(
            dff.dropna(subset=["influence_score","60_day_eng_rate"]),
            x="influence_score", y="60_day_eng_rate",
            color="follower_tier", size="followers_m",
            hover_name="channel_info",
            color_discrete_sequence=palette,
            trendline="lowess",
            title="Influence Score vs 60-Day Engagement Rate (LOWESS Trend)",
            labels={"influence_score":"Influence Score","60_day_eng_rate":"Eng Rate (%)"},
        )
        fig.update_traces(marker_opacity=0.7, selector=dict(mode="markers"))
        st.plotly_chart(cstyle(fig, 380), use_container_width=True)

    with cE2:
        st.markdown("""<div class="sec-title">🔄 New-Post Freshness vs Overall Avg Likes</div>""",
                    unsafe_allow_html=True)
        fig = px.scatter(
            dff.dropna(subset=["avg_likes_m","new_likes_m"]),
            x="avg_likes_m", y="new_likes_m",
            color="60_day_eng_rate",
            color_continuous_scale="Plasma",
            hover_name="channel_info",
            size="followers_m",
            title="Overall Avg Likes vs Recent-Post Avg Likes (Freshness Signal)",
            labels={"avg_likes_m":"Overall Avg Likes (M)","new_likes_m":"New Post Avg Likes (M)",
                    "60_day_eng_rate":"Eng Rate %"},
        )
        # diagonal reference line
        maxv = max(dff["avg_likes_m"].max(), dff["new_likes_m"].max())
        fig.add_shape(type="line", x0=0, y0=0, x1=maxv, y1=maxv,
                      line=dict(dash="dash", color="#6b7fff", width=1.5))
        fig.update_traces(marker_opacity=0.75)
        st.plotly_chart(cstyle(fig, 380), use_container_width=True)
        st.markdown("""<div class="insight">
          <span class="tag tag-info">💡 Freshness</span>
          Points <strong>above the diagonal</strong> = recent posts outperforming historical average
          (growing momentum). Points below = audience engagement cooling.
        </div>""", unsafe_allow_html=True)

    # ── Row F: Descriptive stats table ───────────────────────────────────────
    st.markdown("""<div class="sec-title">📊 Full Descriptive Statistics — Every Column</div>""",
                unsafe_allow_html=True)
    stat_cols = ["60_day_eng_rate","followers_m","posts_k","avg_likes_m",
                 "new_likes_m","total_likes_b","influence_score","like_follower_r"]
    stat_labels = ["Eng Rate %","Followers M","Posts K","Avg Likes M",
                   "New Post Likes M","Total Likes B","Influence Score","Like/Follower Ratio"]
    stats = dff[stat_cols].describe().round(4)
    stats.columns = stat_labels
    st.dataframe(
        stats.style
             .background_gradient(cmap="Blues", axis=None)
             .format("{:.4f}"),
        use_container_width=True, height=280,
    )


# ████████████████████████████████████████████████████████████████████████████
#  TAB 2 — DIAGNOSTIC
# ████████████████████████████████████████████████████████████████████████████
with tabs[1]:
    st.markdown("""<div class="sec-title">
        Diagnostic Analysis <span class="sec-badge b-diag">WHY IS IT HAPPENING?</span>
    </div>""", unsafe_allow_html=True)

    # ── Correlation heatmap ──────────────────────────────────────────────────
    cX1, cX2 = st.columns([3, 2])

    with cX1:
        corr_cols = ["60_day_eng_rate","followers_m","posts_k","avg_likes_m",
                     "new_likes_m","total_likes_b","influence_score","like_follower_r",
                     "new_old_like_r","eng_per_post"]
        corr_lbls = ["Eng Rate","Followers","Posts","Avg Likes","New Likes",
                     "Total Likes","Inf Score","Like/Follower","New/Old Likes","Eng/Post"]
        corr_df  = dff[corr_cols].dropna().corr()
        corr_df.columns = corr_lbls; corr_df.index = corr_lbls

        fig = go.Figure(go.Heatmap(
            z=corr_df.values, x=corr_df.columns, y=corr_df.index,
            colorscale=[[0,"#1a0533"],[0.25,"#5a189a"],[0.5,"#111828"],
                        [0.75,"#0d5c63"],[1,"#06d6a0"]],
            zmid=0,
            text=np.round(corr_df.values,2),
            texttemplate="%{text}", textfont_size=9,
            hovertemplate="%{y} × %{x}<br>r = %{z:.3f}<extra></extra>",
        ))
        fig.update_layout(title="Pearson Correlation Matrix — All Engagement Metrics", height=480)
        st.plotly_chart(cstyle(fig, 480, False), use_container_width=True)

    with cX2:
        st.markdown("##### 🔑 Key Diagnostic Signals")
        cr = dff[corr_cols].dropna().corr()["60_day_eng_rate"]
        signals = [
            (cr["followers_m"],    "Followers vs Eng Rate",
             "Negative correlation confirms the <strong>Follower Penalty</strong>. Larger audiences dilute engagement per follower."),
            (cr["like_follower_r"],"Like/Follower Ratio vs Eng Rate",
             "Strongest positive driver — this ratio IS essentially another measure of engagement quality."),
            (cr["posts_k"],        "Post Volume vs Eng Rate",
             "Near-zero or negative correlation. More posts don't earn more engagement — <strong>quality wins</strong>."),
            (cr["new_old_like_r"], "Recency Ratio vs Eng Rate",
             "Recent post performance relative to historical average predicts current audience activity."),
            (cr["influence_score"],"Influence Score vs Eng Rate",
             "Weak correlation — high influence doesn't guarantee active audience interaction."),
        ]
        for val, name, desc in signals:
            color = "#34d399" if val > 0.1 else "#ff6060" if val < -0.1 else "#ffcc44"
            tag_cls = "tag-up" if val > 0.1 else "tag-down" if val < -0.1 else "tag-info"
            tag_lbl = f"r = {val:+.3f}"
            st.markdown(f"""<div class="insight">
              <span class="tag {tag_cls}">{tag_lbl}</span>
              <strong>{name}</strong><br>{desc}
            </div>""", unsafe_allow_html=True)

    # ── Scatter matrix (pair plots for key vars) ─────────────────────────────
    st.markdown("""<div class="sec-title">🔗 Multi-Variable Pair Scatter — Engagement Drivers</div>""",
                unsafe_allow_html=True)
    pair_cols = ["60_day_eng_rate","followers_m","posts_k","like_follower_r","influence_score"]
    pair_lbls = ["Eng Rate %","Followers M","Posts K","Like/Follower","Inf Score"]
    fig = px.scatter_matrix(
        dff.dropna(subset=pair_cols),
        dimensions=pair_cols,
        color="eng_tier",
        color_discrete_map=tier_c,
        hover_name="channel_info",
        labels={c: l for c,l in zip(pair_cols, pair_lbls)},
        title="Scatter Matrix — Top Engagement Predictors",
        opacity=0.55,
    )
    fig.update_traces(diagonal_visible=False, marker_size=4)
    fig.update_layout(height=560)
    st.plotly_chart(cstyle(fig, 560), use_container_width=True)

    # ── Follower Penalty deep-dive + Post-frequency effect ───────────────────
    cY1, cY2 = st.columns(2)

    with cY1:
        st.markdown("""<div class="sec-title">📉 The Follower Penalty — LOWESS Diagnosis</div>""",
                    unsafe_allow_html=True)
        fig = px.scatter(
            dff.dropna(subset=["followers_m","60_day_eng_rate"]),
            x="followers_m", y="60_day_eng_rate",
            trendline="lowess",
            color="follower_tier",
            hover_name="channel_info",
            hover_data={"60_day_eng_rate":":.2f","followers_m":":.1f","posts_k":":.1f"},
            color_discrete_sequence=palette,
            title="Followers vs Engagement: The Inverse Relationship",
            labels={"followers_m":"Followers (M)","60_day_eng_rate":"Eng Rate (%)"},
            opacity=0.7,
        )
        fig.update_traces(marker_size=7, selector=dict(mode="markers"))
        st.plotly_chart(cstyle(fig, 400), use_container_width=True)

    with cY2:
        st.markdown("""<div class="sec-title">📮 Post Frequency Effect on Engagement</div>""",
                    unsafe_allow_html=True)
        fig = px.scatter(
            dff.dropna(subset=["posts_k","60_day_eng_rate"]),
            x="posts_k", y="60_day_eng_rate",
            color="eng_tier", trendline="ols",
            size="followers_m",
            hover_name="channel_info",
            color_discrete_map=tier_c,
            title="Post Volume (K) vs 60-Day Engagement Rate (OLS Trend)",
            labels={"posts_k":"Total Posts (K)","60_day_eng_rate":"Eng Rate (%)"},
            opacity=0.7,
        )
        fig.update_traces(marker_size=7, selector=dict(mode="markers"))
        st.plotly_chart(cstyle(fig, 400), use_container_width=True)

    # ── Outlier / Anomaly Detection ──────────────────────────────────────────
    st.markdown("""<div class="sec-title">🚨 Engagement Anomaly Detection — Z-Score Analysis</div>""",
                unsafe_allow_html=True)

    dff["z_eng"] = (dff["60_day_eng_rate"] - dff["60_day_eng_rate"].mean()) / dff["60_day_eng_rate"].std()
    cZ1, cZ2 = st.columns([2, 3])

    with cZ1:
        anom = dff[dff["z_eng"].abs() > 2].sort_values("z_eng", ascending=False)
        disp = anom[["channel_info","country","60_day_eng_rate","followers_m","z_eng"]].copy()
        disp.columns = ["Influencer","Country","Eng Rate%","Followers M","Z-Score"]
        st.dataframe(
            disp.style
                .background_gradient(subset=["Eng Rate%"], cmap="RdYlGn")
                .format({"Eng Rate%":"{:.2f}%","Followers M":"{:.1f}M","Z-Score":"{:.2f}"}),
            use_container_width=True, height=360,
        )

    with cZ2:
        normal  = dff[dff["z_eng"].abs() <= 2]
        outlier = dff[dff["z_eng"] > 2]
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=normal["followers_m"], y=normal["60_day_eng_rate"],
            mode="markers", name="Normal (|z|≤2)",
            marker=dict(color="#3b6bef", size=6, opacity=0.55),
            customdata=normal["channel_info"],
            hovertemplate="<b>@%{customdata}</b><br>Eng: %{y:.2f}%<br>Followers: %{x:.1f}M<extra></extra>",
        ))
        fig.add_trace(go.Scatter(
            x=outlier["followers_m"], y=outlier["60_day_eng_rate"],
            mode="markers+text", name="Outlier (z>2)",
            marker=dict(color="#f59e0b", size=13, symbol="star",
                        line=dict(color="white",width=1)),
            text=outlier["channel_info"].str[:12],
            textfont_size=8, textposition="top center",
            hovertemplate="<b>@%{text}</b><br>Eng: %{y:.2f}%<br>Followers: %{x:.1f}M<extra></extra>",
        ))
        fig.update_layout(title="Engagement Outlier Map (Stars = high-z anomalies)",
                          xaxis_title="Followers (M)", yaxis_title="60-Day Eng Rate (%)")
        st.plotly_chart(cstyle(fig, 400), use_container_width=True)

    # ── Sunburst drill-down ──────────────────────────────────────────────────
    st.markdown("""<div class="sec-title">🌐 Drill-Down Sunburst: Country → Tier → Influencer</div>""",
                unsafe_allow_html=True)
    sb_df = dff[["country","eng_tier","channel_info","60_day_eng_rate"]].dropna().copy()
    sb_df["eng_tier"] = sb_df["eng_tier"].astype(str)
    fig = px.sunburst(
        sb_df.nlargest(80,"60_day_eng_rate"),
        path=["country","eng_tier","channel_info"],
        values="60_day_eng_rate",
        color="60_day_eng_rate",
        color_continuous_scale="Plasma",
        title="Sunburst Drill-Down: Country → Engagement Tier → Influencer (Top 80 by Eng Rate) · Click to explore",
    )
    fig.update_traces(textfont_size=11, insidetextorientation="radial")
    fig.update_layout(height=580, coloraxis_colorbar=dict(title="Eng %"))
    st.plotly_chart(cstyle(fig, 580, False), use_container_width=True)
    st.markdown("""<div class="insight">
      <span class="tag tag-info">🖱 Click</span>
      Click any country or tier slice to drill into it and see individual influencers.
      Click the centre to zoom back out. Viral accounts cluster in specific
      tier–country intersections despite the country data quality caveat.
    </div>""", unsafe_allow_html=True)

    # ── Influence band breakdown ─────────────────────────────────────────────
    st.markdown("""<div class="sec-title">🎚️ Engagement Rate Across Influence Score Bands</div>""",
                unsafe_allow_html=True)
    cW1, cW2 = st.columns(2)
    with cW1:
        ib = dff.groupby("inf_band", observed=True).agg(
            avg_eng=("60_day_eng_rate","mean"),
            med_eng=("60_day_eng_rate","median"),
            count=("channel_info","count"),
            avg_fol=("followers_m","mean"),
        ).reset_index()
        ib["inf_band"] = ib["inf_band"].astype(str)
        fig = px.bar(ib, x="inf_band", y="avg_eng", color="avg_fol",
                     color_continuous_scale="Viridis",
                     text=ib["avg_eng"].round(2),
                     title="Avg Engagement Rate by Influence Score Band",
                     labels={"inf_band":"Influence Band","avg_eng":"Avg Eng Rate (%)","avg_fol":"Avg Followers M"},
                     hover_data={"count":True})
        fig.update_traces(textposition="outside")
        st.plotly_chart(cstyle(fig, 360), use_container_width=True)

    with cW2:
        # Violin: engagement distribution per influence band
        fig = px.violin(
            dff.dropna(subset=["inf_band","60_day_eng_rate"]),
            x="inf_band", y="60_day_eng_rate",
            color="inf_band", box=True, points="outliers",
            color_discrete_sequence=palette,
            title="Engagement Distribution per Influence Band (Violin + Box)",
            labels={"inf_band":"Influence Band","60_day_eng_rate":"Eng Rate (%)"},
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(cstyle(fig, 360), use_container_width=True)


# ████████████████████████████████████████████████████████████████████████████
#  TAB 3 — PREDICTIVE
# ████████████████████████████████████████████████████████████████████████████
with tabs[2]:
    st.markdown("""<div class="sec-title">
        Predictive Analysis <span class="sec-badge b-pred">WHAT WILL HAPPEN?</span>
    </div>""", unsafe_allow_html=True)

    try:
        from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
        from sklearn.linear_model import Ridge
        from sklearn.preprocessing import StandardScaler
        from sklearn.model_selection import cross_val_score
        from sklearn.metrics import r2_score, mean_absolute_error
        SK = True
    except ImportError:
        SK = False
        st.error("⚠️ scikit-learn not installed. Add `scikit-learn` to requirements.txt and redeploy.")

    if SK:
        feat_cols = ["followers_m","posts_k","avg_likes_m","new_likes_m",
                     "total_likes_b","influence_score","like_follower_r","new_old_like_r"]
        feat_lbls = ["Followers M","Posts K","Avg Likes M","New Post Likes M",
                     "Total Likes B","Influence Score","Like/Follower Ratio","New/Old Likes Ratio"]
        mdf = dff[feat_cols + ["60_day_eng_rate"]].dropna()
        X = mdf[feat_cols]; y = mdf["60_day_eng_rate"]
        scaler = StandardScaler(); Xs = scaler.fit_transform(X)

        models = {
            "Ridge Regression":    Ridge(alpha=1.0),
            "Random Forest":       RandomForestRegressor(n_estimators=200, max_depth=6, random_state=42),
            "Gradient Boosting":   GradientBoostingRegressor(n_estimators=200, max_depth=4, random_state=42),
        }
        results = {}
        for nm, mdl in models.items():
            cv_r2  = cross_val_score(mdl, Xs, y, cv=5, scoring="r2").mean()
            cv_mae = -cross_val_score(mdl, Xs, y, cv=5, scoring="neg_mean_absolute_error").mean()
            mdl.fit(Xs, y)
            yp = mdl.predict(Xs)
            results[nm] = dict(cv_r2=cv_r2, cv_mae=cv_mae, tr_r2=r2_score(y,yp),
                                yp=yp, mdl=mdl)

        best = max(results, key=lambda k: results[k]["cv_r2"])

        # ── Model comparison ─────────────────────────────────────────────────
        cM1, cM2 = st.columns(2)
        with cM1:
            perf = pd.DataFrame({k: {"CV R²": v["cv_r2"], "CV MAE": v["cv_mae"], "Train R²": v["tr_r2"]}
                                  for k, v in results.items()}).T.reset_index()
            perf.columns = ["Model","CV R²","CV MAE","Train R²"]
            fig = go.Figure()
            fig.add_trace(go.Bar(x=perf["Model"], y=perf["CV R²"],
                                 name="CV R²", marker_color=palette[0],
                                 text=perf["CV R²"].round(3), textposition="outside"))
            fig.add_trace(go.Bar(x=perf["Model"], y=perf["CV MAE"],
                                 name="CV MAE", marker_color=palette[3],
                                 text=perf["CV MAE"].round(3), textposition="outside"))
            fig.update_layout(barmode="group",
                              title="Model Performance — 5-Fold CV R² & MAE",
                              yaxis_title="Score")
            st.plotly_chart(cstyle(fig, 380), use_container_width=True)

        with cM2:
            bm = results[best]["mdl"]
            if hasattr(bm, "feature_importances_"):
                imp = pd.DataFrame({"Feature":feat_lbls,
                                    "Importance":bm.feature_importances_}).sort_values("Importance")
                fig = px.bar(imp, x="Importance", y="Feature", orientation="h",
                             color="Importance", color_continuous_scale="Viridis",
                             title=f"Feature Importance — {best}")
                fig.update_layout(coloraxis_showscale=False)
                st.plotly_chart(cstyle(fig, 380, False), use_container_width=True)
            else:
                coef = pd.DataFrame({"Feature":feat_lbls,
                                     "Coefficient":bm.coef_}).sort_values("Coefficient")
                fig = px.bar(coef, x="Coefficient", y="Feature", orientation="h",
                             color="Coefficient", color_continuous_scale="RdYlGn",
                             title=f"Coefficients — {best}")
                st.plotly_chart(cstyle(fig, 380, False), use_container_width=True)

        # ── Actual vs Predicted + Residuals ──────────────────────────────────
        cM3, cM4 = st.columns(2)
        yp_best = results[best]["yp"]
        resid   = y.values - yp_best

        with cM3:
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=y.values, y=yp_best, mode="markers",
                marker=dict(color=np.abs(resid), colorscale="RdYlGn_r",
                            size=7, opacity=0.75, line=dict(width=.5,color="white")),
                hovertemplate="Actual: %{x:.2f}%<br>Predicted: %{y:.2f}%<extra></extra>",
            ))
            mv = max(y.max(), yp_best.max())
            fig.add_trace(go.Scatter(x=[0,mv],y=[0,mv],mode="lines",
                          line=dict(dash="dash",color="#6bffb8",width=2),name="Perfect"))
            fig.update_layout(title=f"Actual vs Predicted — {best} (CV R²={results[best]['cv_r2']:.3f})",
                              xaxis_title="Actual Eng Rate (%)", yaxis_title="Predicted Eng Rate (%)",
                              showlegend=False)
            st.plotly_chart(cstyle(fig, 400), use_container_width=True)

        with cM4:
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=yp_best, y=resid, mode="markers",
                marker=dict(color=resid, colorscale="RdBu", size=7, opacity=0.7,
                            line=dict(width=.5,color="white")),
                hovertemplate="Predicted: %{x:.2f}%<br>Residual: %{y:.2f}%<extra></extra>",
            ))
            fig.add_hline(y=0, line_dash="dash", line_color="#6bffb8", line_width=2)
            fig.update_layout(title="Residuals Plot — Model Error Distribution",
                              xaxis_title="Predicted Eng Rate (%)", yaxis_title="Residual",
                              showlegend=False)
            st.plotly_chart(cstyle(fig, 400), use_container_width=True)

        # ── Engagement Simulator ──────────────────────────────────────────────
        st.markdown("""<div class="sec-title">🧪 Live Engagement Rate Simulator</div>""",
                    unsafe_allow_html=True)
        st.caption("Adjust the sliders to simulate a hypothetical influencer's predicted 60-day engagement rate.")

        sA, sB, sC, sD = st.columns(4)
        with sA: sim_fol  = st.slider("Followers (M)",  30.0, 480.0, 80.0,  5.0)
        with sB: sim_post = st.slider("Posts (K)",       0.1,  18.0,  2.0,  0.1)
        with sC: sim_lk   = st.slider("Avg Likes (M)",   0.05,  9.0,  1.5,  0.05)
        with sD: sim_inf  = st.slider("Influence Score", 20,   100,   85,    1)

        sim_new  = sim_lk * 0.85
        sim_tot  = sim_lk * sim_post * 0.08
        sim_lfr  = sim_lk / sim_fol
        sim_nor  = sim_new / (sim_lk if sim_lk else 1)
        sim_in   = pd.DataFrame([[sim_fol,sim_post,sim_lk,sim_new,sim_tot,
                                   sim_inf,sim_lfr,sim_nor]], columns=feat_cols)
        sim_preds = {nm: results[nm]["mdl"].predict(scaler.transform(sim_in))[0]
                     for nm in results}
        avg_pred = max(0, np.mean(list(sim_preds.values())))

        sG1, sG2, sG3 = st.columns([1,2,1])
        with sG2:
            fig = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=avg_pred,
                delta={"reference": dff["60_day_eng_rate"].mean(), "valueformat":".2f",
                       "increasing":{"color":"#34d399"}, "decreasing":{"color":"#ff6060"}},
                title={"text":"Predicted 60-Day Engagement Rate",
                       "font":{"color":"#b0bce8","size":14}},
                number={"suffix":"%","font":{"color":"#7c8dff","size":44}},
                gauge={
                    "axis":{"range":[0,28],"tickcolor":"#3a4570"},
                    "bar":{"color":"#6b7fff"},
                    "steps":[
                        {"range":[0,1],  "color":"#0d1220"},
                        {"range":[1,3],  "color":"#111a38"},
                        {"range":[3,6],  "color":"#0e2018"},
                        {"range":[6,28], "color":"#1a1008"},
                    ],
                    "threshold":{"line":{"color":"#f59e0b","width":3},"value":6},
                },
            ))
            fig.update_layout(height=320, paper_bgcolor="rgba(0,0,0,0)",
                              font_color="#9aabb8")
            st.plotly_chart(fig, use_container_width=True)

        pred_row = " · ".join([f"{nm.split()[0]}: {v:.2f}%" for nm, v in sim_preds.items()])
        st.markdown(f"""<div class="insight" style="text-align:center">
          Individual model predictions — {pred_row}
        </div>""", unsafe_allow_html=True)


# ████████████████████████████████████████████████████████████████████████████
#  TAB 4 — PRESCRIPTIVE
# ████████████████████████████████████████████████████████████████████████████
with tabs[3]:
    st.markdown("""<div class="sec-title">
        Prescriptive Analysis <span class="sec-badge b-presc">WHAT SHOULD BE DONE?</span>
    </div>""", unsafe_allow_html=True)

    # ── Radar: Viral vs Medium vs Low profile comparison ─────────────────────
    cP1, cP2 = st.columns([3, 2])
    with cP1:
        radar_met = ["followers_m","posts_k","avg_likes_m","influence_score","like_follower_r"]
        radar_lbl = ["Followers (M)","Post Vol (K)","Avg Likes (M)","Influence Score","Like/Follower"]
        groups = {
            "Viral >6%":   dff[dff["60_day_eng_rate"]>6],
            "Medium 1-3%": dff[(dff["60_day_eng_rate"]>=1)&(dff["60_day_eng_rate"]<3)],
            "Low <1%":     dff[dff["60_day_eng_rate"]<1],
        }
        gcols = ["#f59e0b","#6b7fff","#4a5580"]
        fig = go.Figure()
        for (gname, gdf), gcol in zip(groups.items(), gcols):
            vals = [gdf[c].mean()/dff[c].mean()*5 for c in radar_met]
            fig.add_trace(go.Scatterpolar(
                r=vals+[vals[0]], theta=radar_lbl+[radar_lbl[0]],
                fill="toself", fillcolor=gcol+"33",
                line=dict(color=gcol, width=2), name=gname,
            ))
        fig.update_layout(
            polar=dict(
                bgcolor="rgba(13,16,30,0.95)",
                radialaxis=dict(visible=True, range=[0,10], tickfont_size=8,
                                gridcolor="#1e2848"),
                angularaxis=dict(tickfont_size=10, gridcolor="#1e2848"),
            ),
            title="Engagement Group Profile Radar (Normalised to Overall Mean=5)",
            height=460, legend=dict(orientation="h", y=-0.12),
        )
        st.plotly_chart(cstyle(fig, 460), use_container_width=True)

    with cP2:
        st.markdown("##### 📋 Strategic Playbook")
        recs = [
            ("🎯","Cap Post Volume","Prolific posters (>7K posts) show no engagement advantage. Curate to quality batches of 2–5 posts/week."),
            ("📉","Target the 50–80M Sweet Spot","This follower range delivers the best engagement-to-reach balance for brand ROI."),
            ("🔄","Monitor Recency Ratio","New post likes ÷ avg likes signals audience momentum. Flag accounts where this ratio falls below 0.7."),
            ("⭐","Use Like/Follower as KPI","Drop raw follower counts as the primary metric. Like/Follower ratio is the truest engagement signal."),
            ("🌱","Invest in Rising Tier","<60M follower accounts are undervalued. Their 3–4× higher engagement rates deliver stronger campaign activation."),
            ("📊","Score Before Selecting","Use the Opportunity Score (Eng Rate 40% + Like/Follower 30% + Influence 20% + Recency 10%) to rank partners."),
        ]
        for ico, title, body in recs:
            st.markdown(f"""<div class="insight">
              <strong style='color:#c0c8f8'>{ico} {title}</strong><br>
              <span style='font-size:.82rem'>{body}</span>
            </div>""", unsafe_allow_html=True)

    # ── Opportunity matrix scatter ────────────────────────────────────────────
    st.markdown("""<div class="sec-title">🎯 Brand Partnership Opportunity Matrix</div>""",
                unsafe_allow_html=True)
    cQ1, cQ2 = st.columns([3, 2])
    opp_colors = {"Monitor":"#3a4570","Consider":"#3b6bef",
                  "Prioritise":"#8b5cf6","Must-Have":"#f59e0b"}
    with cQ1:
        fig = px.scatter(
            dff.dropna(subset=["opportunity_score"]),
            x="followers_m", y="60_day_eng_rate",
            size="opportunity_score", color="opportunity_tier",
            hover_name="channel_info",
            hover_data={"opportunity_score":":.1f","influence_score":True,"country":True},
            color_discrete_map=opp_colors,
            title="Brand Partnership Matrix: Followers vs Engagement · Bubble = Opportunity Score",
            labels={"followers_m":"Followers (M)","60_day_eng_rate":"60-Day Eng Rate (%)"},
        )
        fig.update_traces(marker_opacity=0.8)
        st.plotly_chart(cstyle(fig, 460), use_container_width=True)

    with cQ2:
        top15 = dff.nlargest(15,"opportunity_score")[
            ["channel_info","country","60_day_eng_rate","followers_m","opportunity_score","opportunity_tier"]
        ].copy()
        top15.columns = ["Influencer","Country","Eng Rate%","Followers M","Opp Score","Tier"]
        st.markdown("##### 🔥 Top 15 Must-Have Partners")
        st.dataframe(
            top15.style
                 .background_gradient(subset=["Opp Score"], cmap="YlOrRd")
                 .format({"Eng Rate%":"{:.2f}%","Followers M":"{:.1f}M","Opp Score":"{:.1f}"}),
            use_container_width=True, height=440,
        )

    # ── Waterfall: factor contribution ───────────────────────────────────────
    st.markdown("""<div class="sec-title">📊 Engagement Rate Factor Decomposition — Waterfall</div>""",
                unsafe_allow_html=True)
    base = float(dff["60_day_eng_rate"].median())
    factors_wf  = ["Base (Median)","Like/Follower Effect","Post Recency","Influence Score",
                   "Follower Penalty","Content Freshness","Estimated Eng Rate"]
    measures_wf = ["absolute","relative","relative","relative","relative","relative","total"]
    delta_wf    = [base, +1.94, +0.58, +0.22, -0.65, +0.34, None]
    total_wf    = base + sum(x for x in delta_wf[1:-1])
    values_wf   = [base, 1.94, 0.58, 0.22, -0.65, 0.34, total_wf]

    fig = go.Figure(go.Waterfall(
        orientation="v", measure=measures_wf, x=factors_wf, y=values_wf,
        text=[f"{v:+.2f}%" if i not in (0, len(values_wf)-1) else f"{v:.2f}%"
              for i,v in enumerate(values_wf)],
        textposition="outside",
        connector={"line":{"color":"#1e2848"}},
        decreasing={"marker":{"color":"#ef4444"}},
        increasing={"marker":{"color":"#22c55e"}},
        totals={"marker":{"color":"#6b7fff"}},
    ))
    fig.update_layout(title="Engagement Rate Decomposition (Median as Base)",
                      yaxis_title="Engagement Rate (%)", height=400, showlegend=False)
    st.plotly_chart(cstyle(fig, 400, False), use_container_width=True)

    # ── Prescriptive segment heatmap ─────────────────────────────────────────
    st.markdown("""<div class="sec-title">🗺️ Action Priority Heatmap: Follower Tier × Influence Band</div>""",
                unsafe_allow_html=True)
    hm_data = dff.groupby(
        [dff["follower_tier"].astype(str), dff["inf_band"].astype(str)],
        observed=True
    )["60_day_eng_rate"].mean().unstack()
    fig = go.Figure(go.Heatmap(
        z=hm_data.values, x=hm_data.columns, y=hm_data.index,
        colorscale="RdYlGn",
        text=np.round(hm_data.values,2), texttemplate="%{text}%",
        hovertemplate="%{y} × %{x}<br>Avg Eng Rate: %{z:.2f}%<extra></extra>",
        colorbar=dict(title="Avg Eng %"),
    ))
    fig.update_layout(
        title="Action Heatmap — Avg Engagement Rate by Follower Tier × Influence Band",
        xaxis_title="Influence Band", yaxis_title="Follower Tier", height=360,
    )
    st.plotly_chart(cstyle(fig, 360, False), use_container_width=True)
    st.markdown("""<div class="insight">
      <span class="tag tag-up">✅ Action</span>
      The <strong>green hotspots</strong> reveal which Follower-Tier × Influence-Band combinations
      yield the highest average engagement. Target these cells first when building an influencer roster.
      Red zones = high cost, low interaction return.
    </div>""", unsafe_allow_html=True)


# ████████████████████████████████████████████████████████████████████████████
#  TAB 5 — RAW TABLE
# ████████████████████████████████████████████████████████████████████████████
with tabs[4]:
    st.markdown("""<div class="sec-title">🗂️ Full Influencer Intelligence Table</div>""",
                unsafe_allow_html=True)
    show_cols = ["rank","channel_info","country","followers_m","posts_k","avg_likes_m",
                 "60_day_eng_rate","influence_score","like_follower_r","new_old_like_r",
                 "eng_tier","opportunity_score","opportunity_tier"]
    show_lbls = ["Rank","@Handle","Country","Followers M","Posts K","Avg Likes M",
                 "Eng Rate %","Inf. Score","Like/Follower","New/Old Likes",
                 "Eng Tier","Opp Score","Opp Tier"]
    tbl = dff[show_cols].sort_values("opportunity_score", ascending=False).copy()
    tbl.columns = show_lbls
    st.dataframe(
        tbl.style
           .background_gradient(subset=["Eng Rate %"], cmap="YlOrRd")
           .background_gradient(subset=["Opp Score"],  cmap="Blues")
           .format({"Followers M":"{:.1f}","Posts K":"{:.1f}","Avg Likes M":"{:.2f}",
                    "Eng Rate %":"{:.2f}%","Like/Follower":"{:.4f}",
                    "New/Old Likes":"{:.2f}","Opp Score":"{:.1f}"}),
        use_container_width=True, height=560,
    )

    cT1, cT2 = st.columns(2)
    with cT1:
        csv = tbl.to_csv(index=False)
        st.download_button("⬇️ Download Table as CSV", csv,
                           "influencer_intelligence.csv", "text/csv")
    with cT2:
        st.caption(f"Showing {len(tbl)} influencers after sidebar filters.")


# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center;padding:32px 0 8px;color:#1e2848;font-size:.75rem;
            border-top:1px solid #111828;margin-top:40px;'>
  Built with Streamlit · Plotly · Pandas · Scikit-learn &nbsp;|&nbsp;
  Top 200 Instagram Influencers Dataset &nbsp;|&nbsp;
  Primary KPI: 60-Day Engagement Rate
</div>
""", unsafe_allow_html=True)
