"""Prepare clean structured input datasets in data/processed/ from data/raw/."""

import json
import re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DSS = ROOT / "data" / "raw" / "Test31-10.dss"
OUT_DIR = ROOT / "data" / "processed"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def parse_loadshapes(text: str) -> pd.DataFrame:
    """Parse 24-hour LoadShape vectors from Test31-10.dss."""
    pattern = re.compile(
        r"New LoadShape\.(\w+)\s+npts=24\s+interval=1\s+~?\s*mult=\(([^)]+)\)",
        re.IGNORECASE | re.MULTILINE,
    )
    # Normalize line continuation '~'
    cleaned = re.sub(r"\r?\n\s*~\s*", " ", text)
    data = {"hour": list(range(1, 25))}
    for name, vec_str in pattern.findall(cleaned):
        vals = [float(x) for x in vec_str.strip().split()]
        if len(vals) != 24:
            raise ValueError(f"LoadShape {name} has {len(vals)} points, expected 24.")
        data[name] = vals
    expected = [
        "LS_Comm",
        "LS_Ind",
        "LS_Res",
        "EV_Comm",
        "EV_Ind",
        "EV_Res",
        "Wind_PU",
        "BESS_12D_12C",
        "BESS_12C_12D",
        "BESS_4D_4C_3X",
    ]
    missing = [k for k in expected if k not in data]
    if missing:
        raise ValueError(f"Missing loadshapes: {missing}")
    return pd.DataFrame(data)


def parse_lines(text: str) -> pd.DataFrame:
    """Parse 32 line parameters from Test31-10.dss."""
    pat = re.compile(
        r"New Line\.(L\d+)\s+Phases=3\s+Bus1=(\d+)\s+Bus2=(\d+)\s+"
        r"R1=([\d.]+)\s+X1=([\d.]+)\s+Length=([\d.]+)\s+Units=(\w+)",
        re.IGNORECASE,
    )
    rows = []
    for name, b1, b2, r1, x1, length, units in pat.findall(text):
        rows.append(
            {
                "line_id": name,
                "bus1": int(b1),
                "bus2": int(b2),
                "r1_ohm": float(r1),
                "x1_ohm": float(x1),
                "length": float(length),
                "units": units,
                "c1_nf_km": 3.4,
                "c0_nf_km": 1.6,
            }
        )
    if len(rows) != 32:
        raise ValueError(f"Expected 32 lines, parsed {len(rows)}.")
    return pd.DataFrame(rows)


def parse_loads(text: str) -> pd.DataFrame:
    """Parse 32 base loads from Test31-10.dss."""
    pat = re.compile(
        r"New Load\.(Load\d+)\s+Bus1=(\d+)\s+Phases=3\s+kV=([\d.]+)\s+"
        r"kW=([\d.]+)\s+kVAR=([\d.]+)\s+Model=1\s+daily=(\w+)",
        re.IGNORECASE,
    )
    zone_map = {
        "LS_Comm": "Commercial",
        "LS_Ind": "Industrial",
        "LS_Res": "Residential",
    }
    rows = []
    for name, bus, kv, kw, kvar, daily in pat.findall(text):
        rows.append(
            {
                "load_id": name,
                "bus": int(bus),
                "kv": float(kv),
                "kw": float(kw),
                "kvar": float(kvar),
                "zone": zone_map.get(daily, "Other"),
                "daily_shape": daily,
            }
        )
    if len(rows) != 32:
        raise ValueError(f"Expected 32 loads, parsed {len(rows)}.")
    return pd.DataFrame(rows)


def build_scenarios() -> list[dict]:
    """Return the exact 16 scenarios matching Tailap/run_ieee33_analysis.py and Table 2."""
    evcs_3 = [2, 3, 19]
    evcs_6 = [2, 3, 4, 19, 20, 22]
    evcs_9 = [2, 3, 4, 5, 6, 19, 20, 21, 22]
    return [
        {"case": "Case 1", "group": "Base", "ref_case": "Case 1", "evcs": [], "dg_sites": [], "dg_kw": 0, "bess_kw": 0, "bess_sched": None},
        {"case": "Case 2.1", "group": "Case 2 (EVCS)", "ref_case": "Case 1", "evcs": evcs_3, "dg_sites": [], "dg_kw": 0, "bess_kw": 0, "bess_sched": None},
        {"case": "Case 2.2", "group": "Case 2 (EVCS)", "ref_case": "Case 1", "evcs": evcs_6, "dg_sites": [], "dg_kw": 0, "bess_kw": 0, "bess_sched": None},
        {"case": "Case 2.3", "group": "Case 2 (EVCS)", "ref_case": "Case 1", "evcs": evcs_9, "dg_sites": [], "dg_kw": 0, "bess_kw": 0, "bess_sched": None},
        {"case": "Case 3.1", "group": "Case 3 (WTDG)", "ref_case": "Case 2.3", "evcs": evcs_9, "dg_sites": [11, 13], "dg_kw": 700, "bess_kw": 0, "bess_sched": None},
        {"case": "Case 3.2", "group": "Case 3 (WTDG)", "ref_case": "Case 2.3", "evcs": evcs_9, "dg_sites": [10, 11, 12, 13, 14, 29, 30], "dg_kw": 200, "bess_kw": 0, "bess_sched": None},
        {"case": "Case 3.3", "group": "Case 3 (WTDG)", "ref_case": "Case 2.3", "evcs": evcs_9, "dg_sites": [8, 9, 11, 12, 13, 14, 15, 26, 28, 29, 30, 31, 32, 33], "dg_kw": 100, "bess_kw": 0, "bess_sched": None},
        {"case": "Case 4.1.1", "group": "Case 4.1 (2x WTDG+BESS)", "ref_case": "Case 3.1", "evcs": evcs_9, "dg_sites": [8, 10], "dg_kw": 700, "bess_kw": 210, "bess_sched": "BESS_12D_12C"},
        {"case": "Case 4.1.2", "group": "Case 4.1 (2x WTDG+BESS)", "ref_case": "Case 3.1", "evcs": evcs_9, "dg_sites": [12, 29], "dg_kw": 700, "bess_kw": 210, "bess_sched": "BESS_12C_12D"},
        {"case": "Case 4.1.3", "group": "Case 4.1 (2x WTDG+BESS)", "ref_case": "Case 3.1", "evcs": evcs_9, "dg_sites": [11, 29], "dg_kw": 700, "bess_kw": 210, "bess_sched": "BESS_4D_4C_3X"},
        {"case": "Case 4.2.1", "group": "Case 4.2 (7x WTDG+BESS)", "ref_case": "Case 3.2", "evcs": evcs_9, "dg_sites": [8, 9, 10, 11, 13, 27, 30], "dg_kw": 200, "bess_kw": 60, "bess_sched": "BESS_12D_12C"},
        {"case": "Case 4.2.2", "group": "Case 4.2 (7x WTDG+BESS)", "ref_case": "Case 3.2", "evcs": evcs_9, "dg_sites": [8, 9, 11, 13, 14, 26, 33], "dg_kw": 200, "bess_kw": 60, "bess_sched": "BESS_12C_12D"},
        {"case": "Case 4.2.3", "group": "Case 4.2 (7x WTDG+BESS)", "ref_case": "Case 3.2", "evcs": evcs_9, "dg_sites": [8, 10, 12, 13, 14, 29, 30], "dg_kw": 200, "bess_kw": 60, "bess_sched": "BESS_4D_4C_3X"},
        {"case": "Case 4.3.1", "group": "Case 4.3 (14x WTDG+BESS)", "ref_case": "Case 3.3", "evcs": evcs_9, "dg_sites": [8, 9, 11, 12, 13, 14, 24, 25, 26, 27, 28, 29, 30, 31], "dg_kw": 100, "bess_kw": 30, "bess_sched": "BESS_12D_12C"},
        {"case": "Case 4.3.2", "group": "Case 4.3 (14x WTDG+BESS)", "ref_case": "Case 3.3", "evcs": evcs_9, "dg_sites": [8, 9, 10, 11, 12, 13, 14, 26, 27, 28, 30, 31, 32, 33], "dg_kw": 100, "bess_kw": 30, "bess_sched": "BESS_12C_12D"},
        {"case": "Case 4.3.3", "group": "Case 4.3 (14x WTDG+BESS)", "ref_case": "Case 3.3", "evcs": evcs_9, "dg_sites": [8, 9, 10, 11, 12, 13, 14, 16, 25, 26, 28, 29, 30, 31], "dg_kw": 100, "bess_kw": 30, "bess_sched": "BESS_4D_4C_3X"},
    ]


def build_rago_benchmark() -> pd.DataFrame:
    """Reference losses from Rago et al. (2026) Tables 8-10 (as recorded in Table 4 of v2 paper)."""
    rows = [
        ("Case 1", 1393.52, 849.55, 1631.12),
        ("Case 2.1", 1415.58, 861.17, 1656.95),
        ("Case 2.2", 1469.15, 896.70, 1721.18),
        ("Case 2.3", 1570.46, 963.03, 1842.22),
        ("Case 3.1", 1420.13, 861.91, 1661.22),
        ("Case 3.2", 1423.49, 865.38, 1665.90),
        ("Case 3.3", 1424.27, 868.10, 1667.98),
        ("Case 4.1.1", 1458.85, 889.67, 1708.73),
        ("Case 4.1.2", 1429.74, 870.89, 1674.10),
        ("Case 4.1.3", 1434.52, 875.32, 1680.49),
        ("Case 4.2.1", 1460.86, 892.15, 1711.74),
        ("Case 4.2.2", 1430.35, 872.04, 1675.22),
        ("Case 4.2.3", 1435.00, 874.64, 1680.54),
        ("Case 4.3.1", 1465.08, 896.19, 1717.45),
        ("Case 4.3.2", 1433.10, 874.60, 1678.90),
        ("Case 4.3.3", 1438.17, 877.70, 1684.84),
    ]
    return pd.DataFrame(rows, columns=["case", "p_loss_ref_kwh", "q_loss_ref_kvarh", "s_loss_ref_kvah"])


def main() -> None:
    text = RAW_DSS.read_text(encoding="latin1")
    parse_loadshapes(text).to_csv(OUT_DIR / "loadshapes_24h.csv", index=False)
    parse_lines(text).to_csv(OUT_DIR / "ieee33_lines.csv", index=False)
    parse_loads(text).to_csv(OUT_DIR / "ieee33_loads.csv", index=False)
    (OUT_DIR / "scenarios_16.json").write_text(
        json.dumps(build_scenarios(), indent=2, ensure_ascii=False), encoding="utf-8"
    )
    build_rago_benchmark().to_csv(OUT_DIR / "rago2026_benchmark.csv", index=False)
    print(f"Processed datasets written to {OUT_DIR}")


if __name__ == "__main__":
    main()
