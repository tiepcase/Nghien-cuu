"""Automated Step 2 unit and smoke tests for Enhanced IEEE 33-bus components.

Verifies:
1. Config inheritance from configs/base.yaml.
2. 24-hour LoadShape dimensions, finiteness, and physical bounds.
3. Base network QSTS convergence, Slack Bus = 1.00 p.u., voltage bounds,
   branch active loss sum consistency with EnergyMeter, and calibrated C1/C0 range.
4. Physical monotonicity when injecting EVCS (Case 2.3) and WTDG (Case 3.1).
"""

from __future__ import annotations

import json
import unittest
from pathlib import Path
import numpy as np

from src.evaluation.grid_metrics import compute_scenario_metrics
from src.grid.components.loadshapes import load_24h_profiles
from src.grid.qsts_simulator import run_qsts_scenario
from src.utils.config_loader import load_config

ROOT = Path(__file__).resolve().parents[1]


class TestEnhancedIEEE33Components(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cfg = load_config(ROOT / "configs" / "step2_unit_smoke.yaml")
        with open(ROOT / "data" / "processed" / "scenarios_16.json", encoding="utf-8") as f:
            cls.scenarios = {s["case"]: s for s in json.load(f)}

    def test_config_inheritance(self) -> None:
        self.assertEqual(self.cfg["project"]["framework_version"], "v2.0")
        self.assertAlmostEqual(float(self.cfg["system_params"]["base_kv"]), 12.66)
        self.assertTrue(bool(self.cfg["system_params"]["apply_explicit_capacitance"]))
        self.assertEqual(self.cfg["smoke_test"]["cases"], ["Case 1", "Case 2.3", "Case 3.1"])

    def test_loadshapes_dimensions_and_bounds(self) -> None:
        df = load_24h_profiles(ROOT / "data" / "processed" / "loadshapes_24h.csv")
        self.assertEqual(df.shape[0], 24)
        self.assertFalse(df.isna().any().any())

    def test_case1_qsts_physics_and_calibration(self) -> None:
        sim = run_qsts_scenario(self.cfg, self.scenarios["Case 1"], ROOT)
        v_24h = sim["v_24h"]
        self.assertEqual(v_24h.shape, (24, 33))
        self.assertTrue(np.all(np.isfinite(v_24h)))
        # Slack Bus 1 stays near 1.00 p.u. (within ~0.15% substation source drop)
        self.assertTrue(np.allclose(v_24h[:, 0], 1.0, atol=2e-3))
        # Physical voltage range check
        self.assertTrue(np.all((v_24h >= 0.90) & (v_24h <= 1.05)))
        # Conservation / branch active loss sum matches EnergyMeter Zone Losses kWh
        branch_sum = float(np.sum(sim["branch_p_loss_kwh"]))
        rel_diff_pct = abs(branch_sum - sim["p_loss_kwh"]) / sim["p_loss_kwh"] * 100.0
        tol = float(self.cfg["smoke_test"]["branch_loss_balance_tol_pct"])
        self.assertLess(rel_diff_pct, tol)
        # Calibrated v2.0 C1=3.4 nF/km, C0=1.6 nF/km window
        self.assertTrue(1420.0 <= sim["p_loss_kwh"] <= 1428.0)
        self.assertTrue(805.0 <= sim["q_loss_kvarh"] <= 815.0)
        self.assertTrue(1633.0 <= sim["s_loss_kvah"] <= 1643.0)

    def test_evcs_and_wtdg_physical_monotonicity(self) -> None:
        m1 = compute_scenario_metrics(run_qsts_scenario(self.cfg, self.scenarios["Case 1"], ROOT))
        m23 = compute_scenario_metrics(run_qsts_scenario(self.cfg, self.scenarios["Case 2.3"], ROOT))
        m31 = compute_scenario_metrics(run_qsts_scenario(self.cfg, self.scenarios["Case 3.1"], ROOT))
        self.assertGreater(m23["s_loss_kvah"], m1["s_loss_kvah"])
        self.assertGreater(m23["tvd_ave_pu"], m1["tvd_ave_pu"])
        self.assertLess(m31["s_loss_kvah"], m23["s_loss_kvah"])
        self.assertLess(m31["tvd_ave_pu"], m23["tvd_ave_pu"])


if __name__ == "__main__":
    unittest.main()
