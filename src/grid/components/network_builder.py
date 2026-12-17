"""Enhanced IEEE 33-bus base circuit builder for OpenDSS.

Implements Section 1 (Assumptions 1-3) of `docs/formulation_and_rules.md`:
- 12.66 kV Slack Bus 1 at 1.00 p.u.
- 32 distribution lines (L1-L32) with calibrated C1=3.4 nF/km, C0=1.6 nF/km
- 32 zonal constant-power loads (Commercial, Industrial, Residential)
- 2 static capacitors (Bus 18: 160 kVAR, Bus 33: 225 kVAR)
- 4 Base DGs (Bus 18, 22, 25, 33; PF=0.98)
- EnergyMeter.MainMeter at Line.L1 terminal 1
"""

from __future__ import annotations

from pathlib import Path
from typing import Any
import opendssdirect as dss
import pandas as pd

from src.grid.components.loadshapes import build_loadshape_dss_commands, load_24h_profiles


def build_base_network(
    cfg: dict[str, Any],
    root_dir: str | Path,
    apply_explicit_capacitance: bool | None = None,
    c1_override: float | None = None,
    c0_override: float | None = None,
    wind_scale: float = 1.0,
) -> list[str]:
    """Initialize a clean OpenDSS Enhanced IEEE 33-bus circuit.

    Returns the ordered list of 32 line IDs (`L1`..`L32`) for branch loss extraction.
    """
    root = Path(root_dir)
    proc_dir = root / cfg["project"]["processed_data_dir"]
    sys_p = cfg["system_params"]
    base_kv = float(sys_p["base_kv"])
    slack_pu = float(sys_p["slack_pu"])

    if apply_explicit_capacitance is None:
        apply_explicit_capacitance = bool(sys_p.get("apply_explicit_capacitance", True))
    c1 = float(sys_p["line_c1_nf_km"] if c1_override is None else c1_override)
    c0 = float(sys_p["line_c0_nf_km"] if c0_override is None else c0_override)
    if c1 < 0.0 or c0 < 0.0:
        raise ValueError("Line capacitance C1 and C0 must be non-negative.")

    profiles_df = load_24h_profiles(proc_dir / "loadshapes_24h.csv")
    lines_df = pd.read_csv(proc_dir / "ieee33_lines.csv")
    loads_df = pd.read_csv(proc_dir / "ieee33_loads.csv")

    dss.Text.Command("Clear")
    dss.Text.Command(f"New Circuit.IEEE33 basekv={base_kv} pu={slack_pu} phases=3 bus1={sys_p['slack_bus']}")

    for cmd in build_loadshape_dss_commands(profiles_df, wind_scale=wind_scale):
        dss.Text.Command(cmd)

    line_ids: list[str] = []
    for row in lines_df.itertuples(index=False):
        cmd = (
            f"New Line.{row.line_id} Phases=3 Bus1={int(row.bus1)} Bus2={int(row.bus2)} "
            f"R1={float(row.r1_ohm)} X1={float(row.x1_ohm)} "
            f"Length={float(row.length)} Units={row.units}"
        )
        dss.Text.Command(cmd)
        line_ids.append(str(row.line_id))

    if apply_explicit_capacitance:
        # Calibrated v2.0 rule: explicitly enforce C1/C0 in nF/km to override OpenDSS kft conversion
        dss.Text.Command(f"BatchEdit Line..* C1={c1} C0={c0}")

    for row in loads_df.itertuples(index=False):
        dss.Text.Command(
            f"New Load.{row.load_id} Bus1={int(row.bus)} Phases=3 kV={base_kv} "
            f"kW={float(row.kw)} kVAR={float(row.kvar)} Model=1 daily={row.daily_shape}"
        )

    existing = cfg["existing_elements"]
    for cap in existing["capacitors"]:
        bus = int(cap["bus"])
        dss.Text.Command(f"New Capacitor.Comp{bus} Bus1={bus} Phases=3 kV={base_kv} kVAR={float(cap['kvar'])}")

    for dg in existing["base_dgs"]:
        dss.Text.Command(
            f"New Generator.{dg['name']} Bus1={int(dg['bus'])} Phases=3 kV={base_kv} "
            f"kW={float(dg['kw'])} PF={float(dg['pf'])} Model=1 daily={dg['daily']}"
        )

    dss.Text.Command("New EnergyMeter.MainMeter Element=Line.L1 Terminal=1")
    return line_ids
