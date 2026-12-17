"""EVCS, WTDG, and BESS OpenDSS component injector.

Implements Equations (3), (4), and (5) in `docs/formulation_and_rules.md`.
"""

from __future__ import annotations

from typing import Any
import opendssdirect as dss


def evcs_zone_shape(bus: int) -> str:
    """Map bus index to EV charging curve (Commercial 2-18, Industrial 19-25, Residential 26-33)."""
    if 2 <= bus <= 18:
        return "EV_Comm"
    if 19 <= bus <= 25:
        return "EV_Ind"
    if 26 <= bus <= 33:
        return "EV_Res"
    raise ValueError(f"Invalid EVCS bus index {bus}; expected in [2, 33].")


def inject_scenario_elements(
    cfg: dict[str, Any],
    scenario: dict[str, Any],
    enable_evcs: bool = True,
    enable_wtdg: bool = True,
    enable_bess: bool = True,
    evcs_scale: float = 1.0,
    bess_ratio_override: float | None = None,
) -> None:
    """Inject EVCS, WTDG, and BESS elements for a given scenario into the active OpenDSS circuit."""
    if evcs_scale < 0.0:
        raise ValueError("evcs_scale must be non-negative.")
    base_kv = float(cfg["system_params"]["base_kv"])
    integ = cfg["integration_params"]

    if enable_evcs and evcs_scale > 0.0:
        evcs_kw = float(integ["evcs_rated_kw"]) * evcs_scale
        evcs_pf = float(integ["evcs_pf"])
        for bus in scenario.get("evcs", []):
            shape = evcs_zone_shape(int(bus))
            dss.Text.Command(
                f"New Load.EVCS_{int(bus)} Bus1={int(bus)} Phases=3 kV={base_kv} "
                f"kW={evcs_kw} PF={evcs_pf} Model=1 daily={shape}"
            )

    dg_sites = scenario.get("dg_sites", [])
    dg_kw = float(scenario.get("dg_kw", 0.0))
    if enable_wtdg and dg_sites and dg_kw > 0.0:
        wtdg_pf = float(integ["wtdg_pf"])
        for bus in dg_sites:
            dss.Text.Command(
                f"New Generator.WTDG_{int(bus)} Bus1={int(bus)} Phases=3 kV={base_kv} "
                f"kW={dg_kw} PF={wtdg_pf} Model=1 daily=Wind_PU"
            )

    bess_sched = scenario.get("bess_sched")
    bess_kw_base = float(scenario.get("bess_kw", 0.0))
    if bess_ratio_override is not None:
        if bess_ratio_override < 0.0:
            raise ValueError("bess_ratio_override must be non-negative.")
        bess_kw = dg_kw * bess_ratio_override
    else:
        bess_kw = bess_kw_base

    if enable_bess and dg_sites and bess_sched and bess_kw > 0.0:
        bess_pf = float(integ["bess_pf"])
        for bus in dg_sites:
            dss.Text.Command(
                f"New Generator.BESS_{int(bus)} Bus1={int(bus)} Phases=3 kV={base_kv} "
                f"kW={bess_kw} PF={bess_pf} Model=1 daily={bess_sched}"
            )
