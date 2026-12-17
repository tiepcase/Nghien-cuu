"""Q1 publication-grade plotting and table rendering helpers (`main_paper_plots.py`).

All figures save simultaneously as vector `.pdf` and 300 DPI `.png` in `results/figures/`.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from mpl_toolkits.axes_grid1.inset_locator import inset_axes
import numpy as np
import pandas as pd

# Global Q1 journal typography & styling
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.0,
        "figure.dpi": 150,
        "savefig.dpi": 300,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def _save_fig(fig: plt.Figure, out_dir: Path, stem: str) -> tuple[Path, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    pdf_path = out_dir / f"{stem}.pdf"
    png_path = out_dir / f"{stem}.png"
    fig.savefig(pdf_path, bbox_inches="tight")
    fig.savefig(png_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return pdf_path, png_path


# ---------------------------------------------------------------------------
# Table Display Helpers (keep Notebook code cells <= 10 lines)
# ---------------------------------------------------------------------------
def show_system_params_table(root_dir: str | Path) -> pd.DataFrame:
    """Return zonal load and system parameter summary table for Section 4.1."""
    root = Path(root_dir)
    zone_df = pd.read_csv(root / "results" / "processed_metrics" / "sec_1" / "system_zone_summary.csv")
    return zone_df


def show_input_profile_stats_table(root_dir: str | Path) -> pd.DataFrame:
    """Return 24-hour input profile statistics table for Section 4.1."""
    root = Path(root_dir)
    return pd.read_csv(root / "results" / "processed_metrics" / "sec_1" / "input_profile_stats.csv")


def show_main_results_table(root_dir: str | Path) -> pd.DataFrame:
    """Return full 16-scenario simulation metrics table for Section 4.2."""
    root = Path(root_dir)
    cols = [
        "case",
        "ref_case",
        "bess_sched",
        "p_loss_kwh",
        "delta_p_pct",
        "q_loss_kvarh",
        "delta_q_pct",
        "s_loss_kvah",
        "delta_s_pct",
        "tvd_ave_pu",
        "delta_tvd_pct",
        "v_min_pu",
        "v_min_bus",
        "p_max_sub_kw",
        "framework_version",
    ]
    df = pd.read_csv(root / "results" / "processed_metrics" / "sec_4" / "all_16_cases_metrics.csv")
    return df[cols]


def show_benchmark_error_table(root_dir: str | Path) -> pd.DataFrame:
    """Return benchmark error table against Rago et al. (2026)."""
    root = Path(root_dir)
    cols = [
        "case",
        "p_loss_kwh",
        "p_loss_ref_kwh",
        "err_p_pct",
        "q_loss_kvarh",
        "q_loss_ref_kvarh",
        "err_q_pct",
        "s_loss_kvah",
        "s_loss_ref_kvah",
        "err_s_pct",
        "framework_version",
    ]
    df = pd.read_csv(root / "results" / "processed_metrics" / "sec_4" / "benchmark_comparison_rago2026.csv")
    return df[cols]


def show_ablation_sensitivity_table(root_dir: str | Path, kind: str = "ablation") -> pd.DataFrame:
    """Return ablation or sensitivity results table for Section 4.4."""
    root = Path(root_dir)
    sec5 = root / "results" / "processed_metrics" / "sec_5"
    if kind == "ablation":
        df = pd.read_csv(sec5 / "ablation_capacitance.csv")
        return df[["ablation_id", "case", "p_loss_kwh", "q_loss_kvarh", "s_loss_kvah", "err_q_pct", "err_s_pct", "framework_version"]]
    df = pd.read_csv(sec5 / "sensitivity_evcs_wind_bess.csv")
    return df[["sweep_param", "sweep_value", "case", "p_loss_kwh", "s_loss_kvah", "tvd_ave_pu", "v_min_pu", "v_violation_095"]]


# ---------------------------------------------------------------------------
# Figure 01: 24-Hour Input Profiles
# ---------------------------------------------------------------------------
def plot_fig01_input_profiles(root_dir: str | Path, show: bool = False) -> tuple[Path, Path]:
    """Fig 01: 3-panel 24h input profiles (Base Loads, EVCS, Wind_PU & BESS)."""
    root = Path(root_dir)
    df = pd.read_csv(root / "data" / "processed" / "loadshapes_24h.csv")
    h = df["hour"]

    fig, axes = plt.subplots(1, 3, figsize=(14.5, 4.0))

    # (a) Base Loads
    ax = axes[0]
    ax.plot(h, df["LS_Comm"], "o-", lw=1.6, ms=3.5, color="#1f77b4", label="Commercial (LS_Comm)")
    ax.plot(h, df["LS_Ind"], "s-", lw=1.6, ms=3.5, color="#ff7f0e", label="Industrial (LS_Ind)")
    ax.plot(h, df["LS_Res"], "^-", lw=1.6, ms=3.5, color="#2ca02c", label="Residential (LS_Res)")
    ax.set_title("(a) Base Load Profiles (24h)")
    ax.set_xlabel("Hour of Day (h)")
    ax.set_ylabel("Normalized Load Multiplier (p.u.)")
    ax.set_xlim(1, 24)
    ax.set_ylim(0.45, 1.08)
    ax.set_xticks(range(2, 25, 2))
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="lower right", frameon=True)

    # (b) EVCS Profiles
    ax = axes[1]
    ax.plot(h, df["EV_Comm"], "o-", lw=1.6, ms=3.5, color="#1f77b4", label="EV_Comm (Peak 11h)")
    ax.plot(h, df["EV_Ind"], "s-", lw=1.6, ms=3.5, color="#ff7f0e", label="EV_Ind (Peaks 1h, 9h, 17h)")
    ax.plot(h, df["EV_Res"], "^-", lw=1.6, ms=3.5, color="#2ca02c", label="EV_Res (Peak 19h)")
    ax.set_title("(b) EVCS Charging Profiles (24h)")
    ax.set_xlabel("Hour of Day (h)")
    ax.set_ylabel("Charging Multiplier (p.u.)")
    ax.set_xlim(1, 24)
    ax.set_ylim(-0.05, 1.24)
    ax.set_xticks(range(2, 25, 2))
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="upper center", frameon=True)

    # (c) Wind_PU and BESS Schedules
    ax = axes[2]
    ax.step(h, df["BESS_12D_12C"], where="mid", lw=1.6, color="#d62728", label="BESS 12D-12C (+Dis/-Chg)")
    ax.step(h, df["BESS_12C_12D"], where="mid", lw=1.6, color="#1f77b4", label="BESS 12C-12D (-Chg/+Dis)")
    ax.step(h, df["BESS_4D_4C_3X"], where="mid", lw=1.6, ls="--", color="#ff7f0e", label="BESS 4D-4C-3X")
    ax.plot(h, df["Wind_PU"], "D-", lw=1.8, ms=3.5, color="#2ca02c", label="Calibrated Wind_PU")
    ax.axhline(0.0, color="#444444", lw=0.8, ls=":")
    ax.set_title("(c) Wind_PU & BESS Dispatch Schedules")
    ax.set_xlabel("Hour of Day (h)")
    ax.set_ylabel("Normalized Power (p.u.)")
    ax.set_xlim(1, 24)
    ax.set_ylim(-0.60, 0.36)
    ax.set_xticks(range(2, 25, 2))
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="lower right", fontsize=7.3, frameon=True)

    fig.tight_layout()
    paths = _save_fig(fig, root / "results" / "figures", "fig01_input_profiles")
    if show:
        from IPython.display import Image, display  # pragma: no cover
        display(Image(filename=str(paths[1])))
    return paths


# ---------------------------------------------------------------------------
# Figure 02: Apparent Loss Comparison & Rago 2026 Error
# ---------------------------------------------------------------------------
def plot_fig02_losses_and_benchmark(root_dir: str | Path, show: bool = False) -> tuple[Path, Path]:
    """Fig 02: 2-panel S_loss comparison vs Rago et al. (2026) and relative error."""
    root = Path(root_dir)
    df = pd.read_csv(root / "results" / "processed_metrics" / "sec_4" / "benchmark_comparison_rago2026.csv")
    x = np.arange(len(df))
    w = 0.38

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(13.5, 7.2), sharex=True, gridspec_kw={"height_ratios": [1.3, 1.0]})

    ax1.bar(x - w / 2, df["s_loss_kvah"], width=w, color="#1f77b4", label="Simulated v2.0 (OpenDSS C1=3.4 nF/km)")
    ax1.bar(x + w / 2, df["s_loss_ref_kvah"], width=w, color="#ff7f0e", label="Rago et al. (2026) Benchmark")
    ax1.set_ylabel("24h Apparent Loss S_loss (kVAh)")
    ax1.set_title("(a) 24-Hour Apparent Energy Loss across 16 Scenarios: Simulated vs. Rago et al. (2026)")
    ax1.set_ylim(1400, 1980)
    ax1.grid(True, axis="y", ls="--", alpha=0.35)
    ax1.legend(loc="upper right", frameon=True)

    ax2.plot(x, df["err_s_pct"], "o-", lw=1.7, ms=5, color="#2ca02c", label="S_loss Error ε_S (%)")
    ax2.plot(x, df["err_p_pct"], "s--", lw=1.3, ms=4, color="#1f77b4", alpha=0.85, label="P_loss Error ε_P (%)")
    ax2.plot(x, df["err_q_pct"], "^:", lw=1.3, ms=4, color="#d62728", alpha=0.85, label="Q_loss Error ε_Q (%)")
    ax2.axhline(0.0, color="#333333", lw=0.9)
    ax2.axhspan(-5.0, 5.0, color="#2ca02c", alpha=0.08, label="±5% Reference Band")
    ax2.set_ylabel("Relative Error ε (%)")
    ax2.set_title("(b) Relative Percentage Errors against Rago et al. (2026)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(df["case"], rotation=32, ha="right")
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(loc="upper left", ncol=2, frameon=True)

    fig.tight_layout()
    paths = _save_fig(fig, root / "results" / "figures", "fig02_losses_and_benchmark")
    if show:
        from IPython.display import Image, display  # pragma: no cover
        display(Image(filename=str(paths[1])))
    return paths


# ---------------------------------------------------------------------------
# Figure 03: TVD Comparison Across Scenario Groups
# ---------------------------------------------------------------------------
def plot_fig03_tvd_comparison(root_dir: str | Path, show: bool = False) -> tuple[Path, Path]:
    """Fig 03: Average Total Voltage Deviation (TVD_ave) across all 16 cases."""
    root = Path(root_dir)
    df = pd.read_csv(root / "results" / "processed_metrics" / "sec_4" / "all_16_cases_metrics.csv")
    x = np.arange(len(df))
    palette = {
        "Base": "#4d4d4d",
        "Case 2 (EVCS)": "#d62728",
        "Case 3 (WTDG)": "#2ca02c",
        "Case 4.1 (2x WTDG+BESS)": "#1f77b4",
        "Case 4.2 (7x WTDG+BESS)": "#ff7f0e",
        "Case 4.3 (14x WTDG+BESS)": "#9467bd",
    }
    colors = [palette.get(g, "#1f77b4") for g in df["group"]]

    fig, ax = plt.subplots(figsize=(13.0, 4.6))
    bars = ax.bar(x, df["tvd_ave_pu"], color=colors, width=0.65, edgecolor="#222222", linewidth=0.5)
    ax.axhline(float(df.loc[df["case"] == "Case 1", "tvd_ave_pu"].iloc[0]), color="#333333", ls="--", lw=1.1, label="Case 1 Baseline (0.9240 p.u.)")
    for idx, bar in enumerate(bars):
        val = df["tvd_ave_pu"].iloc[idx]
        ax.text(bar.get_x() + bar.get_width() / 2, val + 0.002, f"{val:.4f}", ha="center", va="bottom", fontsize=7.0, rotation=45)

    ax.set_title("24-Hour Average Total Voltage Deviation (TVD_ave) across All 16 Scenarios (v2.0)")
    ax.set_ylabel("TVD_ave (p.u.)")
    ax.set_ylim(0.88, 1.01)
    ax.set_xticks(x)
    ax.set_xticklabels(df["case"], rotation=32, ha="right")
    ax.grid(True, axis="y", ls="--", alpha=0.35)
    ax.legend(loc="upper right", frameon=True)

    fig.tight_layout()
    paths = _save_fig(fig, root / "results" / "figures", "fig03_tvd_comparison")
    if show:
        from IPython.display import Image, display  # pragma: no cover
        display(Image(filename=str(paths[1])))
    return paths


# ---------------------------------------------------------------------------
# Figure 04: 24-Hour Bus 18 Voltage Trajectory
# ---------------------------------------------------------------------------
def plot_fig04_bus18_voltage_24h(root_dir: str | Path, show: bool = False) -> tuple[Path, Path]:
    """Fig 04: 5-panel 24h voltage trajectory at Bus 18 across all 16 cases."""
    root = Path(root_dir)
    df = pd.read_csv(root / "results" / "processed_metrics" / "sec_4" / "bus18_voltage_24h.csv")
    groups = _scenario_groups_spec()

    fig = plt.figure(figsize=(15.5, 7.8))
    gs = GridSpec(2, 6, figure=fig)
    positions = [gs[0, 0:2], gs[0, 2:4], gs[0, 4:6], gs[1, 1:3], gs[1, 3:5]]

    for pos, grp in zip(positions, groups):
        ax = fig.add_subplot(pos)
        for cname, label, color, ls, mk in grp["cases"]:
            sub = df[df["case"] == cname].sort_values("hour")
            ax.plot(sub["hour"], sub["v_bus18_pu"], linestyle=ls, marker=mk, ms=3.0, lw=1.4, color=color, label=label)
        ax.axhline(0.95, color="red", ls=":", lw=1.1, label="0.95 p.u. Limit")
        ax.set_title(grp["title_v18"], fontsize=9.2)
        ax.set_xlabel("Hour (h)")
        ax.set_ylabel("Bus 18 Voltage (p.u.)")
        ax.set_xlim(1, 24)
        ax.set_ylim(0.935, 0.985)
        ax.set_xticks(range(2, 25, 4))
        ax.grid(True, ls="--", alpha=0.35)
        ax.legend(fontsize=7.0, loc="lower left", frameon=True)

    fig.tight_layout()
    paths = _save_fig(fig, root / "results" / "figures", "fig04_bus18_voltage_24h")
    if show:
        from IPython.display import Image, display  # pragma: no cover
        display(Image(filename=str(paths[1])))
    return paths


# ---------------------------------------------------------------------------
# Figure 05: 33-Bus 24h Mean Voltage Profile with Inset Zoom (Buses 10-18)
# ---------------------------------------------------------------------------
def plot_fig05_voltage_profile_33bus(root_dir: str | Path, show: bool = False) -> tuple[Path, Path]:
    """Fig 05: 5-panel 33-bus mean voltage profile with Buses 10-18 inset zoom."""
    root = Path(root_dir)
    df = pd.read_csv(root / "results" / "processed_metrics" / "sec_4" / "bus33_mean_voltage.csv")
    groups = _scenario_groups_spec()

    fig = plt.figure(figsize=(15.8, 8.2))
    gs = GridSpec(2, 6, figure=fig)
    positions = [gs[0, 0:2], gs[0, 2:4], gs[0, 4:6], gs[1, 1:3], gs[1, 3:5]]

    for pos, grp in zip(positions, groups):
        ax = fig.add_subplot(pos)
        axins = inset_axes(ax, width="40%", height="38%", loc="upper right", borderpad=1.2)
        for cname, label, color, ls, mk in grp["cases"]:
            sub = df[df["case"] == cname].sort_values("bus")
            ax.plot(sub["bus"], sub["v_mean_24h_pu"], linestyle=ls, marker=mk, ms=3.0, lw=1.35, color=color, label=label)
            zoom = sub[(sub["bus"] >= 10) & (sub["bus"] <= 18)]
            axins.plot(zoom["bus"], zoom["v_mean_24h_pu"], linestyle=ls, marker=mk, ms=2.6, lw=1.2, color=color)

        ax.axhline(0.95, color="red", ls=":", lw=1.1, label="0.95 p.u. Limit")
        ax.set_ylim(0.948, 1.002)
        ax.set_xlim(0.5, 33.5)
        ax.set_xticks(range(1, 34, 2))
        ax.set_title(grp["title_33bus"], fontsize=9.2)
        ax.set_xlabel("Bus Index")
        ax.set_ylabel("24h Mean Voltage (p.u.)")
        ax.grid(True, ls="--", alpha=0.35)
        ax.legend(fontsize=7.0, loc="lower left", frameon=True)

        axins.set_xlim(9.8, 18.2)
        axins.set_ylim(0.9535, 0.9625)
        axins.set_xticks([10, 12, 14, 16, 18])
        axins.tick_params(labelsize=6.5)
        axins.grid(True, ls=":", alpha=0.4)
        axins.set_title("Zoom Buses 10–18", fontsize=7.0, pad=2)

    fig.tight_layout()
    paths = _save_fig(fig, root / "results" / "figures", "fig05_voltage_profile_33bus")
    if show:
        from IPython.display import Image, display  # pragma: no cover
        display(Image(filename=str(paths[1])))
    return paths


# ---------------------------------------------------------------------------
# Figure 06: 32-Branch Active Power Losses
# ---------------------------------------------------------------------------
def plot_fig06_branch_losses(root_dir: str | Path, show: bool = False) -> tuple[Path, Path]:
    """Fig 06: 2-panel branch active loss distribution (all 32 lines + top 12 critical)."""
    root = Path(root_dir)
    df = pd.read_csv(root / "results" / "processed_metrics" / "sec_4" / "branch_losses_32.csv")
    key_cases = [
        ("Case 1", "#4d4d4d"),
        ("Case 2.3", "#d62728"),
        ("Case 3.1", "#2ca02c"),
        ("Case 4.1.2", "#1f77b4"),
        ("Case 4.2.2", "#ff7f0e"),
        ("Case 4.3.3", "#9467bd"),
    ]

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(13.5, 7.5))
    x = np.arange(len(df))
    for cname, col in key_cases:
        ax1.plot(x, df[cname], "o-", ms=3.2, lw=1.35, color=col, label=cname)
    ax1.set_title("(a) 24-Hour Active Power Losses across All 32 Distribution Lines (L1–L32)")
    ax1.set_ylabel("Branch P_loss (kWh)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(df["line_id"], rotation=45, ha="right")
    ax1.grid(True, ls="--", alpha=0.35)
    ax1.legend(ncol=3, loc="upper right", frameon=True)

    # Top 12 highest-loss branches in Case 2.3
    top12 = df.sort_values("Case 2.3", ascending=False).head(12)
    x2 = np.arange(len(top12))
    bw = 0.13
    for idx, (cname, col) in enumerate(key_cases):
        offset = (idx - (len(key_cases) - 1) / 2) * bw
        ax2.bar(x2 + offset, top12[cname], width=bw, color=col, label=cname)
    ax2.set_title("(b) Top 12 Highest-Loss Branches under Peak EVCS & Mitigation Scenarios")
    ax2.set_xlabel("Distribution Branch ID")
    ax2.set_ylabel("Branch P_loss (kWh)")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(top12["line_id"])
    ax2.grid(True, axis="y", ls="--", alpha=0.35)
    ax2.legend(ncol=3, loc="upper right", frameon=True)

    fig.tight_layout()
    paths = _save_fig(fig, root / "results" / "figures", "fig06_branch_losses")
    if show:
        from IPython.display import Image, display  # pragma: no cover
        display(Image(filename=str(paths[1])))
    return paths


# ---------------------------------------------------------------------------
# Figure 07: Ablation & Multi-Parameter Sensitivity
# ---------------------------------------------------------------------------
def plot_fig07_ablation_sensitivity(root_dir: str | Path, show: bool = False) -> tuple[Path, Path]:
    """Fig 07: 3-panel Q1 ablation (C1/C0) and EVCS/Wind/BESS sensitivity analysis."""
    root = Path(root_dir)
    sec5 = root / "results" / "processed_metrics" / "sec_5"
    ab_df = pd.read_csv(sec5 / "ablation_capacitance.csv")
    sw_df = pd.read_csv(sec5 / "sensitivity_evcs_wind_bess.csv")

    fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.4))

    # (a) Ablation on C1/C0 calibration
    ax = axes[0]
    cases = ["Case 1", "Case 2.3", "Case 3.1", "Case 4.1.2"]
    x = np.arange(len(cases))
    bw = 0.25
    variants = [
        ("v1_default_c1", "v1.0 Default C1", "#d62728"),
        ("v2_calibrated_c1", "v2.0 Calibrated C1=3.4", "#1f77b4"),
        ("zero_c1", "Ablation C1=0", "#7f7f7f"),
    ]
    for idx, (vid, lbl, col) in enumerate(variants):
        sub = ab_df[ab_df["ablation_id"] == vid].set_index("case").loc[cases]
        ax.bar(x + (idx - 1) * bw, sub["q_loss_kvarh"], width=bw, color=col, label=lbl)
    rago_q = ab_df[ab_df["ablation_id"] == "v2_calibrated_c1"].set_index("case").loc[cases]["q_loss_ref_kvarh"]
    ax.plot(x, rago_q, "ko--", lw=1.4, ms=5, label="Rago et al. (2026)")
    ax.set_title("(a) Line Capacitance Ablation (Q_loss)")
    ax.set_ylabel("24h Reactive Loss Q_loss (kVARh)")
    ax.set_ylim(0, 1360)
    ax.set_xticks(x)
    ax.set_xticklabels(cases, rotation=15)
    ax.grid(True, axis="y", ls="--", alpha=0.35)
    ax.legend(fontsize=7.2, loc="upper left", frameon=True)

    # (b) EVCS & Wind Scaling Sensitivity on S_loss
    ax = axes[1]
    ev_sub = sw_df[sw_df["sweep_param"] == "evcs_scale"]
    for cname, col, mk in [("Case 2.3", "#d62728", "o"), ("Case 3.1", "#2ca02c", "s"), ("Case 4.1.2", "#1f77b4", "^")]:
        c_df = ev_sub[ev_sub["case"] == cname].sort_values("sweep_value")
        ax.plot(c_df["sweep_value"], c_df["s_loss_kvah"], marker=mk, lw=1.6, color=col, label=f"EVCS Scale ({cname})")
    ax.axvline(1.0, color="#444444", ls=":", lw=1.0)
    ax.set_title("(b) EVCS Power Scaling Sensitivity")
    ax.set_xlabel("EVCS Rated Power Multiplier (× 250 kW)")
    ax.set_ylabel("24h Apparent Loss S_loss (kVAh)")
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(fontsize=7.5, loc="upper left", frameon=True)

    # (c) BESS Power Ratio Sensitivity
    ax = axes[2]
    b_sub = sw_df[sw_df["sweep_param"] == "bess_ratio"]
    for cname, lbl, col, mk in [
        ("Case 4.1.1", "12D-12C (Case 4.1.1)", "#e15759", "o"),
        ("Case 4.1.2", "12C-12D (Case 4.1.2)", "#1f77b4", "s"),
        ("Case 4.1.3", "4D-4C-3X (Case 4.1.3)", "#ff7f0e", "^"),
    ]:
        c_df = b_sub[b_sub["case"] == cname].sort_values("sweep_value")
        ax.plot(c_df["sweep_value"] * 100.0, c_df["s_loss_kvah"], marker=mk, lw=1.6, color=col, label=lbl)
    ax.axvline(30.0, color="#444444", ls=":", lw=1.0, label="Nominal Ratio (30%)")
    ax.set_title("(c) BESS-to-WTDG Power Ratio Sensitivity")
    ax.set_xlabel("BESS Power Ratio (% of WTDG)")
    ax.set_ylabel("24h Apparent Loss S_loss (kVAh)")
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(fontsize=7.3, loc="upper left", frameon=True)

    fig.tight_layout()
    paths = _save_fig(fig, root / "results" / "figures", "fig07_ablation_sensitivity")
    if show:
        from IPython.display import Image, display  # pragma: no cover
        display(Image(filename=str(paths[1])))
    return paths


def _scenario_groups_spec() -> list[dict[str, Any]]:
    return [
        {
            "title_v18": "(a) Bus 18 Voltage – Case 1 & Case 2 (EVCS)",
            "title_33bus": "(a) 33-Bus Profile – Case 1 & Case 2 (EVCS)",
            "cases": [
                ("Case 1", "Case 1 (Base)", "#222222", "--", "o"),
                ("Case 2.1", "Case 2.1 (3 EVCS)", "#1f77b4", "-", "s"),
                ("Case 2.2", "Case 2.2 (6 EVCS)", "#ff7f0e", "-", "^"),
                ("Case 2.3", "Case 2.3 (9 EVCS)", "#d62728", "-", "d"),
            ],
        },
        {
            "title_v18": "(b) Bus 18 Voltage – Case 3 (WTDG)",
            "title_33bus": "(b) 33-Bus Profile – Case 3 (WTDG)",
            "cases": [
                ("Case 2.3", "Case 2.3 (No WTDG)", "#d62728", "--", "o"),
                ("Case 3.1", "Case 3.1 (2×700 kW)", "#2ca02c", "-", "s"),
                ("Case 3.2", "Case 3.2 (7×200 kW)", "#1f77b4", "-", "^"),
                ("Case 3.3", "Case 3.3 (14×100 kW)", "#9467bd", "-", "d"),
            ],
        },
        {
            "title_v18": "(c) Bus 18 Voltage – Case 4.1 (2 Clusters)",
            "title_33bus": "(c) 33-Bus Profile – Case 4.1 (2 Clusters)",
            "cases": [
                ("Case 3.1", "Case 3.1 (No BESS)", "#2ca02c", "--", "o"),
                ("Case 4.1.1", "Case 4.1.1 (12D-12C)", "#e15759", "-", "s"),
                ("Case 4.1.2", "Case 4.1.2 (12C-12D)", "#1f77b4", "-", "^"),
                ("Case 4.1.3", "Case 4.1.3 (4D-4C-3X)", "#f28e2b", "-", "d"),
            ],
        },
        {
            "title_v18": "(d) Bus 18 Voltage – Case 4.2 (7 Clusters)",
            "title_33bus": "(d) 33-Bus Profile – Case 4.2 (7 Clusters)",
            "cases": [
                ("Case 3.2", "Case 3.2 (No BESS)", "#2ca02c", "--", "o"),
                ("Case 4.2.1", "Case 4.2.1 (12D-12C)", "#e15759", "-", "s"),
                ("Case 4.2.2", "Case 4.2.2 (12C-12D)", "#1f77b4", "-", "^"),
                ("Case 4.2.3", "Case 4.2.3 (4D-4C-3X)", "#f28e2b", "-", "d"),
            ],
        },
        {
            "title_v18": "(e) Bus 18 Voltage – Case 4.3 (14 Clusters)",
            "title_33bus": "(e) 33-Bus Profile – Case 4.3 (14 Clusters)",
            "cases": [
                ("Case 3.3", "Case 3.3 (No BESS)", "#2ca02c", "--", "o"),
                ("Case 4.3.1", "Case 4.3.1 (12D-12C)", "#e15759", "-", "s"),
                ("Case 4.3.2", "Case 4.3.2 (12C-12D)", "#1f77b4", "-", "^"),
                ("Case 4.3.3", "Case 4.3.3 (4D-4C-3X)", "#f28e2b", "-", "d"),
            ],
        },
    ]


def generate_all_main_figures(root_dir: str | Path) -> list[tuple[Path, Path]]:
    """Generate all 7 publication figures in both PDF and 300 DPI PNG."""
    return [
        plot_fig01_input_profiles(root_dir),
        plot_fig02_losses_and_benchmark(root_dir),
        plot_fig03_tvd_comparison(root_dir),
        plot_fig04_bus18_voltage_24h(root_dir),
        plot_fig05_voltage_profile_33bus(root_dir),
        plot_fig06_branch_losses(root_dir),
        plot_fig07_ablation_sensitivity(root_dir),
    ]
