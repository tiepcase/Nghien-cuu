"""Grid performance metrics and relative scenario deltas.

Implements Equations (7)-(11) in `docs/formulation_and_rules.md`.
"""

from __future__ import annotations

from typing import Any
import numpy as np
import pandas as pd


def compute_scenario_metrics(sim_res: dict[str, Any], voltage_min_limit: float = 0.95) -> dict[str, Any]:
    """Compute scalar loss, TVD_ave, minimum bus voltage, and peak substation power."""
    v_24h = np.asarray(sim_res["v_24h"], dtype=float)
    sub_p_kw = np.asarray(sim_res["sub_p_kw"], dtype=float)
    if v_24h.ndim != 2:
        raise ValueError("v_24h must be a 2D array (hours x buses).")

    # Eq. (9)-(10): balanced 3-phase TVD summed over 33 buses and averaged over 24 hours
    tvd_hourly = np.sum(np.abs(v_24h - 1.0), axis=1)
    tvd_ave_pu = float(np.mean(tvd_hourly))

    min_idx = int(np.argmin(v_24h))
    min_hour_idx, min_bus_idx = divmod(min_idx, v_24h.shape[1])
    v_min_pu = float(v_24h[min_hour_idx, min_bus_idx])
    p_max_sub_kw = float(np.max(sub_p_kw))

    return {
        "case": sim_res["case"],
        "group": sim_res["group"],
        "ref_case": sim_res["ref_case"],
        "bess_sched": sim_res["bess_sched"],
        "p_loss_kwh": round(float(sim_res["p_loss_kwh"]), 2),
        "q_loss_kvarh": round(float(sim_res["q_loss_kvarh"]), 2),
        "s_loss_kvah": round(float(sim_res["s_loss_kvah"]), 2),
        "tvd_ave_pu": round(tvd_ave_pu, 5),
        "v_min_pu": round(v_min_pu, 4),
        "v_min_bus": int(min_bus_idx + 1),
        "v_min_hour": int(min_hour_idx + 1),
        "v_violation_095": bool(v_min_pu < voltage_min_limit),
        "p_max_sub_kw": round(p_max_sub_kw, 2),
    }


def add_relative_deltas(df: pd.DataFrame, case1_row: dict[str, Any] | None = None) -> pd.DataFrame:
    """Attach relative percentage changes (Eq. 8) against each scenario's ref_case and Case 1."""
    out = df.copy()
    lookup = out.set_index("case").to_dict(orient="index")
    if case1_row is not None and "Case 1" not in lookup:
        lookup["Case 1"] = case1_row

    dp, dq, ds, dtvd, ds_c1 = [], [], [], [], []
    base1 = lookup.get("Case 1")
    for row in out.itertuples(index=False):
        ref = lookup.get(row.ref_case)
        if ref is None or row.case == row.ref_case:
            dp.append(0.0)
            dq.append(0.0)
            ds.append(0.0)
            dtvd.append(0.0)
        else:
            dp.append(round((row.p_loss_kwh - ref["p_loss_kwh"]) / ref["p_loss_kwh"] * 100.0, 2))
            dq.append(round((row.q_loss_kvarh - ref["q_loss_kvarh"]) / ref["q_loss_kvarh"] * 100.0, 2))
            ds.append(round((row.s_loss_kvah - ref["s_loss_kvah"]) / ref["s_loss_kvah"] * 100.0, 2))
            dtvd.append(round((row.tvd_ave_pu - ref["tvd_ave_pu"]) / ref["tvd_ave_pu"] * 100.0, 2))
        if base1 is None or row.case == "Case 1":
            ds_c1.append(0.0)
        else:
            ds_c1.append(round((row.s_loss_kvah - base1["s_loss_kvah"]) / base1["s_loss_kvah"] * 100.0, 2))

    out["delta_p_pct"] = dp
    out["delta_q_pct"] = dq
    out["delta_s_pct"] = ds
    out["delta_tvd_pct"] = dtvd
    out["delta_s_vs_case1_pct"] = ds_c1
    return out
