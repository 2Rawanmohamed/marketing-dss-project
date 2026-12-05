# Data assumptions and hand calculations

## Status of the case

**Nile & Bean is a fictional classroom company.** The criteria weights, ratings, demand probabilities, and financial payoffs below are illustrative inputs created to demonstrate the DSS. They are not sourced from a real company, survey, or market dataset. Every input can be changed in the Streamlit app. The team should replace or clearly retain these assumptions before presenting the case.

## One decision problem

Choose one first-quarter marketing campaign for a fictional small online coffee retailer, balancing strategic campaign fit and uncertain net profit.

## Alternatives

1. Creator partnerships
2. Campus sampling
3. Paid social and search

## Technique 1: Decision Matrix

The ratings use a 1–5 scale, where 5 is strongest. All criteria are treated as benefit criteria, so a higher score is better.

| Criterion | Weight | Creator partnerships | Campus sampling | Paid social and search |
|---|---:|---:|---:|---:|
| Budget efficiency | 35% | 3 | 4 | 2 |
| Audience reach | 25% | 4 | 3 | 5 |
| Conversion potential | 25% | 4 | 3 | 3 |
| Launch speed | 15% | 3 | 2 | 5 |
| **Total** | **100%** |  |  |  |

Normalize each weight by dividing it by the total (100%). Then multiply each campaign's rating by the normalized criterion weight and add the contributions.

- **Creator partnerships:** (3 × 0.35) + (4 × 0.25) + (4 × 0.25) + (3 × 0.15) = **3.50**
- **Campus sampling:** (4 × 0.35) + (3 × 0.25) + (3 × 0.25) + (2 × 0.15) = **3.20**
- **Paid social and search:** (2 × 0.35) + (5 × 0.25) + (3 × 0.25) + (5 × 0.15) = **3.45**

**Decision Matrix ranking:** Creator partnerships (1), Paid social and search (2), Campus sampling (3).

## Technique 2: Decision Analysis

The payoff table represents assumed **net profit in EGP thousands** under three possible demand states. Losses appear as negative payoffs. The probabilities are hypothetical and total 100%.

| Alternative | Low demand (25%) | Base demand (50%) | High demand (25%) |
|---|---:|---:|---:|
| Creator partnerships | −8 | 18 | 44 |
| Campus sampling | −4 | 14 | 30 |
| Paid social and search | −15 | 22 | 60 |

### Expected Monetary Value (EMV)

`EMV = Σ (probability of state × payoff in that state)`

- Creator partnerships: (0.25 × −8) + (0.50 × 18) + (0.25 × 44) = **18.00 thousand EGP**
- Campus sampling: (0.25 × −4) + (0.50 × 14) + (0.25 × 30) = **13.50 thousand EGP**
- Paid social and search: (0.25 × −15) + (0.50 × 22) + (0.25 × 60) = **22.25 thousand EGP**

**EMV ranking:** Paid social and search (1), Creator partnerships (2), Campus sampling (3).

### Risk rules

- **Maximin:** compare each alternative's worst payoff (−8, −4, −15), then choose the largest: **Campus sampling**, with −4.
- **Maximax:** compare each alternative's best payoff (44, 30, 60), then choose the largest: **Paid social and search**, with 60.
- **Minimax Regret:** for each demand state, subtract each payoff from the best payoff in that state. The regret matrix (EGP thousands) is:

| Alternative | Low demand | Base demand | High demand | Maximum regret |
|---|---:|---:|---:|---:|
| Creator partnerships | 4 | 4 | 16 | 16 |
| Campus sampling | 0 | 8 | 30 | 30 |
| Paid social and search | 11 | 0 | 0 | 11 |

Choose the smallest maximum regret: **Paid social and search**, with maximum regret 11.

## Interpretation

The Decision Matrix selects Creator partnerships because it scores highest against the chosen strategic criteria and weights. EMV, Maximax, and Minimax Regret select Paid social and search under the assumed financial payoffs; Maximin selects Campus sampling because it has the strongest worst-case payoff. These are different decision perspectives, not calculation errors. The team should identify which criteria, probability estimates, payoffs, and risk preference it trusts before making a final recommendation.
