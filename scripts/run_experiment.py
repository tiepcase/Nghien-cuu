"""End-to-end experiment runner for pilot, batch section, and sensitivity configs.

Supports `--config <yaml>` and `--resume` (skips already-completed checkpoint keys).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.grid.qsts_simulator import run_qsts_scenario
from src.utils.config_loader import load_config, save_config_snapshot


def _load_scenarios() -> dict[str, dict[str, Any]]:
    raw = json.loads((ROOT / "data" / "processed" / "scenarios_16.json").read_text(encoding="utf-8"))
    return {item["case"]: item for item in raw}


def _save_sim_npz(out_file: Path, sim_res: dict[str, Any], extra_meta: dict[str, Any]) -> None:
    out_file.parent.mkdir(parents=True, exist_ok=True)
    meta = {
        "case": sim_res["case"],
        "group": sim_res["group"],
        "ref_case": sim_res["ref_case"],
        "bess_sched": sim_res["bess_sched"],
        "p_loss_kwh": sim_res["p_loss_kwh"],
        "q_loss_kvarh": sim_res["q_loss_kvarh"],
        "s_loss_kvah": sim_res["s_loss_kvah"],
        "line_ids": sim_res["line_ids"],
        **extra_meta,
    }
    np.savez_compressed(
        out_file,
        v_24h=sim_res["v_24h"],
        branch_p_loss_kwh=sim_res["branch_p_loss_kwh"],
        sub_p_kw=sim_res["sub_p_kw"],
        sub_q_kvar=sim_res["sub_q_kvar"],
        meta_json=np.array([json.dumps(meta, ensure_ascii=False)]),
    )


def run_from_config(
    cfg_path: str | Path,
    resume: bool = False,
    run_id_override: str | None = None,
    explicit_cap_override: bool | None = None,
    version_override: str | None = None,
) -> Path:
    """Execute simulation tasks declared in a YAML config and return the checkpoint dir."""
    cfg = load_config(cfg_path)
    if version_override is not None:
        cfg["project"]["framework_version"] = version_override
    if explicit_cap_override is not None:
        cfg["system_params"]["apply_explicit_capacitance"] = explicit_cap_override
        if "framework_switches" in cfg:
            cfg["framework_switches"]["apply_explicit_capacitance"] = explicit_cap_override

    scenarios = _load_scenarios()
    fw_ver = str(cfg["project"]["framework_version"])

    # Determine mode: pilot_run vs section experiment
    if "pilot_run" in cfg:
        run_id = run_id_override or str(cfg["pilot_run"]["run_id"])
        ckpt_dir = ROOT / cfg["project"]["pilot_runs_dir"] / run_id
        ckpt_dir.mkdir(parents=True, exist_ok=True)
        if cfg["pilot_run"].get("save_config_snapshot", True):
            save_config_snapshot(cfg, ckpt_dir / "config_snapshot.yaml")
        switches = cfg.get("framework_switches", {})
        cases = list(cfg["pilot_run"]["cases"])
        for cname in cases:
            safe_name = cname.replace(" ", "_").replace(".", "_")
            out_npz = ckpt_dir / f"{safe_name}.npz"
            if resume and out_npz.exists():
                continue
            sim = run_qsts_scenario(
                cfg=cfg,
                scenario=scenarios[cname],
                root_dir=ROOT,
                apply_explicit_capacitance=switches.get("apply_explicit_capacitance"),
                enable_evcs=bool(switches.get("enable_evcs", True)),
                enable_wtdg=bool(switches.get("enable_wtdg", True)),
                enable_bess=bool(switches.get("enable_bess", True)),
            )
            _save_sim_npz(out_npz, sim, {"framework_version": fw_ver, "run_id": run_id})
        return ckpt_dir

    sec_cfg = cfg["section"]
    sec_id = str(sec_cfg["section_id"])
    mode = str(sec_cfg["mode"])
    ckpt_dir = ROOT / cfg["project"]["checkpoints_dir"] / sec_id
    ckpt_dir.mkdir(parents=True, exist_ok=True)
    save_config_snapshot(cfg, ckpt_dir / "config_snapshot.yaml")

    if mode == "input_only":
        return ckpt_dir

    if mode == "cases":
        for cname in sec_cfg["cases"]:
            safe_name = cname.replace(" ", "_").replace(".", "_")
            out_npz = ckpt_dir / f"{safe_name}.npz"
            if resume and out_npz.exists():
                continue
            sim = run_qsts_scenario(cfg=cfg, scenario=scenarios[cname], root_dir=ROOT)
            _save_sim_npz(out_npz, sim, {"framework_version": fw_ver, "section_id": sec_id})
        return ckpt_dir

    if mode == "ablation_sensitivity":
        # 1. Capacitance calibration ablation
        for ab in sec_cfg.get("ablation_variants", []):
            vid = str(ab["variant_id"])
            for cname in ab["cases"]:
                safe_name = f"ablation__{vid}__{cname.replace(' ', '_').replace('.', '_')}"
                out_npz = ckpt_dir / f"{safe_name}.npz"
                if resume and out_npz.exists():
                    continue
                sim = run_qsts_scenario(
                    cfg=cfg,
                    scenario=scenarios[cname],
                    root_dir=ROOT,
                    apply_explicit_capacitance=bool(ab["apply_explicit_capacitance"]),
                    c1_override=ab.get("c1_nf_km"),
                    c0_override=ab.get("c0_nf_km"),
                )
                _save_sim_npz(
                    out_npz,
                    sim,
                    {
                        "framework_version": fw_ver,
                        "ablation_id": vid,
                        "ablation_label": ab["label"],
                    },
                )
        # 2. Sensitivity sweeps
        for sw in sec_cfg.get("sensitivity_sweeps", []):
            param = str(sw["param"])
            for val in sw["values"]:
                for cname in sw["cases"]:
                    val_str = str(val).replace(".", "p")
                    safe_name = f"sens__{param}__{val_str}__{cname.replace(' ', '_').replace('.', '_')}"
                    out_npz = ckpt_dir / f"{safe_name}.npz"
                    if resume and out_npz.exists():
                        continue
                    kwargs: dict[str, Any] = {}
                    if param == "evcs_scale":
                        kwargs["evcs_scale"] = float(val)
                    elif param == "wind_scale":
                        kwargs["wind_scale"] = float(val)
                    elif param == "bess_ratio":
                        kwargs["bess_ratio_override"] = float(val)
                    sim = run_qsts_scenario(cfg=cfg, scenario=scenarios[cname], root_dir=ROOT, **kwargs)
                    _save_sim_npz(
                        out_npz,
                        sim,
                        {"framework_version": fw_ver, "sweep_param": param, "sweep_value": float(val)},
                    )
        return ckpt_dir

    raise ValueError(f"Unsupported section mode: {mode}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run OpenDSS QSTS experiments from YAML config.")
    parser.add_argument("--config", required=True, help="Path to YAML config file.")
    parser.add_argument("--resume", action="store_true", help="Skip completed checkpoints.")
    parser.add_argument("--run-id", default=None, help="Override pilot run_id.")
    parser.add_argument("--explicit-cap", choices=["true", "false"], default=None, help="Override explicit C1/C0.")
    parser.add_argument("--version", default=None, help="Override framework_version.")
    args = parser.parse_args()

    cap_ov = None if args.explicit_cap is None else (args.explicit_cap == "true")
    out_dir = run_from_config(
        cfg_path=args.config,
        resume=args.resume,
        run_id_override=args.run_id,
        explicit_cap_override=cap_ov,
        version_override=args.version,
    )
    print(f"Checkpoints saved to: {out_dir}")


if __name__ == "__main__":
    main()
