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

st.set_page_config(
    page_title="Nile & Bean | Decision Studio",
    layout="wide",
    initial_sidebar_state="expanded",
)

# الحركة Pop شغالة، وإعداد تقليل الحركة في الجهاز له الأولوية لأسباب الإتاحة.
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap');
    :root {
      --paper:#FCFAFF; --canvas:#E6E3ED; --ink:#17152B; --muted:#4B465A;
      --coral:#FF5A4F; --yellow:#FFE247; --blue:#3155D8; --line:#BDB9CC; --soft:#DFDDE8;
    }
    html, body, [class*="css"] { font-family:'DM Sans','Trebuchet MS',sans-serif; color:var(--ink); }
    .stApp { background:var(--canvas); }
    .block-container { max-width:1320px; padding-top:1.2rem; padding-bottom:3rem; }
    h1,h2,h3 { font-family:'Newsreader',Georgia,serif !important; letter-spacing:-.025em; color:var(--ink); }
    h1 { font-size:clamp(2.15rem,3.5vw,3.25rem) !important; line-height:1.04 !important; }
    h2 { font-size:1.8rem !important; }
    p,li,label,[data-testid="stCaptionContainer"] { color:var(--ink); }
    .hero { background:var(--ink); color:var(--paper); padding:1.8rem 2.2rem; border-radius:22px; border-bottom:7px solid var(--yellow); margin-bottom:1rem; animation:pop-in 620ms cubic-bezier(.2,.8,.2,1) both; }
    .hero * { color:var(--paper) !important; }
    .hero-kicker { text-transform:uppercase; letter-spacing:.13em; font-size:.72rem; font-weight:700; color:var(--yellow) !important; margin-bottom:.75rem; }
    .hero h1 { max-width:940px; margin:0 0 .65rem 0; }
    .hero-copy { max-width:900px; color:#F0EEF7 !important; font-size:1rem; line-height:1.6; margin:0; }
    .hero-meta { display:flex; flex-wrap:wrap; gap:.5rem; margin-top:1rem; }
    .pill { display:inline-block; border:1px solid #B6B2C8; border-radius:999px; padding:.32rem .7rem; font-size:.77rem; }
    .section-label { color:var(--ink); text-transform:uppercase; letter-spacing:.12em; font-size:.72rem; font-weight:700; margin:0 0 .3rem 0; }
    .section-label::before { content:""; display:inline-block; width:.55rem; height:.55rem; background:var(--coral); border-radius:50%; margin-right:.45rem; }
    .surface { height:100%; background:var(--paper); border:1px solid var(--line); border-radius:16px; padding:1rem 1.1rem; transition:transform 180ms ease,box-shadow 180ms ease; }
    .surface:hover,.surface:focus-within { transform:translateY(-4px) scale(1.006); box-shadow:0 12px 24px rgba(23,21,43,.14); }
    .surface h3 { font-size:1.25rem !important; margin:.1rem 0 .45rem 0; }
    .surface p { color:var(--muted); line-height:1.5; margin:0; }
    .metric-strip { background:var(--paper); border:1px solid var(--line); border-radius:14px; padding:.8rem .95rem; height:100%; animation:pop-in 520ms cubic-bezier(.2,.8,.2,1) both; }
    .metric-strip b { display:block; font-family:'Newsreader',Georgia,serif; font-size:1.25rem; }
    .metric-strip span { color:var(--muted); font-size:.8rem; }
    .notice { background:#FFF2A8; color:var(--ink); border-left:5px solid var(--coral); padding:.8rem 1rem; border-radius:8px; line-height:1.5; }
    .recommendation { background:var(--ink); color:var(--paper); border-radius:16px; border-bottom:6px solid var(--yellow); padding:1.25rem 1.5rem; }
    .recommendation * { color:var(--paper) !important; }
    .recommendation .eyebrow { color:var(--yellow) !important; font-size:.72rem; font-weight:700; letter-spacing:.12em; text-transform:uppercase; }
    .recommendation h2 { margin:.35rem 0; }
    [data-testid="stSidebar"] { background:var(--paper); border-right:1px solid var(--line); }
    [data-testid="stTabs"] [role="tablist"] { gap:.3rem; border-bottom:1px solid var(--line); }
    [data-testid="stTabs"] button[role="tab"] { border-radius:9px 9px 0 0; padding:.6rem .85rem; }
    [data-testid="stTabs"] button[aria-selected="true"] { color:var(--ink) !important; background:var(--yellow) !important; border-bottom-color:var(--yellow) !important; font-weight:700; }
    [data-testid="stDataFrame"], [data-testid="stTable"] { border:1px solid var(--line); border-radius:12px; overflow:hidden; }
    button,input,textarea,[role="combobox"] { font-family:'DM Sans','Trebuchet MS',sans-serif; }
    [data-testid="stButton"] button[kind="primary"],[data-testid="stDownloadButton"] button { background:var(--coral) !important; border:2px solid var(--ink) !important; color:var(--ink) !important; font-weight:700; min-height:42px; }
    :focus-visible { outline:3px solid var(--blue) !important; outline-offset:3px !important; }
    @keyframes pop-in { 0% { opacity:0; transform:translateY(14px) scale(.985); } 75% { opacity:1; transform:translateY(-2px) scale(1.004); } 100% { transform:translateY(0) scale(1); } }
    @media (prefers-reduced-motion: reduce) { *,*::before,*::after { animation-duration:.01ms !important; animation-iteration-count:1 !important; transition-duration:.01ms !important; scroll-behavior:auto !important; } }
    @media (max-width:720px) { .block-container { padding-left:1rem; padding-right:1rem; } .hero { padding:1.4rem; border-radius:16px; } .hero-copy { font-size:.94rem; } }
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
    st.markdown("<p class='section-label'>Quick guide</p>", unsafe_allow_html=True)
    st.markdown("### Explore the decision")
    st.markdown("A · define the business problem\n\nB · edit the inputs\n\nC · inspect calculations\n\nD · compare recommendations\n\nE · review the formulas")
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
            fig.add_bar(x=alternatives, y=matrix_results["scores"], marker_color=["#FF5A4F", "#FFE247", "#3155D8"], text=[f"{x:.2f}" for x in matrix_results["scores"]], textposition="outside")
            fig.update_layout(title="Decision Matrix · weighted score", yaxis_title="Score (out of 5)", yaxis=dict(range=[0, 5.5]), showlegend=False, margin=dict(l=10, r=10, t=55, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#FCFAFF", font=dict(color="#17152B"))
            st.plotly_chart(fig, width="stretch")
        with right_chart:
            fig = go.Figure()
            fig.add_bar(x=alternatives, y=analysis_results["expected_values"], marker_color=["#FF5A4F", "#FFE247", "#3155D8"], text=[f"{x:.2f}" for x in analysis_results["expected_values"]], textposition="outside")
            fig.add_hline(y=0, line_color="#17152B", line_width=1)
            fig.update_layout(title="Decision Analysis · expected net profit", yaxis_title="EGP thousands", margin=dict(l=10, r=10, t=55, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#FCFAFF", font=dict(color="#17152B"))
            st.plotly_chart(fig, width="stretch")

        payoff_fig = go.Figure()
        for i, campaign in enumerate(alternatives):
            payoff_fig.add_bar(name=campaign, x=DEMAND_STATES, y=payoff_values[i], marker_color=["#FF5A4F", "#FFE247", "#3155D8"][i])
        payoff_fig.update_layout(title="Net payoff by demand state", barmode="group", yaxis_title="EGP thousands", margin=dict(l=10, r=10, t=55, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#FCFAFF", font=dict(color="#17152B"), legend=dict(orientation="h", y=-.22))
        st.plotly_chart(payoff_fig, width="stretch")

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
