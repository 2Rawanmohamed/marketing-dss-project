"""تطبيق DSS بسيط لاختيار حملة تسويقية باستخدام طريقتين من المنهج."""

from __future__ import annotations

import hashlib
import html

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from decision_methods import best_indices, decision_analysis_results, decision_matrix_results
from scenario_data import (
    BUSINESS_PROBLEM,
    CAMPAIGNS,
    COMPANY_NAME,
    CRITERIA,
    CRITERION_WEIGHTS_PERCENT,
    DECISION_GOAL,
    DECISION_SCORES,
    DEMAND_STATES,
    INDUSTRY,
    PAYOFFS_EGP_THOUSANDS,
    STATE_PROBABILITIES_PERCENT,
)

def _dark_figure(fig):
    """Visual only: same traces and values, restyled for the dark dashboard."""
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#EDE9F7", family="DM Sans, sans-serif"),
        xaxis=dict(gridcolor="rgba(255,255,255,.06)", zerolinecolor="rgba(255,255,255,.10)"),
        yaxis=dict(gridcolor="rgba(255,255,255,.07)", zerolinecolor="rgba(255,255,255,.10)"),
        legend=dict(font=dict(color="#EDE9F7")),
    )
    return fig

st.set_page_config(
    page_title="Nile & Bean | Decision Studio",
    layout="wide",
    initial_sidebar_state="expanded",
)

# الحركة Pop شغالة، وإعداد تقليل الحركة في الجهاز له الأولوية لأسباب الإتاحة.
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');
    :root {
      --bg:#08060E; --bg-soft:#0E0A18; --ink:#F3EFFC; --muted:#A79FBE;
      --card:rgba(255,255,255,.045); --card-strong:rgba(255,255,255,.08);
      --line:rgba(255,255,255,.10); --line-strong:rgba(255,255,255,.20);
      --violet:#A78BFA; --violet-soft:#C9BCFF; --lilac:#C7B9F7; --mint:#5EEAD4; --amber:#FBBF24;
    }
    html, body, [class*="css"] { font-family:'DM Sans','Trebuchet MS',sans-serif; color:var(--ink); }
    .stApp {
      background:
        radial-gradient(1100px 520px at 78% -12%, rgba(139,92,246,.30), transparent 62%),
        radial-gradient(760px 420px at 6% 2%, rgba(94,234,212,.10), transparent 62%),
        radial-gradient(900px 620px at 50% 112%, rgba(167,139,250,.14), transparent 66%),
        var(--bg);
      color:var(--ink);
    }
    [data-testid="stHeader"] { background:transparent; }
    [data-testid="stToolbar"] { right:.5rem; }
    .block-container { max-width:1320px; padding-top:1.6rem; padding-bottom:3rem; }
    h1,h2,h3,h4 { font-family:'Plus Jakarta Sans','DM Sans',sans-serif !important; letter-spacing:-.02em; color:var(--ink); }
    h1 { font-size:clamp(2.05rem,3.3vw,3rem) !important; line-height:1.06 !important; }
    h2 { font-size:1.65rem !important; }
    h3 { font-size:1.12rem !important; }
    p,li { color:var(--ink); }
    [data-testid="stCaptionContainer"] p { color:var(--muted) !important; }
    [data-testid="stWidgetLabel"] p { color:var(--muted) !important; font-size:.85rem; }
    .hero { position:relative; overflow:hidden; background:linear-gradient(120deg, rgba(167,139,250,.26), rgba(12,9,22,.88) 58%); border:1px solid var(--line); border-radius:24px; padding:2rem 2.2rem; margin-bottom:1.1rem; box-shadow:0 26px 60px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.07); animation:pop-in 620ms cubic-bezier(.2,.8,.2,1) both; }
    .hero::after { content:""; position:absolute; width:360px; height:360px; right:-100px; top:-150px; border-radius:50%; background:radial-gradient(circle, rgba(199,185,247,.34), transparent 70%); filter:blur(8px); pointer-events:none; }
    .hero > * { position:relative; z-index:1; }
    .hero-kicker { text-transform:uppercase; letter-spacing:.16em; font-size:.72rem; font-weight:700; color:var(--violet-soft) !important; margin-bottom:.8rem; }
    .hero h1 { max-width:900px; margin:0 0 .7rem 0; }
    .hero-copy { max-width:820px; color:var(--muted) !important; font-size:1rem; line-height:1.6; margin:0; }
    .hero-meta { display:flex; flex-wrap:wrap; gap:.5rem; margin-top:1.1rem; }
    .pill { display:inline-block; border:1px solid var(--line-strong); background:rgba(255,255,255,.05); border-radius:999px; padding:.34rem .8rem; font-size:.76rem; color:var(--ink); }
    .section-label { color:var(--violet-soft); text-transform:uppercase; letter-spacing:.14em; font-size:.72rem; font-weight:700; margin:0 0 .35rem 0; }
    .section-label::before { content:""; display:inline-block; width:.5rem; height:.5rem; background:var(--violet); border-radius:50%; margin-right:.5rem; box-shadow:0 0 12px rgba(167,139,250,.9); }
    .surface { height:100%; background:var(--card); border:1px solid var(--line); border-radius:18px; padding:1.15rem 1.25rem; backdrop-filter:blur(10px); transition:transform 180ms ease,box-shadow 180ms ease,border-color 180ms ease; }
    .surface:hover,.surface:focus-within { transform:translateY(-3px); box-shadow:0 18px 40px rgba(0,0,0,.45); border-color:rgba(167,139,250,.45); }
    .surface h3 { font-size:1.15rem !important; margin:.1rem 0 .45rem 0; }
    .surface p { color:var(--muted); line-height:1.55; margin:0; }
    .metric-strip { background:var(--card); border:1px solid var(--line); border-radius:16px; padding:.9rem 1rem; height:100%; backdrop-filter:blur(10px); animation:pop-in 520ms cubic-bezier(.2,.8,.2,1) both; }
    .metric-strip b { display:block; font-family:'Plus Jakarta Sans',sans-serif; font-size:1.02rem; color:var(--ink); }
    .metric-strip span { color:var(--muted); font-size:.8rem; }
    .notice { background:rgba(251,191,36,.10); color:var(--ink); border:1px solid rgba(251,191,36,.26); border-left:4px solid var(--amber); padding:.9rem 1.1rem; border-radius:14px; line-height:1.55; }
    .notice b { color:var(--ink); }
    .recommendation { background:linear-gradient(120deg, rgba(167,139,250,.24), rgba(12,9,22,.92)); border:1px solid rgba(167,139,250,.35); border-radius:18px; padding:1.35rem 1.6rem; box-shadow:0 20px 50px rgba(0,0,0,.42); }
    .recommendation .eyebrow { color:var(--violet-soft) !important; font-size:.72rem; font-weight:700; letter-spacing:.13em; text-transform:uppercase; }
    .recommendation h2 { margin:.4rem 0; }
    [data-testid="stSidebar"] { background:linear-gradient(180deg, rgba(20,15,33,.97), rgba(9,7,16,.99)); border-right:1px solid var(--line); }
    [data-testid="stSidebar"] .block-container { padding-top:1rem; }
    .brand { display:flex; align-items:center; gap:.65rem; padding:.2rem 0 1rem; }
    .brand-mark { width:38px; height:38px; border-radius:12px; display:grid; place-items:center; font-family:'Plus Jakarta Sans',sans-serif; font-weight:800; background:linear-gradient(135deg,#C7B9F7,#8B5CF6); color:#0B0713; box-shadow:0 10px 24px rgba(139,92,246,.45); }
    .brand-name { font-family:'Plus Jakarta Sans',sans-serif; font-weight:700; font-size:.98rem; line-height:1.15; color:var(--ink); }
    .brand-sub { font-size:.7rem; color:var(--muted); letter-spacing:.08em; text-transform:uppercase; }
    .navcard { display:flex; flex-direction:column; gap:.3rem; margin:.2rem 0 .9rem; }
    .navitem { display:flex; align-items:center; gap:.6rem; padding:.55rem .75rem; border-radius:12px; font-size:.85rem; color:var(--muted); border:1px solid transparent; }
    .navitem::before { content:""; width:7px; height:7px; border-radius:50%; background:rgba(255,255,255,.28); flex:0 0 auto; }
    .navitem.active { background:rgba(255,255,255,.08); border-color:var(--line); color:var(--ink); font-weight:600; }
    .navitem.active::before { background:var(--violet); box-shadow:0 0 10px rgba(167,139,250,.9); }
    [data-testid="stTabs"] [role="tablist"] { display:flex; flex-wrap:wrap; gap:.3rem; background:rgba(255,255,255,.035); border:1px solid var(--line); border-radius:14px; padding:.35rem; margin-bottom:.9rem; }
    [data-testid="stTab"] { border-radius:10px; padding:.45rem .85rem !important; border:1px solid transparent; cursor:pointer; transition:background 160ms ease,color 160ms ease; }
    [data-testid="stTab"] p { color:var(--muted) !important; font-size:.83rem; font-weight:600; margin:0; }
    [data-testid="stTab"]:hover { background:rgba(255,255,255,.06); }
    [data-testid="stTab"]:hover p { color:var(--ink) !important; }
    [data-testid="stTab"][aria-selected="true"] { background:var(--lilac) !important; box-shadow:0 8px 20px rgba(139,92,246,.28); }
    [data-testid="stTab"][aria-selected="true"] p { color:#0B0713 !important; font-weight:700; }
    [data-testid="stTab"] .react-aria-SelectionIndicator { display:none !important; }
    [data-baseweb="tab-highlight"], [data-baseweb="tab-border"] { display:none !important; }
    [data-testid="stDataFrame"], [data-testid="stTable"] { border:1px solid var(--line); border-radius:16px; overflow:hidden; background:var(--card); }
    [data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea, [data-testid="stNumberInput"] input, [data-testid="stSelectbox"] div[data-baseweb="select"] > div { background:rgba(255,255,255,.05) !important; border:1px solid var(--line) !important; border-radius:11px !important; color:var(--ink) !important; }
    button, input, textarea, [role="combobox"] { font-family:'DM Sans','Trebuchet MS',sans-serif; }
    [data-testid="stButton"] button[kind="primary"], [data-testid="stDownloadButton"] button { background:var(--lilac) !important; border:1px solid rgba(255,255,255,.32) !important; border-radius:12px !important; color:#0B0713 !important; font-weight:700; min-height:44px; box-shadow:0 12px 28px rgba(139,92,246,.34); }
    [data-testid="stButton"] button[kind="primary"]:hover, [data-testid="stDownloadButton"] button:hover { filter:brightness(1.06); }
    [data-testid="stMetric"] { background:var(--card); border:1px solid var(--line); border-radius:16px; padding:.85rem 1rem; backdrop-filter:blur(10px); }
    [data-testid="stMetricLabel"] p { color:var(--muted) !important; font-size:.78rem; }
    [data-testid="stMetricValue"] { font-family:'Plus Jakarta Sans',sans-serif; color:var(--ink) !important; font-size:1.12rem; }
    [data-testid="stPlotlyChart"] { background:var(--card); border:1px solid var(--line); border-radius:18px; padding:.55rem .4rem .1rem; backdrop-filter:blur(10px); }
    [data-testid="stMetricDelta"] { color:var(--mint) !important; }
    [data-testid="stAlertContainer"], [data-testid="stAlert"] { background:var(--card) !important; border:1px solid var(--line) !important; border-radius:14px !important; }
    [data-testid="stAlertContainer"] p, [data-testid="stAlert"] p { color:var(--ink) !important; }
    [data-testid="stExpander"] details { background:var(--card); border:1px solid var(--line) !important; border-radius:14px; }
    [data-testid="stExpander"] summary { color:var(--ink); }
    [data-testid="stExpander"] summary:hover { color:var(--violet-soft); }
    [data-testid="stLatex"], .katex, .katex * { color:var(--ink) !important; }
    hr { border-color:var(--line) !important; }
    [data-testid="stSidebar"] hr { border-color:var(--line) !important; }
    [data-testid="stCaptionContainer"] { color:var(--muted); }
    :focus-visible { outline:2px solid var(--violet) !important; outline-offset:2px !important; }
    @keyframes pop-in { 0% { opacity:0; transform:translateY(14px) scale(.985); } 75% { opacity:1; transform:translateY(-2px) scale(1.004); } 100% { transform:translateY(0) scale(1); } }
    @media (prefers-reduced-motion: reduce) { *,*::before,*::after { animation-duration:.01ms !important; animation-iteration-count:1 !important; transition-duration:.01ms !important; scroll-behavior:auto !important; } }
    @media (max-width:720px) { .block-container { padding-left:1rem; padding-right:1rem; } .hero { padding:1.4rem; border-radius:18px; } .hero-copy { font-size:.94rem; } }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section class="hero">
      <div class="hero-kicker">Nile & Bean · Decision Studio</div>
      <h1>Choose a campaign with a clear view of the trade-offs.</h1>
      <p class="hero-copy">Compare three launch plans with a weighted scorecard and payoff analysis under uncertain demand. This is a fictional classroom case; edit the assumptions before presenting it as a real business case.</p>
      <div class="hero-meta"><span class="pill">Decision Matrix</span><span class="pill">Decision Analysis</span><span class="pill">Editable case assumptions</span></div>
    </section>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown(
        f"<div class='brand'><div class='brand-mark'>{html.escape(COMPANY_NAME[:1])}</div>"
        f"<div><div class='brand-name'>{html.escape(COMPANY_NAME)}</div>"
        "<div class='brand-sub'>Decision Studio</div></div></div>",
        unsafe_allow_html=True,
    )
    st.markdown("<p class='section-label'>Quick guide</p>", unsafe_allow_html=True)
    st.markdown("### Explore the decision")
    st.markdown(
        "<div class='navcard'>"
        "<div class='navitem active'>A · define the business problem</div>"
        "<div class='navitem'>B · edit the inputs</div>"
        "<div class='navitem'>C · inspect calculations</div>"
        "<div class='navitem'>D · compare recommendations</div>"
        "<div class='navitem'>E · review the formulas</div>"
        "</div>",
        unsafe_allow_html=True,
    )
    st.divider()
    st.caption("Change any input and every result updates automatically.")

st.markdown("<p class='section-label'>Decision workspace</p>", unsafe_allow_html=True)
k1, k2, k3 = st.columns(3)
with k1:
    st.markdown("<div class='metric-strip'><b>One business problem</b><span>Choose a first-quarter launch campaign</span></div>", unsafe_allow_html=True)
with k2:
    st.markdown("<div class='metric-strip'><b>Two techniques</b><span>Weighted scorecard + payoff rules</span></div>", unsafe_allow_html=True)
with k3:
    st.markdown("<div class='metric-strip'><b>Live recalculation</b><span>Edit an input to refresh the results</span></div>", unsafe_allow_html=True)

# كل أقسام التكليف موجودة كخطوات ثابتة وواضحة للعرض الحي.
tab_a, tab_b, tab_c, tab_d, tab_e = st.tabs(
    ["A · Problem Definition", "B · Data Input", "C · Apply Techniques", "D · Results & Recommendation", "E · How It Works"]
)

with tab_a:
    st.subheader("A · Problem Definition")
    st.markdown("<div class='notice'><b>Teaching case:</b> Nile & Bean is a fictional small online coffee retailer. The amounts and assessments below are transparent classroom assumptions, not company records.</div>", unsafe_allow_html=True)
    st.write("")
    col_company, col_goal = st.columns([1.15, 1])
    with col_company:
        st.markdown("<div class='surface'><p class='section-label'>Company introduction</p><h3>Build a first-quarter campaign plan</h3><p>A small online coffee retailer is preparing to launch its store and needs to choose where to invest its first campaign budget.</p></div>", unsafe_allow_html=True)
    with col_goal:
        st.markdown("<div class='surface'><p class='section-label'>Decision goal</p><h3>Balance campaign fit and profit</h3><p>Compare strategic performance with possible financial outcomes when customer demand is uncertain.</p></div>", unsafe_allow_html=True)
    st.write("")
    company_name = st.text_input("Company name", COMPANY_NAME, key="company_name")
    industry = st.text_input("Industry", INDUSTRY, key="industry")
    business_problem = st.text_area("Business problem", BUSINESS_PROBLEM, height=90, key="business_problem")
    decision_goal = st.text_input("Decision goal", DECISION_GOAL, key="decision_goal")
    st.markdown("#### Available alternatives")
    alt_cols = st.columns(3)
    alternatives = []
    for i, col in enumerate(alt_cols):
        alternatives.append(col.text_input(f"Campaign {i + 1}", CAMPAIGNS[i], key=f"campaign_name_{i}").strip())
    if not company_name.strip() or not business_problem.strip() or not decision_goal.strip():
        st.error("Complete the company, problem, and decision-goal fields.")
    if any(not name for name in alternatives) or len(set(alternatives)) != len(alternatives):
        st.error("Give every campaign a unique, non-empty name.")

with tab_b:
    st.subheader("B · Data Input")
    st.caption("All scores, weights, payoffs, and demand probabilities can be edited. The same campaigns appear in both methods.")

    st.markdown("#### 1. Decision Matrix inputs")
    st.caption("Scores run from 1 (weak) to 5 (strong). A higher score is better for every criterion.")
    criteria_template = pd.DataFrame({"Criterion": CRITERIA, "Weight (%)": CRITERION_WEIGHTS_PERCENT})
    criteria_input = st.data_editor(
        criteria_template,
        num_rows="fixed",
        width="stretch",
        key="criteria_input",
        disabled=["Criterion"],
        column_config={
            "Criterion": st.column_config.TextColumn("Decision criterion"),
            "Weight (%)": st.column_config.NumberColumn("Importance (%)", min_value=0, max_value=100, step=1, format="%d"),
        },
    )

    alt_signature = hashlib.sha1("|".join(alternatives).encode("utf-8")).hexdigest()[:10]
    score_template = pd.DataFrame(DECISION_SCORES, columns=CRITERIA)
    score_template.insert(0, "Campaign", alternatives)
    score_input = st.data_editor(
        score_template,
        num_rows="fixed",
        width="stretch",
        key=f"score_input_{alt_signature}",
        disabled=["Campaign"],
        column_config={
            "Campaign": st.column_config.TextColumn("Campaign"),
            **{
                criterion: st.column_config.NumberColumn(criterion, min_value=1, max_value=5, step=1, format="%d")
                for criterion in CRITERIA
            },
        },
    )

    st.markdown("#### 2. Decision Analysis inputs")
    st.caption("Payoffs are assumed net profit in EGP thousands. Losses are negative values; probabilities must add up to 100%.")
    payoff_template = pd.DataFrame(PAYOFFS_EGP_THOUSANDS, columns=DEMAND_STATES)
    payoff_template.insert(0, "Campaign", alternatives)
    payoff_input = st.data_editor(
        payoff_template,
        num_rows="fixed",
        width="stretch",
        key=f"payoff_input_{alt_signature}",
        disabled=["Campaign"],
        column_config={
            "Campaign": st.column_config.TextColumn("Campaign"),
            **{
                state: st.column_config.NumberColumn(state, min_value=-100000, max_value=100000, step=1, format="%.0f")
                for state in DEMAND_STATES
            },
        },
    )
    probability_template = pd.DataFrame({"Demand state": DEMAND_STATES, "Probability (%)": STATE_PROBABILITIES_PERCENT})
    probability_input = st.data_editor(
        probability_template,
        num_rows="fixed",
        width="stretch",
        key="probability_input",
        disabled=["Demand state"],
        column_config={
            "Demand state": st.column_config.TextColumn("Demand state"),
            "Probability (%)": st.column_config.NumberColumn("Probability (%)", min_value=0, max_value=100, step=1, format="%d"),
        },
    )

# بنجمع أخطاء الإدخال قبل الحساب عشان ما نعرضش نتيجة مضللة.
input_errors: list[str] = []
if any(not name for name in alternatives) or len(set(alternatives)) != len(alternatives):
    input_errors.append("Campaign names must be unique and non-empty.")
if not company_name.strip() or not business_problem.strip() or not decision_goal.strip():
    input_errors.append("Complete the company, problem, and decision-goal fields in section A.")

try:
    criterion_weights = pd.to_numeric(criteria_input["Weight (%)"], errors="coerce").to_numpy(dtype=float)
    score_values = score_input[CRITERIA].apply(pd.to_numeric, errors="coerce").to_numpy(dtype=float)
    payoff_values = payoff_input[DEMAND_STATES].apply(pd.to_numeric, errors="coerce").to_numpy(dtype=float)
    probability_percent = pd.to_numeric(probability_input["Probability (%)"], errors="coerce").to_numpy(dtype=float)

    if not np.isfinite(probability_percent).all() or (probability_percent < 0).any() or (probability_percent > 100).any():
        input_errors.append("Enter a probability from 0% to 100% for each demand state.")
    elif not np.isclose(probability_percent.sum(), 100.0, rtol=0.0, atol=1e-6):
        input_errors.append(f"Demand-state probabilities currently total {probability_percent.sum():.0f}%. Adjust them to exactly 100%.")

    matrix_results = decision_matrix_results(score_values, criterion_weights)
    analysis_results = decision_analysis_results(payoff_values, probability_percent / 100.0)
except (ValueError, KeyError, TypeError) as exc:
    input_errors.append(str(exc))
    matrix_results = None
    analysis_results = None

with tab_c:
    st.subheader("C · Apply Decision Techniques")
    if input_errors or matrix_results is None or analysis_results is None:
        st.warning("Fix the input messages in section B before reviewing the calculations.")
    else:
        method_matrix, method_analysis = st.tabs(["Technique 1 · Decision Matrix", "Technique 2 · Decision Analysis"])
        with method_matrix:
            st.markdown("#### Step 1 · Normalize the criterion weights")
            weights_table = pd.DataFrame({
                "Criterion": CRITERIA,
                "Input weight (%)": criterion_weights,
                "Normalized weight": matrix_results["normalized_weights"],
            })
            st.dataframe(weights_table.style.format({"Input weight (%)": "{:.0f}%", "Normalized weight": "{:.4f}"}), width="stretch", hide_index=True)
            st.markdown("#### Step 2 · Multiply each score by its normalized weight")
            contribution_table = pd.DataFrame(matrix_results["contributions"], index=alternatives, columns=CRITERIA)
            contribution_table.index.name = "Campaign"
            st.dataframe(contribution_table.style.format("{:.4f}"), width="stretch")
            st.markdown("#### Step 3 · Add contributions and rank")
            matrix_step = pd.DataFrame({"Weighted score (out of 5)": matrix_results["scores"], "Rank": matrix_results["ranks"]}, index=alternatives)
            matrix_step.index.name = "Campaign"
            st.dataframe(matrix_step.style.format({"Weighted score (out of 5)": "{:.4f}"}), width="stretch")
            st.latex(r"S_i = \sum_{j=1}^{m} w_j s_{ij}")
        with method_analysis:
            st.markdown("#### Step 1 · Calculate expected monetary value")
            emv_table = pd.DataFrame({
                "Campaign": alternatives,
                "Expected net profit (EGP '000)": analysis_results["expected_values"],
                "Worst-case payoff (EGP '000)": analysis_results["worst_payoffs"],
                "Best-case payoff (EGP '000)": analysis_results["best_payoffs"],
                "Maximum regret (EGP '000)": analysis_results["maximum_regrets"],
            })
            st.dataframe(emv_table.style.format({column: "{:.2f}" for column in emv_table.columns if column != "Campaign"}), width="stretch", hide_index=True)
            st.latex(r"EMV_i = \sum_{k=1}^{n} p_k x_{ik}")
            st.markdown("#### Step 2 · Compare decision rules")
            rule_summary = pd.DataFrame({
                "Rule": ["EMV · highest expected profit", "Maximin · best worst case", "Maximax · best possible case", "Minimax Regret · smallest worst regret"],
                "Winning campaign(s)": [
                    ", ".join(alternatives[i] for i in best_indices(analysis_results["expected_values"])),
                    ", ".join(alternatives[i] for i in best_indices(analysis_results["worst_payoffs"])),
                    ", ".join(alternatives[i] for i in best_indices(analysis_results["best_payoffs"])),
                    ", ".join(alternatives[i] for i in best_indices(analysis_results["maximum_regrets"], higher_is_better=False)),
                ],
            })
            st.dataframe(rule_summary, width="stretch", hide_index=True)
            regret_table = pd.DataFrame(analysis_results["regret"], index=alternatives, columns=DEMAND_STATES)
            regret_table.index.name = "Regret (EGP '000)"
            with st.expander("Show the regret table and formula"):
                st.dataframe(regret_table.style.format("{:.2f}"), width="stretch")
                st.latex(r"R_{ik} = \max_i(x_{ik}) - x_{ik}")
                st.latex(r"\text{Minimax Regret}_i = \max_k(R_{ik})\quad\text{then choose the smallest}")

with tab_d:
    st.subheader("D · Results & Recommendation")
    if input_errors or matrix_results is None or analysis_results is None:
        st.warning("No recommendation is shown until all inputs are valid.")
    else:
        decision_rule_labels = {
            "Expected Monetary Value (EMV)": ("expected_values", True),
            "Maximin · protect the worst case": ("worst_payoffs", True),
            "Maximax · pursue the best case": ("best_payoffs", True),
            "Minimax Regret · limit missed upside": ("maximum_regrets", False),
        }
        chosen_rule = st.selectbox("Choose the decision rule for the final recommendation", list(decision_rule_labels), index=0)
        value_key, maximize = decision_rule_labels[chosen_rule]
        recommended_indices = best_indices(analysis_results[value_key], higher_is_better=maximize)
        recommended_names = [alternatives[i] for i in recommended_indices]
        matrix_winners = [alternatives[i] for i in best_indices(matrix_results["scores"])]
        emv_winners = [alternatives[i] for i in best_indices(analysis_results["expected_values"])]

        st.markdown(
            f"<div class='recommendation'><div class='eyebrow'>Recommendation under {html.escape(chosen_rule)}</div>"
            f"<h2>{html.escape(', '.join(recommended_names))}</h2>"
            f"<div>Decision Matrix leader: {html.escape(', '.join(matrix_winners))} · EMV leader: {html.escape(', '.join(emv_winners))}</div></div>",
            unsafe_allow_html=True,
        )
        if set(matrix_winners) == set(emv_winners):
            st.success("The Decision Matrix and expected-profit ranking point to the same campaign under the current assumptions.")
        else:
            st.warning("The methods do not have to agree: the scorecard weighs strategic criteria, while Decision Analysis compares payoffs and risk. Explain the trade-off before choosing.")

        m1, m2, m3, m4 = st.columns(4)
        matrix_leader_index = best_indices(matrix_results["scores"])[0]
        emv_leader_index = best_indices(analysis_results["expected_values"])[0]
        m1.metric("Decision Matrix leader", ", ".join(matrix_winners), f"{matrix_results['scores'][matrix_leader_index]:.2f} / 5")
        m2.metric("EMV leader", ", ".join(emv_winners), f"EGP {analysis_results['expected_values'][emv_leader_index]:.2f}k")
        maximin_winners = [alternatives[i] for i in best_indices(analysis_results["worst_payoffs"])]
        minimax_winners = [alternatives[i] for i in best_indices(analysis_results["maximum_regrets"], higher_is_better=False)]
        m3.metric("Maximin leader", ", ".join(maximin_winners))
        m4.metric("Minimax Regret leader", ", ".join(minimax_winners))

        st.markdown("#### Compare the alternatives")
        left_chart, right_chart = st.columns(2)
        with left_chart:
            fig = go.Figure()
            fig.add_bar(x=alternatives, y=matrix_results["scores"], marker_color=["#A78BFA", "#5EEAD4", "#FBBF24"], text=[f"{x:.2f}" for x in matrix_results["scores"]], textposition="outside")
            fig.update_layout(title="Decision Matrix · weighted score", yaxis_title="Score (out of 5)", yaxis=dict(range=[0, 5.5]), showlegend=False, margin=dict(l=10, r=10, t=55, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="#EDE9F7"))
            st.plotly_chart(_dark_figure(fig), width="stretch")
        with right_chart:
            fig = go.Figure()
            fig.add_bar(x=alternatives, y=analysis_results["expected_values"], marker_color=["#A78BFA", "#5EEAD4", "#FBBF24"], text=[f"{x:.2f}" for x in analysis_results["expected_values"]], textposition="outside")
            fig.add_hline(y=0, line_color="rgba(237,233,247,.45)", line_width=1)
            fig.update_layout(title="Decision Analysis · expected net profit", yaxis_title="EGP thousands", margin=dict(l=10, r=10, t=55, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="#EDE9F7"))
            st.plotly_chart(_dark_figure(fig), width="stretch")

        payoff_fig = go.Figure()
        for i, campaign in enumerate(alternatives):
            payoff_fig.add_bar(name=campaign, x=DEMAND_STATES, y=payoff_values[i], marker_color=["#A78BFA", "#5EEAD4", "#FBBF24"][i])
        payoff_fig.update_layout(title="Net payoff by demand state", barmode="group", yaxis_title="EGP thousands", margin=dict(l=10, r=10, t=55, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="#EDE9F7"), legend=dict(orientation="h", y=-.22))
        st.plotly_chart(_dark_figure(payoff_fig), width="stretch")

        result_table = pd.DataFrame({
            "Campaign": alternatives,
            "Matrix score / 5": matrix_results["scores"],
            "Matrix rank": matrix_results["ranks"],
            "EMV (EGP '000)": analysis_results["expected_values"],
            "EMV rank": analysis_results["emv_ranks"],
            "Worst payoff (EGP '000)": analysis_results["worst_payoffs"],
            "Best payoff (EGP '000)": analysis_results["best_payoffs"],
            "Maximum regret (EGP '000)": analysis_results["maximum_regrets"],
        })
        st.markdown("#### Results table")
        st.dataframe(result_table.style.format({col: "{:.2f}" for col in result_table.select_dtypes(include="number").columns}), width="stretch", hide_index=True)
        st.download_button("Download results as CSV", result_table.to_csv(index=False).encode("utf-8-sig"), "decision_results.csv", "text/csv")
        with st.expander("Limitations and interpretation"):
            st.markdown(
                "- The company, campaign ratings, payoffs, and probabilities are classroom assumptions; replace them with documented inputs before presenting real-world conclusions.\n"
                "- Decision Matrix scores depend on the chosen criteria, weights, and the team’s 1–5 judgments.\n"
                "- EMV depends on probabilities being credible. Maximin is more cautious; Maximax is more optimistic; Minimax Regret limits the largest missed opportunity.\n"
                "- These techniques organize a decision. They do not guarantee the future campaign result."
            )

with tab_e:
    st.subheader("E · How It Works")
    st.markdown("#### Decision Matrix")
    st.write("First, the app divides each criterion weight by the total weight. It then multiplies every campaign score by that normalized weight and adds the contributions.")
    st.latex(r"w_j = \frac{W_j}{\sum_j W_j}, \qquad S_i = \sum_{j=1}^{m} w_j s_{ij}")
    st.markdown("#### Decision Analysis")
    st.write("Expected Monetary Value multiplies each payoff by its demand-state probability. The app also calculates three rules that represent different risk preferences.")
    st.latex(r"EMV_i = \sum_{k=1}^{n} p_k x_{ik}")
    st.latex(r"Maximin = \max_i(\min_k x_{ik}),\quad Maximax = \max_i(\max_k x_{ik})")
    st.latex(r"R_{ik}=\max_i(x_{ik})-x_{ik},\quad Minimax\ Regret = \min_i(\max_k R_{ik})")
    st.markdown("#### How to read the outcome")
    st.write("The Decision Matrix answers which campaign scores best against the selected criteria. Decision Analysis answers how the payoffs compare across demand states. If their leaders differ, the team should state which strategic goal or risk attitude matters most.")
    st.info("No probabilities are hidden or guessed by the code: the editable inputs must total 100% before expected values are calculated.")
