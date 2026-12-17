"""Benchmark validation against Rago et al. (2026) Tables 8-10.

Implements Equation (12) in `docs/formulation_and_rules.md`: relative errors
(epsilon_P, epsilon_Q, epsilon_S), Spearman rank correlation, and within-group
rank-order consistency across all 16 scenarios.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any
import pandas as pd
from scipy.stats import spearmanr


def validate_against_benchmark(sim_df: pd.DataFrame, benchmark_csv: str | Path) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Join simulated results with Rago et al. (2026) benchmark and evaluate errors/ranks."""
    ref_df = pd.read_csv(benchmark_csv)
    merged = sim_df.merge(ref_df, on="case", how="inner")
    if merged.empty:
        raise ValueError("No overlapping cases found when validating against benchmark.")

    merged["err_p_pct"] = ((merged["p_loss_kwh"] - merged["p_loss_ref_kwh"]) / merged["p_loss_ref_kwh"] * 100.0).round(2)
    merged["err_q_pct"] = ((merged["q_loss_kvarh"] - merged["q_loss_ref_kvarh"]) / merged["q_loss_ref_kvarh"] * 100.0).round(2)
    merged["err_s_pct"] = ((merged["s_loss_kvah"] - merged["s_loss_ref_kvah"]) / merged["s_loss_ref_kvah"] * 100.0).round(2)

    rho_s, pval_s = spearmanr(merged["s_loss_kvah"], merged["s_loss_ref_kvah"])
    rho_p, pval_p = spearmanr(merged["p_loss_kwh"], merged["p_loss_ref_kwh"])

    # Check rank-order consistency inside each scenario family
    groups = {
        "Case 2": ["Case 2.1", "Case 2.2", "Case 2.3"],
        "Case 3": ["Case 3.1", "Case 3.2", "Case 3.3"],
        "Case 4.1": ["Case 4.1.1", "Case 4.1.2", "Case 4.1.3"],
        "Case 4.2": ["Case 4.2.1", "Case 4.2.2", "Case 4.2.3"],
        "Case 4.3": ["Case 4.3.1", "Case 4.3.2", "Case 4.3.3"],
    }
    group_checks: dict[str, bool] = {}
    idx_df = merged.set_index("case")
    for gname, cases in groups.items():
        if all(c in idx_df.index for c in cases):
            sim_order = sorted(cases, key=lambda c: idx_df.loc[c, "s_loss_kvah"])
            ref_order = sorted(cases, key=lambda c: idx_df.loc[c, "s_loss_ref_kvah"])
            group_checks[gname] = (sim_order == ref_order)

    summary = {
        "n_cases": int(len(merged)),
        "spearman_rho_s": round(float(rho_s), 4),
        "spearman_p_s": float(pval_s),
        "spearman_rho_p": round(float(rho_p), 4),
        "spearman_p_p": float(pval_p),
        "mean_abs_err_s_pct": round(float(merged["err_s_pct"].abs().mean()), 2),
        "max_abs_err_s_pct": round(float(merged["err_s_pct"].abs().max()), 2),
        "group_rank_consistency": group_checks,
        "all_groups_rank_consistent": bool(group_checks) and all(group_checks.values()),
    }
    return merged, summary
