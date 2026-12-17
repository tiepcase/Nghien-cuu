"""24-hour LoadShape loader, validator, and statistical profiler.

Implements input time-series preparation referenced in Section 2.1.2 and
Equations (3)-(5) of `docs/formulation_and_rules.md`.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any
import numpy as np
import pandas as pd


REQUIRED_SHAPES = (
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
)


def load_24h_profiles(csv_path: str | Path) -> pd.DataFrame:
    """Load and validate the 24-hour normalized profiles table."""
    df = pd.read_csv(csv_path)
    if len(df) != 24:
        raise ValueError(f"Expected 24 hourly rows, got {len(df)}.")
    for col in REQUIRED_SHAPES:
        if col not in df.columns:
            raise ValueError(f"Missing required LoadShape column: {col}")
        vals = df[col].to_numpy(dtype=float)
        if not np.all(np.isfinite(vals)):
            raise ValueError(f"Non-finite values detected in LoadShape {col}.")
        if col.startswith("BESS_"):
            if np.any(vals < -1.0) or np.any(vals > 1.0):
                raise ValueError(f"BESS profile {col} out of [-1, 1] bounds.")
        elif col.startswith("EV_"):
            if np.any(vals < 0.0) or np.any(vals > 1.0):
                raise ValueError(f"EV profile {col} out of [0, 1] bounds.")
        else:
            if np.any(vals <= 0.0) or np.any(vals > 1.0):
                raise ValueError(f"Profile {col} out of (0, 1] bounds.")
    return df


def build_loadshape_dss_commands(df: pd.DataFrame, wind_scale: float = 1.0) -> list[str]:
    """Generate OpenDSS `New LoadShape` commands for all 24h profiles."""
    if wind_scale <= 0.0:
        raise ValueError("wind_scale must be positive.")
    cmds: list[str] = []
    for col in REQUIRED_SHAPES:
        vals = df[col].to_numpy(dtype=float).copy()
        if col == "Wind_PU":
            vals = vals * wind_scale
        vec_str = " ".join(f"{v:.6g}" for v in vals)
        cmds.append(f"New LoadShape.{col} npts=24 interval=1 mult=({vec_str})")
    return cmds


def summarize_profiles(df: pd.DataFrame) -> pd.DataFrame:
    """Compute min, max, mean, std, and peak hour for each 24h input profile."""
    rows: list[dict[str, Any]] = []
    hours = df["hour"].to_numpy(dtype=int)
    for col in REQUIRED_SHAPES:
        vals = df[col].to_numpy(dtype=float)
        peak_idx = int(np.argmax(np.abs(vals) if col.startswith("BESS_") else vals))
        rows.append(
            {
                "profile": col,
                "min_pu": round(float(np.min(vals)), 4),
                "max_pu": round(float(np.max(vals)), 4),
                "mean_pu": round(float(np.mean(vals)), 4),
                "std_pu": round(float(np.std(vals, ddof=1)), 4),
                "peak_hour": int(hours[peak_idx]),
            }
        )
    return pd.DataFrame(rows)
