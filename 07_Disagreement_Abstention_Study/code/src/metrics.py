"""Disagreement, error-detection and selective-abstention metrics.

Input convention: probs is an (n_examples, n_models) array of P(deceptive).
All error scores are oriented so HIGHER = more likely wrong.
"""
import numpy as np


def _check(probs):
    p = np.asarray(probs, dtype=float)
    assert p.ndim == 2, "probs must be (n_examples, n_models)"
    assert np.all((p >= 0) & (p <= 1)), "probabilities must be in [0, 1]"
    return p


def ensemble_prob(probs):
    return _check(probs).mean(axis=1)


def ensemble_pred(probs):
    return (ensemble_prob(probs) >= 0.5).astype(int)


# --- disagreement scores -------------------------------------------------
def vote_disagreement(probs):
    p = _check(probs)
    votes = (p >= 0.5).astype(int)
    share_pos = votes.mean(axis=1)
    return 1.0 - np.maximum(share_pos, 1.0 - share_pos)


def prob_variance(probs):
    return _check(probs).var(axis=1)


def pairwise_js(probs):
    """Mean pairwise Jensen-Shannon divergence (bits, 0..1)."""
    p = _check(probs)
    n, k = p.shape
    dist = np.stack([1 - p, p], axis=2)  # n, k, 2
    out = np.zeros(n)
    pairs = 0
    for i in range(k):
        for j in range(i + 1, k):
            a, b = dist[:, i], dist[:, j]
            m = 0.5 * (a + b)
            def kl(x, y):
                x = np.clip(x, 1e-12, 1); y = np.clip(y, 1e-12, 1)
                return np.sum(x * np.log2(x / y), axis=1)
            out += 0.5 * kl(a, m) + 0.5 * kl(b, m)
            pairs += 1
    return out / max(pairs, 1)


# --- confidence baselines (higher = more likely wrong) -------------------
def one_minus_msp(probs):
    m = ensemble_prob(probs)
    return 1.0 - np.maximum(m, 1.0 - m)


def entropy_score(probs):
    m = np.clip(ensemble_prob(probs), 1e-12, 1 - 1e-12)
    return -(m * np.log2(m) + (1 - m) * np.log2(1 - m))


# --- selective prediction -------------------------------------------------
def risk_coverage(y_true, y_pred, error_score):
    """Return (coverage, selective_risk) arrays sorted by increasing score.

    Answer the lowest-error-score examples first; coverage grows 1/n..1.
    """
    y_true, y_pred = np.asarray(y_true), np.asarray(y_pred)
    order = np.argsort(np.asarray(error_score), kind="stable")
    errors = (y_pred[order] != y_true[order]).astype(float)
    cum_errors = np.cumsum(errors)
    counts = np.arange(1, len(errors) + 1)
    return counts / len(errors), cum_errors / counts


def aurc(y_true, y_pred, error_score):
    """Area under risk-coverage curve (lower is better)."""
    cov, risk = risk_coverage(y_true, y_pred, error_score)
    trapz = getattr(np, "trapezoid", None) or np.trapz
    return float(trapz(risk, cov))


def selective_risk_at_coverage(y_true, y_pred, error_score, coverage=0.9):
    cov, risk = risk_coverage(y_true, y_pred, error_score)
    idx = min(int(np.ceil(coverage * len(cov))) - 1, len(cov) - 1)
    return float(risk[idx])


def threshold_for_coverage(error_score_val, coverage=0.9):
    """Threshold from SOURCE validation scores only. Never fit on target."""
    return float(np.quantile(np.asarray(error_score_val), coverage))


def apply_threshold(y_true, y_pred, error_score, threshold):
    """Return (achieved_coverage, selective_risk) on target data."""
    keep = np.asarray(error_score) <= threshold
    if keep.sum() == 0:
        return 0.0, float("nan")
    risk = float(np.mean(np.asarray(y_pred)[keep] != np.asarray(y_true)[keep]))
    return float(keep.mean()), risk
