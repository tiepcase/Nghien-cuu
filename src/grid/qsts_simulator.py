"""24-hour Quasi-Static Time-Series (QSTS) OpenDSS simulator.

Implements Step 4 of the 5-step methodology and Equation (8) in
`docs/formulation_and_rules.md`.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any
import numpy as np
import opendssdirect as dss

from src.grid.components.der_evcs_models import inject_scenario_elements
from src.grid.components.network_builder import build_base_network


def run_qsts_scenario(
    cfg: dict[str, Any],
    scenario: dict[str, Any],
    root_dir: str | Path,
    apply_explicit_capacitance: bool | None = None,
    c1_override: float | None = None,
    c0_override: float | None = None,
    enable_evcs: bool = True,
    enable_wtdg: bool = True,
    enable_bess: bool = True,
    evcs_scale: float = 1.0,
    wind_scale: float = 1.0,
    bess_ratio_override: float | None = None,
) -> dict[str, Any]:
    """Run a 24-hour QSTS OpenDSS simulation for one scenario and return physical trajectories."""
    sys_p = cfg["system_params"]
    num_buses = int(sys_p["num_buses"])
    horizon = int(sys_p["horizon_steps"])
    step_h = float(sys_p["time_step_hours"])
    base_kv = float(sys_p["base_kv"])

    line_ids = build_base_network(
        cfg=cfg,
        root_dir=root_dir,
        apply_explicit_capacitance=apply_explicit_capacitance,
        c1_override=c1_override,
        c0_override=c0_override,
        wind_scale=wind_scale,
    )
    inject_scenario_elements(
        cfg=cfg,
        scenario=scenario,
        enable_evcs=enable_evcs,
        enable_wtdg=enable_wtdg,
        enable_bess=enable_bess,
        evcs_scale=evcs_scale,
        bess_ratio_override=bess_ratio_override,
    )

    dss.Text.Command(f"Set VoltageBases=[{base_kv}]")
    dss.Text.Command("CalcVoltageBases")
    dss.Text.Command(f"Set mode=daily stepsize={step_h:g}h number=1")

    v_24h = np.zeros((horizon, num_buses), dtype=float)
    branch_p_loss_kwh = np.zeros(len(line_ids), dtype=float)
    sub_p_kw = np.zeros(horizon, dtype=float)
    sub_q_kvar = np.zeros(horizon, dtype=float)

    for h in range(horizon):
        dss.Solution.Solve()
        if not dss.Solution.Converged():
            raise RuntimeError(f"OpenDSS failed to converge at hour {h + 1} for {scenario['case']}.")

        for bus_idx in range(num_buses):
            dss.Circuit.SetActiveBus(str(bus_idx + 1))
            mags = dss.Bus.puVmagAngle()[0::2]
            v_24h[h, bus_idx] = float(np.mean(mags))

        for l_idx, lid in enumerate(line_ids):
            dss.Circuit.SetActiveElement(f"Line.{lid}")
            p_w, _ = dss.CktElement.Losses()
            branch_p_loss_kwh[l_idx] += (p_w / 1000.0) * step_h

        dss.Circuit.SetActiveElement("Line.L1")
        powers = dss.CktElement.Powers()  # [P1, Q1, P2, Q2, P3, Q3, ...] at terminal 1
        sub_p_kw[h] = float(sum(powers[0:6:2]))
        sub_q_kvar[h] = float(sum(powers[1:6:2]))

    if not np.all(np.isfinite(v_24h)) or not np.all(np.isfinite(branch_p_loss_kwh)):
        raise ValueError(f"Non-finite simulation output detected for {scenario['case']}.")

    dss.Meters.First()
    reg_vals = dss.Meters.RegisterValues()
    p_loss_kwh = float(reg_vals[12])   # Reg 13: Zone Losses kWh
    q_loss_kvarh = float(reg_vals[13]) # Reg 14: Zone Losses kvarh
    s_loss_kvah = float(np.hypot(p_loss_kwh, q_loss_kvarh))

    return {
        "case": scenario["case"],
        "group": scenario.get("group", ""),
        "ref_case": scenario.get("ref_case", "Case 1"),
        "bess_sched": scenario.get("bess_sched") or "None",
        "p_loss_kwh": p_loss_kwh,
        "q_loss_kvarh": q_loss_kvarh,
        "s_loss_kvah": s_loss_kvah,
        "v_24h": v_24h,
        "branch_p_loss_kwh": branch_p_loss_kwh,
        "line_ids": line_ids,
        "sub_p_kw": sub_p_kw,
        "sub_q_kvar": sub_q_kvar,
    }
