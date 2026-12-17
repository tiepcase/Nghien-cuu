"""Supplementary & diagnostic plots (`supp_plots.py`).

Used in `notebooks/supplementary/supp_01..03` for pilot diagnosis and sensitivity sweeps.
"""

from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def plot_pilot_c1_diagnosis(root_dir: str | Path, show: bool = False) -> Path:
    """Compare Step 3 pilot v1.0 (default C1) vs v2.0 (calibrated C1=3.4) against Rago 2026."""
    root = Path(root_dir)
    v1 = pd.read_csv(root / "results" / "pilot_runs" / "pilot_v1_default_c1" / "pilot_metrics.csv")
    v2 = pd.read_csv(root / "results" / "pilot_runs" / "pilot_v2_calibrated_c1" / "pilot_metrics.csv")

    cases = v2["case"].tolist()
    x = np.arange(len(cases))
    bw = 0.26

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.2))
    ax1.bar(x - bw, v1["q_loss_kvarh"], width=bw, color="#d62728", label="Pilot v1.0 (Default C1)")
    ax1.bar(x, v2["q_loss_kvarh"], width=bw, color="#1f77b4", label="Pilot v2.0 (Calibrated C1=3.4)")
    ax1.bar(x + bw, v2["q_loss_ref_kvarh"], width=bw, color="#2ca02c", label="Rago et al. (2026)")
    ax1.set_title("(a) Pilot Diagnosis: 24h Reactive Loss Q_loss")
    ax1.set_ylabel("Q_loss (kVARh)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(cases)
    ax1.grid(True, axis="y", ls="--", alpha=0.35)
    ax1.legend(fontsize=8.0, frameon=True)

    ax2.plot(x, v1["err_q_pct"], "o-", lw=1.6, color="#d62728", label="v1.0 Q_loss Error (%)")
    ax2.plot(x, v2["err_q_pct"], "s-", lw=1.6, color="#1f77b4", label="v2.0 Q_loss Error (%)")
    ax2.plot(x, v2["err_s_pct"], "^--", lw=1.6, color="#2ca02c", label="v2.0 S_loss Error (%)")
    ax2.axhline(0.0, color="#333333", lw=0.9)
    ax2.axhspan(-5.0, 5.0, color="#2ca02c", alpha=0.08)
    ax2.set_title("(b) Relative Error Reduction after C1/C0 Calibration")
    ax2.set_ylabel("Relative Error (%)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(cases)
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(fontsize=8.0, frameon=True)

    out_dir = root / "results" / "figures" / "supp"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_png = out_dir / "supp_fig01_pilot_c1_diagnosis.png"
    fig.tight_layout()
    fig.savefig(out_png, dpi=300, bbox_inches="tight")
    plt.close(fig)
    if show:
        from IPython.display import Image, display  # pragma: no cover
        display(Image(filename=str(out_png)))
    return out_png


def plot_wind_and_vmin_sensitivity(root_dir: str | Path, show: bool = False) -> Path:
    """Plot Wind capacity factor sensitivity and V_min threshold crossing."""
    root = Path(root_dir)
    sw = pd.read_csv(root / "results" / "processed_metrics" / "sec_5" / "sensitivity_evcs_wind_bess.csv")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.2))

    w_sub = sw[sw["sweep_param"] == "wind_scale"]
    for cname, col, mk in [("Case 3.1", "#2ca02c", "o"), ("Case 4.1.2", "#1f77b4", "s")]:
        c_df = w_sub[w_sub["case"] == cname].sort_values("sweep_value")
        ax1.plot(c_df["sweep_value"], c_df["s_loss_kvah"], marker=mk, lw=1.6, color=col, label=cname)
    ax1.set_title("(a) Wind Output Multiplier Sensitivity on S_loss")
    ax1.set_xlabel("Wind_PU Multiplier (×)")
    ax1.set_ylabel("24h Apparent Loss S_loss (kVAh)")
    ax1.grid(True, ls="--", alpha=0.35)
    ax1.legend(frameon=True)

    ev_sub = sw[sw["sweep_param"] == "evcs_scale"]
    for cname, col, mk in [("Case 2.3", "#d62728", "o"), ("Case 3.1", "#2ca02c", "s"), ("Case 4.1.2", "#1f77b4", "^")]:
        c_df = ev_sub[ev_sub["case"] == cname].sort_values("sweep_value")
        ax2.plot(c_df["sweep_value"], c_df["v_min_pu"], marker=mk, lw=1.6, color=col, label=cname)
    ax2.axhline(0.95, color="red", ls=":", lw=1.2, label="0.95 p.u. Lower Limit")
    ax2.set_title("(b) Minimum Bus Voltage V_min under EVCS Scaling")
    ax2.set_xlabel("EVCS Power Multiplier (× 250 kW)")
    ax2.set_ylabel("Minimum Bus Voltage V_min (p.u.)")
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(frameon=True)

    out_dir = root / "results" / "figures" / "supp"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_png = out_dir / "supp_fig02_wind_vmin_sensitivity.png"
    fig.tight_layout()
    fig.savefig(out_png, dpi=300, bbox_inches="tight")
    plt.close(fig)
    if show:
        from IPython.display import Image, display  # pragma: no cover
        display(Image(filename=str(out_png)))
    return out_png
