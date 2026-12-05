"""دوال الحساب والتحقق، منفصلة عن واجهة Streamlit عشان اختبارها يبقى سهل."""

from __future__ import annotations

import numpy as np
import pandas as pd


def _as_finite_matrix(values: object, name: str) -> np.ndarray:
    """نحوّل المدخل لمصفوفة أرقام ونتأكد إنها كاملة وصالحة."""
    try:
        matrix = np.asarray(values, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must contain numbers only.") from exc

    if matrix.ndim != 2 or matrix.shape[0] < 2 or matrix.shape[1] < 2:
        raise ValueError(f"{name} must have at least two rows and two columns.")
    if not np.isfinite(matrix).all():
        raise ValueError(f"{name} cannot contain blanks or non-finite values.")
    return matrix


def _rank(values: np.ndarray, *, higher_is_better: bool) -> np.ndarray:
    """نرتّب مع الحفاظ على نفس الرتبة لو فيه تعادل."""
    return (
        pd.Series(np.asarray(values, dtype=float))
        .rank(ascending=not higher_is_better, method="min")
        .astype(int)
        .to_numpy()
    )


def best_indices(values: object, *, higher_is_better: bool = True) -> list[int]:
    """نرجّع فهارس كل البدائل المتعادلة على أفضل قيمة."""
    scores = np.asarray(values, dtype=float)
    if scores.ndim != 1 or scores.size == 0 or not np.isfinite(scores).all():
        raise ValueError("Values must be a non-empty finite one-dimensional list.")
    target = scores.max() if higher_is_better else scores.min()
    return np.flatnonzero(np.isclose(scores, target, rtol=1e-9, atol=1e-9)).tolist()


def decision_matrix_results(scores: object, weights_percent: object) -> dict[str, np.ndarray]:
    """نحسب الوزن الموحّد ومساهمات المعايير والدرجة النهائية لكل بديل."""
    matrix = _as_finite_matrix(scores, "Decision scores")
    try:
        weights = np.asarray(weights_percent, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError("Criterion weights must be numbers.") from exc

    if weights.ndim != 1 or weights.size != matrix.shape[1]:
        raise ValueError("There must be exactly one weight for every criterion.")
    if not np.isfinite(weights).all() or (weights < 0).any():
        raise ValueError("Weights must be finite and cannot be negative.")
    if weights.sum() <= 0:
        raise ValueError("At least one criterion must have a positive weight.")
    if ((matrix < 1) | (matrix > 5)).any():
        raise ValueError("Decision Matrix scores must stay between 1 and 5.")

    # بنحوّل النسب لأوزان مجموعها واحد قبل الضرب.
    normalized_weights = weights / weights.sum()
    contributions = matrix * normalized_weights[np.newaxis, :]
    total_scores = contributions.sum(axis=1)
    ranks = _rank(total_scores, higher_is_better=True)

    return {
        "normalized_weights": normalized_weights,
        "contributions": contributions,
        "scores": total_scores,
        "ranks": ranks,
    }


def decision_analysis_results(payoffs: object, probabilities: object) -> dict[str, np.ndarray]:
    """نحسب EMV، قواعد القرار، ومصفوفة الندم من جدول العوائد."""
    matrix = _as_finite_matrix(payoffs, "Payoffs")
    try:
        probs = np.asarray(probabilities, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError("Probabilities must be numbers.") from exc

    if probs.ndim != 1 or probs.size != matrix.shape[1]:
        raise ValueError("There must be one probability for every demand state.")
    if not np.isfinite(probs).all() or (probs < 0).any():
        raise ValueError("Probabilities must be finite and cannot be negative.")
    if not np.isclose(probs.sum(), 1.0, rtol=0.0, atol=1e-6):
        raise ValueError("Demand-state probabilities must add up to 100%.")

    expected_values = matrix @ probs
    worst_payoffs = matrix.min(axis=1)
    best_payoffs = matrix.max(axis=1)

    # الندم هو الفرق بين أحسن عائد في الحالة وعائد البديل نفسه.
    regret = matrix.max(axis=0, keepdims=True) - matrix
    maximum_regrets = regret.max(axis=1)

    return {
        "probabilities": probs,
        "expected_values": expected_values,
        "worst_payoffs": worst_payoffs,
        "best_payoffs": best_payoffs,
        "regret": regret,
        "maximum_regrets": maximum_regrets,
        "emv_ranks": _rank(expected_values, higher_is_better=True),
        "maximin_ranks": _rank(worst_payoffs, higher_is_better=True),
        "maximax_ranks": _rank(best_payoffs, higher_is_better=True),
        "minimax_regret_ranks": _rank(maximum_regrets, higher_is_better=False),
    }
