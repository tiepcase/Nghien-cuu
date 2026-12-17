# Batch Execution Summary (`results/server_run_summary.md`)

- **Framework Version:** `v2.0` (`apply_explicit_capacitance: true`, `C1 = 3.4 nF/km`, `C0 = 1.6 nF/km`)
- **Execution Engine:** Python + `opendssdirect` (24-hour QSTS `mode=daily stepsize=1h`)
- **Completed Section Runs:**
  - `sec_1` (`sec_1_input_data.yaml`): 10 normalized 24h profiles + 3 zonal load summaries → `results/processed_metrics/sec_1/`
  - `sec_2` (`sec_2_evcs_impact.yaml`): 4 scenarios (`Case 1`, `Case 2.1`, `Case 2.2`, `Case 2.3`) → `results/processed_metrics/sec_2/evcs_scaling_metrics.csv`
  - `sec_3` (`sec_3_wtdg_mitigation.yaml`): 4 scenarios (`Case 2.3`, `Case 3.1`, `Case 3.2`, `Case 3.3`) → `results/processed_metrics/sec_3/wtdg_concentration_metrics.csv`
  - `sec_4` (`sec_4_bess_schedules.yaml`): Full 16 scenarios + Bus 18 24h trajectories + 33-bus mean voltage profiles + 32-branch losses + Rago et al. (2026) benchmark comparison (`Spearman ρ = 0.8235`, `p = 8.84e-5`, `100%` within-group rank consistency) → `results/processed_metrics/sec_4/`
  - `sec_5` (`sec_5_ablation_sensitivity.yaml`): 12 capacitance ablation runs (`v1_default_c1`, `v2_calibrated_c1`, `zero_c1`) + 35 multi-parameter sensitivity runs (`evcs_scale`, `wind_scale`, `bess_ratio`) → `results/processed_metrics/sec_5/`
- **Convergence Status:** 100% converged (`0` non-finite outputs, `0` skipped runs).
