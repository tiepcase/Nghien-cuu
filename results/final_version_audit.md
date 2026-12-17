# Step 5 Final Version & Consistency Audit (`v_final = v2.0`)

- **Overall Status:** PASSED
- **Version Consistency:** 100% locked at v2.0
- **Cross-Table Numerical Discrepancies:** 0
- **Publication Figures Verified (.pdf + .png):** 7/7

## 1. Framework Version Audit across `results/processed_metrics/`

| Section | File | Rows | `framework_version` | Status |
| :--- | :--- | ---: | :--- | :---: |
| `sec_1` | `input_profile_stats.csv` | 10 | `v2.0` | PASS |
| `sec_1` | `system_zone_summary.csv` | 3 | `v2.0` | PASS |
| `sec_2` | `evcs_scaling_metrics.csv` | 4 | `v2.0` | PASS |
| `sec_3` | `wtdg_concentration_metrics.csv` | 4 | `v2.0` | PASS |
| `sec_4` | `all_16_cases_metrics.csv` | 16 | `v2.0` | PASS |
| `sec_4` | `benchmark_comparison_rago2026.csv` | 16 | `v2.0` | PASS |
| `sec_4` | `branch_losses_32.csv` | 32 | `v2.0` | PASS |
| `sec_4` | `bus18_voltage_24h.csv` | 384 | `v2.0` | PASS |
| `sec_4` | `bus33_mean_voltage.csv` | 528 | `v2.0` | PASS |
| `sec_5` | `ablation_capacitance.csv` | 12 | `v2.0` | PASS |
| `sec_5` | `sensitivity_evcs_wind_bess.csv` | 35 | `v2.0` | PASS |

## 2. Cross-Table Overlap & Nominal Point Verification

- Checked overlapping scenarios `Case 1, Case 2.3, Case 3.1, Case 4.1.2` across `sec_2`, `sec_3`, `sec_4`, `sec_5` (tolerance `1e-6`).
- Checked nominal sensitivity anchors (`evcs_scale=1.0`, `wind_scale=1.0`, `bess_ratio=0.30`) against `sec_4`.
- Discrepancies found: **0**

## 3. Main Paper Figure Registry Check (`results/figures/`)

| Figure Stem | `.pdf` Exists | `.png` (300 DPI) Exists |
| :--- | :---: | :---: |
| `fig01_input_profiles` | YES | YES |
| `fig02_losses_and_benchmark` | YES | YES |
| `fig03_tvd_comparison` | YES | YES |
| `fig04_bus18_voltage_24h` | YES | YES |
| `fig05_voltage_profile_33bus` | YES | YES |
| `fig06_branch_losses` | YES | YES |
| `fig07_ablation_sensitivity` | YES | YES |
