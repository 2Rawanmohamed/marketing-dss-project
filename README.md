# Marketing Decision Support System

A classroom Decision Support System for choosing a first-quarter marketing campaign for **Nile & Bean**, a fictional small online coffee retailer. The Streamlit application applies two methods to the same business problem: a weighted **Decision Matrix** and **Decision Analysis** under uncertain demand.

> **Important:** the company, criteria ratings, probabilities, and EGP payoffs are illustrative assumptions, not market research or actual company data. Replace them with documented team-approved figures before making any real business claim.

## Run the app

Python 3.12 is recommended. From the project folder:

```powershell
uv venv --python 3.12 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

The last command opens a local app, usually at `http://localhost:8501`. These commands use the virtual-environment Python directly, so PowerShell script activation is not needed. See [RUN_INSTRUCTIONS_AR.md](RUN_INSTRUCTIONS_AR.md) for a step-by-step guide in Egyptian Arabic.

To run the calculation tests:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## What the application does

- Defines one marketing decision and three editable campaign alternatives.
- Accepts editable criterion weights, 1–5 ratings, net payoffs by demand state, and demand probabilities.
- Recalculates rankings, expected values, risk rules, regret, charts, and downloadable results whenever an input changes.
- Shows intermediate calculation tables and formulas so the team can explain the algorithm.
- Validates scores, weights, and probabilities; demand probabilities must total 100%.
- Respects device-level reduced-motion preferences and uses accessible, high-contrast colors.

## Verified default case

The unit tests independently check these outputs:

| Method / measure | Result |
|---|---|
| Decision Matrix | Creator partnerships 3.50; Paid social and search 3.45; Campus sampling 3.20 |
| Expected Monetary Value (EGP thousands) | Paid social and search 22.25; Creator partnerships 18.00; Campus sampling 13.50 |
| Maximin | Campus sampling (worst-case payoff: −4) |
| Maximax | Paid social and search (best-case payoff: 60) |
| Minimax Regret | Paid social and search (maximum regret: 11) |

The methods intentionally disagree: the scorecard favours Creator partnerships, while EMV favours Paid social and search. The recommendation depends on the criterion weights and the decision-maker's risk rule. Full inputs and hand calculations are in [DATA_ASSUMPTIONS.md](DATA_ASSUMPTIONS.md).

## Project files

- `app.py` — interactive Streamlit interface, charts, validation, and result presentation.
- `decision_methods.py` — pure calculation functions, kept separate from the UI.
- `scenario_data.py` — editable classroom defaults.
- `tests/test_decision_methods.py` — eight unit tests, including validation and tie behavior.
- `.streamlit/config.toml` — app theme settings.
- `brand-spec.md` — visual design decisions and accessibility notes.
- `DATA_ASSUMPTIONS.md` — source-of-figures disclosure and transparent calculations.
- `RUN_INSTRUCTIONS_AR.md` — Windows setup steps in Egyptian Arabic.
- `Marketing_DSS_Presentation.pptx` — 11-slide deck covering the ten required presentation topics. Slide 2 has five blank student-name lines; complete 3–5 of them and delete the rest.

## Demonstration plan

1. Open **B · Data Input** and change a campaign score or criterion weight.
2. Open **C · Apply Techniques** to inspect the normalized weights, weighted contributions, EMV, and regret calculations.
3. Open **D · Results & Recommendation**, switch the decision rule, and compare how the recommendation changes.
4. Download the results CSV and explain why the two techniques can select different campaigns.

## Assignment coverage

The five application sections map to the project brief: A. Problem Definition; B. Data Input; C. Apply Decision Techniques; D. Results & Recommendation; and E. How It Works. The accompanying presentation covers the ten required topics, with blank student-name fields for the team to complete. The interface does not contain a Team Details section.
