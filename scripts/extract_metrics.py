"""Extract quantitative metrics from checkpoints and export CSV tables + run_summary.md.

Implements Step 4 metric extraction (Section 2.2) with mandatory `framework_version` tagging.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.evaluation.benchmark_validation import validate_against_benchmark
from src.evaluation.grid_metrics import add_relative_deltas, compute_scenario_metrics
from src.grid.components.loadshapes import load_24h_profiles, summarize_profiles
from src.utils.config_loader import load_config


def _read_npz(path: Path) -> tuple[dict[str, Any], dict[str, np.ndarray]]:
    with np.load(path, allow_pickle=False) as data:
        meta = json.loads(str(data["meta_json"][0]))
        arrays = {
            "v_24h": data["v_24h"],
            "branch_p_loss_kwh": data["branch_p_loss_kwh"],
            "sub_p_kw": data["sub_p_kw"],
            "sub_q_kvar": data["sub_q_kvar"],
        }
    return meta, arrays


def _case_order_map() -> dict[str, int]:
    raw = json.loads((ROOT / "data" / "processed" / "scenarios_16.json").read_text(encoding="utf-8"))
    return {item["case"]: idx for idx, item in enumerate(raw)}


def extract_from_config(
    cfg_path: str | Path,
    run_id_override: str | None = None,
    version_override: str | None = None,
) -> Path:
    """Process checkpoints for a given config into structured CSVs and run_summary.md."""
    cfg = load_config(cfg_path)
    if version_override is not None:
        cfg["project"]["framework_version"] = version_override
    fw_ver = str(cfg["project"]["framework_version"])
    v_min_limit = float(cfg["system_params"]["voltage_min_pu"])
    bench_csv = ROOT / cfg["project"]["processed_data_dir"] / "rago2026_benchmark.csv"
    order_map = _case_order_map()

    if "pilot_run" in cfg:
        run_id = run_id_override or str(cfg["pilot_run"]["run_id"])
        ckpt_dir = ROOT / cfg["project"]["pilot_runs_dir"] / run_id
        rows = []
        for npz in sorted(ckpt_dir.glob("*.npz")):
            meta, arrays = _read_npz(npz)
            sim_res = {**meta, **arrays}
            m = compute_scenario_metrics(sim_res, v_min_limit)
            m["framework_version"] = fw_ver
            m["run_id"] = run_id
            rows.append(m)
        df = pd.DataFrame(rows)
        df["_ord"] = df["case"].map(order_map)
        df = df.sort_values("_ord").drop(columns=["_ord"]).reset_index(drop=True)
        df = add_relative_deltas(df)
        merged, summary = validate_against_benchmark(df, bench_csv)
        merged["framework_version"] = fw_ver
        merged.to_csv(ckpt_dir / "pilot_metrics.csv", index=False)
        (ckpt_dir / "run_summary.md").write_text(
            f"# Pilot Run Summary: {run_id}\n"
            f"- `framework_version`: `{fw_ver}`\n"
            f"- Cases: {len(merged)}\n"
            f"- Mean |err_S| vs Rago 2026: {summary['mean_abs_err_s_pct']}%\n"
            f"- Max |err_S| vs Rago 2026: {summary['max_abs_err_s_pct']}%\n",
            encoding="utf-8",
        )
        return ckpt_dir

    sec_cfg = cfg["section"]
    sec_id = str(sec_cfg["section_id"])
    mode = str(sec_cfg["mode"])
    ckpt_dir = ROOT / cfg["project"]["checkpoints_dir"] / sec_id
    out_dir = ROOT / cfg["project"]["processed_metrics_dir"] / sec_id
    out_dir.mkdir(parents=True, exist_ok=True)

    if mode == "input_only":
        proc_dir = ROOT / cfg["project"]["processed_data_dir"]
        prof_df = load_24h_profiles(proc_dir / "loadshapes_24h.csv")
        stats_df = summarize_profiles(prof_df)
        stats_df["framework_version"] = fw_ver
        stats_df.to_csv(out_dir / "input_profile_stats.csv", index=False)

        loads_df = pd.read_csv(proc_dir / "ieee33_loads.csv")
        zone_df = (
            loads_df.groupby("zone", as_index=False)
            .agg(num_buses=("bus", "count"), total_kw=("kw", "sum"), total_kvar=("kvar", "sum"))
        )
        zone_df["share_kw_pct"] = (zone_df["total_kw"] / zone_df["total_kw"].sum() * 100.0).round(2)
        zone_df["framework_version"] = fw_ver
        zone_df.to_csv(out_dir / "system_zone_summary.csv", index=False)
        (out_dir / "run_summary.md").write_text(
            f"# Section Summary: {sec_id}\n- `framework_version`: `{fw_ver}`\n"
            f"- Exported `input_profile_stats.csv` ({len(stats_df)} profiles) and `system_zone_summary.csv`.\n",
            encoding="utf-8",
        )
        return out_dir

    if mode == "cases":
        rows = []
        bus18_rows = []
        bus33_rows = []
        branch_dict: dict[str, list[float]] = {}
        line_ids: list[str] | None = None

        for npz in sorted(ckpt_dir.glob("*.npz")):
            meta, arrays = _read_npz(npz)
            sim_res = {**meta, **arrays}
            m = compute_scenario_metrics(sim_res, v_min_limit)
            m["framework_version"] = fw_ver
            rows.append(m)

            cname = meta["case"]
            v24 = arrays["v_24h"]
            for h_idx in range(v24.shape[0]):
                bus18_rows.append(
                    {"case": cname, "hour": h_idx + 1, "v_bus18_pu": round(float(v24[h_idx, 17]), 5), "framework_version": fw_ver}
                )
            v_mean_33 = np.mean(v24, axis=0)
            for b_idx in range(v24.shape[1]):
                bus33_rows.append(
                    {"case": cname, "bus": b_idx + 1, "v_mean_24h_pu": round(float(v_mean_33[b_idx]), 5), "framework_version": fw_ver}
                )
            line_ids = meta["line_ids"]
            branch_dict[cname] = [round(float(x), 4) for x in arrays["branch_p_loss_kwh"]]

        df = pd.DataFrame(rows)
        df["_ord"] = df["case"].map(order_map)
        df = df.sort_values("_ord").drop(columns=["_ord"]).reset_index(drop=True)

        # Ensure Case 1 reference is available even if section starts at Case 2.3 or 3.1
        case1_ref = None
        sec4_csv = ROOT / cfg["project"]["processed_metrics_dir"] / "sec_4" / "all_16_cases_metrics.csv"
        if "Case 1" not in df["case"].values and sec4_csv.exists():
            s4 = pd.read_csv(sec4_csv)
            c1 = s4[s4["case"] == "Case 1"]
            if not c1.empty:
                case1_ref = c1.iloc[0].to_dict()
        df = add_relative_deltas(df, case1_row=case1_ref)
        df.to_csv(out_dir / sec_cfg["output_csv"], index=False)

        if sec_cfg.get("export_spatial_temporal", False):
            pd.DataFrame(bus18_rows).to_csv(out_dir / "bus18_voltage_24h.csv", index=False)
            pd.DataFrame(bus33_rows).to_csv(out_dir / "bus33_mean_voltage.csv", index=False)
            ordered_cases = [c for c in df["case"].tolist() if c in branch_dict]
            br_df = pd.DataFrame({"line_id": line_ids})
            for c in ordered_cases:
                br_df[c] = branch_dict[c]
            br_df["framework_version"] = fw_ver
            br_df.to_csv(out_dir / "branch_losses_32.csv", index=False)

            merged, b_summary = validate_against_benchmark(df, bench_csv)
            merged["framework_version"] = fw_ver
            merged.to_csv(out_dir / "benchmark_comparison_rago2026.csv", index=False)
            (out_dir / "benchmark_summary.json").write_text(json.dumps(b_summary, indent=2), encoding="utf-8")

        (out_dir / "run_summary.md").write_text(
            f"# Section Summary: {sec_id}\n- `framework_version`: `{fw_ver}`\n"
            f"- Exported `{sec_cfg['output_csv']}` ({len(df)} scenarios).\n",
            encoding="utf-8",
        )
        return out_dir

    if mode == "ablation_sensitivity":
        ab_rows = []
        sw_rows = []
        for npz in sorted(ckpt_dir.glob("*.npz")):
            meta, arrays = _read_npz(npz)
            sim_res = {**meta, **arrays}
            m = compute_scenario_metrics(sim_res, v_min_limit)
            m["framework_version"] = fw_ver
            if "ablation_id" in meta:
                m["ablation_id"] = meta["ablation_id"]
                m["ablation_label"] = meta["ablation_label"]
                ab_rows.append(m)
            elif "sweep_param" in meta:
                m["sweep_param"] = meta["sweep_param"]
                m["sweep_value"] = meta["sweep_value"]
                sw_rows.append(m)

        ab_df = pd.DataFrame(ab_rows)
        ab_df, _ = validate_against_benchmark(ab_df, bench_csv)
        ab_df["framework_version"] = fw_ver
        ab_df["_ord"] = ab_df["case"].map(order_map)
        ab_df = ab_df.sort_values(["ablation_id", "_ord"]).drop(columns=["_ord"]).reset_index(drop=True)
        ab_df.to_csv(out_dir / "ablation_capacitance.csv", index=False)

        sw_df = pd.DataFrame(sw_rows)
        sw_df["_ord"] = sw_df["case"].map(order_map)
        sw_df = sw_df.sort_values(["sweep_param", "sweep_value", "_ord"]).drop(columns=["_ord"]).reset_index(drop=True)
        sw_df.to_csv(out_dir / "sensitivity_evcs_wind_bess.csv", index=False)

        (out_dir / "run_summary.md").write_text(
            f"# Section Summary: {sec_id}\n- `framework_version`: `{fw_ver}`\n"
            f"- Exported `ablation_capacitance.csv` ({len(ab_df)} rows) and `sensitivity_evcs_wind_bess.csv` ({len(sw_df)} rows).\n",
            encoding="utf-8",
        )
        return out_dir

    raise ValueError(f"Unsupported section mode: {mode}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract metrics CSVs from QSTS checkpoints.")
    parser.add_argument("--config", required=True, help="Path to YAML config file.")
    parser.add_argument("--run-id", default=None, help="Override pilot run_id.")
    parser.add_argument("--version", default=None, help="Override framework_version.")
    args = parser.parse_args()
    out_dir = extract_from_config(args.config, run_id_override=args.run_id, version_override=args.version)
    print(f"Metrics extracted to: {out_dir}")


if __name__ == "__main__":
    main()
