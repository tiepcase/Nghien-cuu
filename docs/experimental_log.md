# Experimental Log — Enhanced IEEE 33-Bus (EVCS + WTDG + BESS) (Framework Version: `v2.0`)

## 1. Final Experimental Setup
- **Test System (`configs/base.yaml`):** Enhanced IEEE 33-bus balanced 3-phase radial distribution network ($U_{\text{base}} = 12.66\text{ kV}$, Slack Bus 1 at $1.00\text{ p.u.}$, 32 lines `L1–L32`, total nominal load $3.715\text{ MW}$ and $2.300\text{ MVAR}$ across Commercial, Industrial, and Residential zones; 4 Base DGs at Buses 18, 22, 25, 33 totaling $1020\text{ kW}$, $\text{PF} = 0.98$; 2 static capacitors at Bus 18 [$160\text{ kVAR}$] and Bus 33 [$225\text{ kVAR}$]).
- **Calibrated Framework Version (`v_final = v2.0`):** Explicit line capacitance `C1 = 3.4 nF/km`, `C0 = 1.6 nF/km` applied across all 32 branches (`BatchEdit Line..* C1=3.4 C0=1.6`) to resolve OpenDSS `nF/kft` vs `nF/km` default unit conversion discrepancy identified in Step 3 (`v1.0` → `v2.0`).
- **Simulation Engine:** Quasi-Static Time-Series (QSTS) 24-hour simulation (`mode=daily, stepsize=1h, number=24`) via Python + `opendssdirect`, deterministic across 16 core scenarios (`Case 1` to `Case 4.3.3`), 12 capacitance ablation runs (`sec_5`), and 35 parameter sensitivity sweeps (`evcs_scale`, `wind_scale`, `bess_ratio`).
- **Statistical & Rank Validation:** Relative percentage error ($\varepsilon_P, \varepsilon_Q, \varepsilon_S$) against Rago et al. (2026) Tables 8–10, global Spearman rank correlation ($\rho = 0.8235$, $p = 8.84 \times 10^{-5}$, $N = 16$), and within-group rank consistency across all 5 scenario families (`Case 2`, `Case 3`, `Case 4.1`, `Case 4.2`, `Case 4.3`: **5/5 = 100% consistent**).

---

## 2. Verified Quantitative Tables (Source of Truth for LaTeX `booktabs`)

### Table 1: Zonal Load Summary & 24-Hour Input Profile Statistics (`sec_1`, `v2.0`)
| Zone | Buses | Total Active Load (kW) | Total Reactive Load (kVAR) | Share of Active Load (%) |
| :--- | :---: | ---: | ---: | ---: |
| Commercial (`LS_Comm`) | 2–18 (17) | 1505.0 | 740.0 | 40.51 |
| Industrial (`LS_Ind`) | 19–25 (7) | 1290.0 | 610.0 | 34.72 |
| Residential (`LS_Res`) | 26–33 (8) | 920.0 | 950.0 | 24.76 |
| **Total Network** | **2–33 (32)** | **3715.0** | **2300.0** | **100.00** |

| Profile | Min (p.u.) | Max (p.u.) | Mean (p.u.) | Std (p.u.) | Peak Hour (h) |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `LS_Comm` | 0.5300 | 1.0000 | 0.7492 | 0.1753 | 15 |
| `LS_Ind` | 0.7100 | 1.0000 | 0.8450 | 0.0914 | 14 |
| `LS_Res` | 0.5800 | 1.0000 | 0.7779 | 0.1280 | 22 |
| `EV_Comm` | 0.0000 | 1.0000 | 0.1225 | 0.2805 | 11 |
| `EV_Ind` | 0.0000 | 1.0000 | 0.3500 | 0.3632 | 17 |
| `EV_Res` | 0.0000 | 1.0000 | 0.1642 | 0.3255 | 19 |
| `Wind_PU` | 0.0320 | 0.0620 | 0.0465 | 0.0090 | 15 |
| `BESS_12D_12C` | -0.4200 | 0.2200 | -0.1000 | 0.3269 | 13 |
| `BESS_12C_12D` | -0.2200 | 0.1800 | -0.0200 | 0.2043 | 1 |
| `BESS_4D_4C_3X` | -0.2500 | 0.2000 | -0.0250 | 0.2298 | 5 |

### Table 2: Main 16-Scenario Performance Summary (`sec_4`, `v2.0`)
| Scenario | Ref Case | BESS Sched | $P_{\text{loss}}$ (kWh) | $\Delta P$ (%) | $Q_{\text{loss}}$ (kVARh) | $\Delta Q$ (%) | $S_{\text{loss}}$ (kVAh) | $\Delta S$ (%) | $\Delta S$ vs Case 1 (%) | $\text{TVD}_{\text{ave}}$ (p.u.) | $\Delta\text{TVD}$ (%) | $V_{\min}$ (p.u.) | Bus / Hour | $P_{\max}^{\text{sub}}$ (kW) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: |
| Case 1 | Case 1 | None | 1424.07 | 0.00 | 809.93 | 0.00 | 1638.28 | 0.00 | 0.00 | 0.92402 | 0.00 | 0.9446 | 14 / 15h | 2547.47 |
| Case 2.1 | Case 1 | None | 1450.20 | +1.83 | 823.91 | +1.73 | 1667.91 | +1.81 | +1.81 | 0.93228 | +0.89 | 0.9446 | 14 / 15h | 3048.04 |
| Case 2.2 | Case 1 | None | 1518.47 | +6.63 | 870.98 | +7.54 | 1750.53 | +6.85 | +6.85 | 0.95252 | +3.08 | 0.9434 | 14 / 11h | 3510.62 |
| Case 2.3 | Case 1 | None | 1638.31 | +15.04 | 950.12 | +17.31 | 1893.88 | +15.60 | +15.60 | 0.97997 | +6.06 | 0.9367 | 14 / 11h | 4130.39 |
| Case 3.1 | Case 2.3 | None | 1512.04 | -7.71 | 860.59 | -9.42 | 1739.79 | -8.14 | +6.20 | 0.92609 | -5.50 | 0.9405 | 14 / 11h | 4063.51 |
| Case 3.2 | Case 2.3 | None | 1514.85 | -7.54 | 863.98 | -9.07 | 1743.91 | -7.92 | +6.45 | 0.93142 | -4.95 | 0.9397 | 14 / 11h | 4063.08 |
| Case 3.3 | Case 2.3 | None | 1521.00 | -7.16 | 869.84 | -8.45 | 1752.16 | -7.48 | +6.95 | 0.93646 | -4.44 | 0.9390 | 14 / 11h | 4062.75 |
| Case 4.1.1 | Case 3.1 | `12D-12C` | 1620.51 | +7.17 | 939.29 | +9.14 | 1873.05 | +7.66 | +14.33 | 0.96436 | +4.13 | 0.9409 | 14 / 15h | 3968.86 |
| Case 4.1.2 | Case 3.1 | `12C-12D` | 1530.72 | +1.24 | 875.93 | +1.78 | 1763.62 | +1.37 | +7.65 | 0.94127 | +1.64 | 0.9358 | 14 / 11h | 4155.78 |
| Case 4.1.3 | Case 3.1 | `4D-4C-3X` | 1538.80 | +1.77 | 882.28 | +2.52 | 1773.79 | +1.95 | +8.27 | 0.94408 | +1.94 | 0.9417 | 14 / 11h | 3976.02 |
| Case 4.2.1 | Case 3.2 | `12D-12C` | 1618.13 | +6.82 | 937.39 | +8.50 | 1870.04 | +7.23 | +14.15 | 0.96457 | +3.56 | 0.9411 | 14 / 15h | 3968.34 |
| Case 4.2.2 | Case 3.2 | `12C-12D` | 1533.19 | +1.21 | 876.98 | +1.50 | 1766.28 | +1.28 | +7.81 | 0.93969 | +0.89 | 0.9356 | 14 / 11h | 4155.70 |
| Case 4.2.3 | Case 3.2 | `4D-4C-3X` | 1536.48 | +1.43 | 879.82 | +1.83 | 1770.55 | +1.53 | +8.07 | 0.94079 | +1.01 | 0.9431 | 14 / 11h | 3977.24 |
| Case 4.3.1 | Case 3.3 | `12D-12C` | 1617.62 | +6.35 | 936.94 | +7.71 | 1869.37 | +6.69 | +14.11 | 0.96689 | +3.25 | 0.9414 | 14 / 11h | 3967.79 |
| Case 4.3.2 | Case 3.3 | `12C-12D` | 1533.84 | +0.84 | 878.52 | +1.00 | 1767.61 | +0.88 | +7.89 | 0.94235 | +0.63 | 0.9358 | 14 / 11h | 4155.77 |
| Case 4.3.3 | Case 3.3 | `4D-4C-3X` | 1542.50 | +1.41 | 884.78 | +1.72 | 1778.24 | +1.49 | +8.54 | 0.94449 | +0.86 | 0.9422 | 14 / 11h | 3977.00 |

### Table 3: Benchmark Validation against Rago et al. (2026) (`sec_4`, `v2.0`)
| Scenario | $P_{\text{sim}}$ (kWh) | $P_{\text{ref}}$ (kWh) | $\varepsilon_P$ (%) | $Q_{\text{sim}}$ (kVARh) | $Q_{\text{ref}}$ (kVARh) | $\varepsilon_Q$ (%) | $S_{\text{sim}}$ (kVAh) | $S_{\text{ref}}$ (kVAh) | $\varepsilon_S$ (%) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Case 1 | 1424.07 | 1393.52 | +2.19 | 809.93 | 849.55 | -4.66 | 1638.28 | 1631.12 | +0.44 |
| Case 2.1 | 1450.20 | 1415.58 | +2.45 | 823.91 | 861.17 | -4.33 | 1667.91 | 1656.95 | +0.66 |
| Case 2.2 | 1518.47 | 1469.15 | +3.36 | 870.98 | 896.70 | -2.87 | 1750.53 | 1721.18 | +1.71 |
| Case 2.3 | 1638.31 | 1570.46 | +4.32 | 950.12 | 963.03 | -1.34 | 1893.88 | 1842.22 | +2.80 |
| Case 3.1 | 1512.04 | 1420.13 | +6.47 | 860.59 | 861.91 | -0.15 | 1739.79 | 1661.22 | +4.73 |
| Case 3.2 | 1514.85 | 1423.49 | +6.42 | 863.98 | 865.38 | -0.16 | 1743.91 | 1665.90 | +4.68 |
| Case 3.3 | 1521.00 | 1424.27 | +6.79 | 869.84 | 868.10 | +0.20 | 1752.16 | 1667.98 | +5.05 |
| Case 4.1.1 | 1620.51 | 1458.85 | +11.08 | 939.29 | 889.67 | +5.58 | 1873.05 | 1708.73 | +9.62 |
| Case 4.1.2 | 1530.72 | 1429.74 | +7.06 | 875.93 | 870.89 | +0.58 | 1763.62 | 1674.10 | +5.35 |
| Case 4.1.3 | 1538.80 | 1434.52 | +7.27 | 882.28 | 875.32 | +0.80 | 1773.79 | 1680.49 | +5.55 |
| Case 4.2.1 | 1618.13 | 1460.86 | +10.77 | 937.39 | 892.15 | +5.07 | 1870.04 | 1711.74 | +9.25 |
| Case 4.2.2 | 1533.19 | 1430.35 | +7.19 | 876.98 | 872.04 | +0.57 | 1766.28 | 1675.22 | +5.44 |
| Case 4.2.3 | 1536.48 | 1435.00 | +7.07 | 879.82 | 874.64 | +0.59 | 1770.55 | 1680.54 | +5.36 |
| Case 4.3.1 | 1617.62 | 1465.08 | +10.41 | 936.94 | 896.19 | +4.55 | 1869.37 | 1717.45 | +8.85 |
| Case 4.3.2 | 1533.84 | 1433.10 | +7.03 | 878.52 | 874.60 | +0.45 | 1767.61 | 1678.90 | +5.28 |
| Case 4.3.3 | 1542.50 | 1438.17 | +7.25 | 884.78 | 877.70 | +0.81 | 1778.24 | 1684.84 | +5.54 |

- **Benchmark Summary:** Mean $|\varepsilon_S| = 5.02\%$, Max $|\varepsilon_S| = 9.62\%$, Global Spearman $\rho_S = 0.8235$ ($p = 8.84 \times 10^{-5}$), Within-group rank consistency = **5/5 groups (100%)**.

### Table 4: Line Capacitance Calibration Ablation (`sec_5`, `v2.0`)
| Variant ID | Case | $P_{\text{loss}}$ (kWh) | $Q_{\text{loss}}$ (kVARh) | $S_{\text{loss}}$ (kVAh) | $\varepsilon_Q$ (%) | $\varepsilon_S$ (%) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `v1_default_c1` (`11.155 nF/km`) | Case 1 | 1416.47 | 464.76 | 1490.77 | -45.29 | -8.60 |
| `v1_default_c1` (`11.155 nF/km`) | Case 2.3 | 1630.53 | 605.99 | 1739.50 | -37.07 | -5.58 |
| `v1_default_c1` (`11.155 nF/km`) | Case 3.1 | 1504.44 | 515.48 | 1590.30 | -40.19 | -4.27 |
| `v1_default_c1` (`11.155 nF/km`) | Case 4.1.2 | 1523.07 | 531.08 | 1613.00 | -39.02 | -3.65 |
| `v2_calibrated_c1` (`3.4/1.6 nF/km`) | Case 1 | 1424.07 | 809.93 | 1638.28 | -4.66 | +0.44 |
| `v2_calibrated_c1` (`3.4/1.6 nF/km`) | Case 2.3 | 1638.31 | 950.12 | 1893.88 | -1.34 | +2.80 |
| `v2_calibrated_c1` (`3.4/1.6 nF/km`) | Case 3.1 | 1512.04 | 860.59 | 1739.79 | -0.15 | +4.73 |
| `v2_calibrated_c1` (`3.4/1.6 nF/km`) | Case 4.1.2 | 1530.72 | 875.93 | 1763.62 | +0.58 | +5.35 |
| `zero_c1` (`0/0 nF/km`) | Case 1 | 1427.42 | 961.23 | 1720.90 | +13.15 | +5.50 |
| `zero_c1` (`0/0 nF/km`) | Case 2.3 | 1641.74 | 1100.96 | 1976.72 | +14.32 | +7.30 |
| `zero_c1` (`0/0 nF/km`) | Case 3.1 | 1515.40 | 1011.88 | 1822.18 | +17.40 | +9.69 |
| `zero_c1` (`0/0 nF/km`) | Case 4.1.2 | 1534.10 | 1027.09 | 1846.18 | +17.94 | +10.28 |

### Table 5: Selected Multi-Parameter Sensitivity Sweeps (`sec_5`, `v2.0`)
| Sweep Parameter | Value | Case | $P_{\text{loss}}$ (kWh) | $S_{\text{loss}}$ (kVAh) | $\text{TVD}_{\text{ave}}$ (p.u.) | $V_{\min}$ (p.u.) | $V_{\min} < 0.95$ |
| :--- | ---: | :--- | ---: | ---: | ---: | ---: | :---: |
| `evcs_scale` | 0.50 | Case 2.3 | 1513.56 | 1743.59 | 0.95205 | 0.9417 | True |
| `evcs_scale` | 1.00 | Case 2.3 | 1638.31 | 1893.88 | 0.97997 | 0.9367 | True |
| `evcs_scale` | 1.50 | Case 2.3 | 1798.66 | 2089.82 | 1.00771 | 0.9317 | True |
| `evcs_scale` | 1.50 | Case 3.1 | 1670.69 | 1933.70 | 0.95401 | 0.9356 | True |
| `evcs_scale` | 1.50 | Case 4.1.2 | 1690.75 | 1959.12 | 0.96906 | 0.9308 | True |
| `wind_scale` | 0.50 | Case 3.1 | 1573.99 | 1815.35 | 0.95311 | 0.9386 | True |
| `wind_scale` | 2.00 | Case 3.1 | 1396.20 | 1598.78 | 0.87197 | 0.9443 | True |
| `wind_scale` | 2.00 | Case 4.1.2 | 1418.50 | 1628.08 | 0.89755 | 0.9381 | True |
| `bess_ratio` | 0.00 | Case 4.1.1 | 1524.09 | 1754.29 | 0.93536 | 0.9394 | True |
| `bess_ratio` | 0.45 | Case 4.1.1 | 1679.30 | 1945.90 | 0.97818 | 0.9373 | True |
| `bess_ratio` | 0.45 | Case 4.1.2 | 1540.27 | 1775.10 | 0.94372 | 0.9342 | True |
| `bess_ratio` | 0.45 | Case 4.1.3 | 1552.21 | 1790.24 | 0.94740 | 0.9422 | True |

---

## 3. Figure Registry (Mapping Files to Scientific Claims)
- `results/figures/fig01_input_profiles.{pdf,png}` — **[Section 4.1]** 3-panel 24h normalized input profiles (`LS_*`, `EV_*`, `Wind_PU` + 3 BESS schedules); highlights daytime overlap between `EV_Comm` peak (11h) and commercial base load (`LS_Comm`).
- `results/figures/fig02_losses_and_benchmark.{pdf,png}` — **[Section 4.2]** 2-panel comparison of 24h $S_{\text{loss}}$ across all 16 cases (`v2.0` vs Rago et al. 2026) and relative percentage errors ($\varepsilon_P, \varepsilon_Q, \varepsilon_S$).
- `results/figures/fig03_tvd_comparison.{pdf,png}` — **[Section 4.2]** Bar chart of $\text{TVD}_{\text{ave}}$ across all 16 cases compared against Case 1 baseline (`0.92402 p.u.`).
- `results/figures/fig04_bus18_voltage_24h.{pdf,png}` — **[Section 4.3]** 5-panel 24-hour voltage curve at sensitive tail Bus 18 across all scenario groups with `0.95 p.u.` threshold.
- `results/figures/fig05_voltage_profile_33bus.{pdf,png}` — **[Section 4.3]** 5-panel 24h-mean 33-bus voltage profile with Buses 10–18 inset zoom, proving voltage trough at Bus 14 and local boost at Buses 18 & 33.
- `results/figures/fig06_branch_losses.{pdf,png}` — **[Section 4.3]** 2-panel branch active loss distribution across all 32 lines (`L1–L32`) and Top 12 highest-loss lines (`L2, L5, L3, L4, L1, L7, L27, L19...`).
- `results/figures/fig07_ablation_sensitivity.{pdf,png}` — **[Section 4.4]** 3-panel ablation (`v1.0` vs `v2.0` vs `C1=0`) and multi-parameter sensitivity (`evcs_scale`, `bess_ratio`).
- *Supplementary Figures:* `results/figures/supp/supp_fig01_pilot_c1_diagnosis.png` (Step 3 Pilot), `results/figures/supp/supp_fig02_wind_vmin_sensitivity.png` (`wind_scale` & $V_{\min}$ crossing).

---

## 4. Structured Results & Discussion Insights (4 Q1 Blocks)

### 4.1 Case Study & Input Data Characterization
- Lưới Enhanced IEEE 33-bus có tổng phụ tải $3.715\text{ MW} / 2.300\text{ MVAR}$ với vùng Thương mại chiếm tỷ trọng lớn nhất (`40.51%`), theo sau là Công nghiệp (`34.72%`) và Dân cư (`24.76%`).
- Đường cong phụ tải sạc EVCS (`250 kW/trạm`) phân tách rõ theo hành vi người dùng: thương mại đạt đỉnh `1.00 p.u.` lúc `11h`, công nghiệp có 3 đỉnh theo ca (`1h, 9h, 17h`), dân cư dồn vào buổi tối (`19h`). Trong khi đó, `Wind_PU` hiệu chuẩn dao động nhỏ (`0.032–0.062 p.u.`), khiến áp lực sụt áp giờ `11h` tại hành lang thương mại Nút 2–18 trở thành bài toán thách thức chính.

### 4.2 Core Results & Physical Mechanisms
- **Tác động phi tuyến của EVCS:** Khi mở rộng từ 0 lên 3, 6, 9 trạm sạc, $S_{\text{loss}}$ tăng lần lượt `+1.81%`, `+6.85%` và `+15.60%` theo quy luật $\Delta P = 3I^2R$. Tại điểm cao nhất (Case 2.3), tổn thất nhánh `L19` tăng vọt từ `1.97` lên `48.43 kWh` và `L2` đạt `446.81 kWh`.
- **Tập trung vs. Phân tán WTDG:** Cùng tổng công suất `1400 kW`, đặt tập trung `2×700 kW` tại trung tâm tải thương mại (Bus 11, 13 — Case 3.1) cắt giảm `-8.14%` $S_{\text{loss}}$ và `-5.50%` $\text{TVD}_{\text{ave}}$, hiệu quả hơn chia nhỏ ra 7 nút (`-7.92%`) hay 14 nút (`-7.48%`).
- **Vai trò quyết định của lịch BESS:** Lịch `12C-12D` đạt tổn thất thấp nhất trong mọi nhóm Case 4 (`1763.62–1767.61 kVAh`), còn `4D-4C-3X` nâng $V_{\min}$ giờ trưa (`11h`) tốt nhất (`0.9417–0.9431 p.u.`). Ngược lại, `12D-12C` xả sớm khi tải thấp và sạc nặng `-0.42 p.u.` suốt 12h chiều-tối gây tăng tổn thất `+6.69%` đến `+7.66%`.
- **Cơ chế không gian 33 nút:** Hiệu ứng nâng áp của Base DG18/DG33 và tụ bù 18/33 khiến điểm võng điện áp sâu nhất rơi vào nút trung gian **Bus 14** (`0.9367 p.u.` ở Case 2.3) thay vì nút cuối nhánh Bus 18.

### 4.3 Ablation, Sensitivity & Robustness Analysis
- **Hiệu chuẩn điện dung `C1/C0`:** Ablation chứng minh tham số mặc định `v1.0` gây sai số phản kháng `-45.29%` và bỏ qua điện dung (`C1=0`) gây sai số `+13.15%`, khẳng định tính bắt buộc của `v2.0` (`C1=3.4, C0=1.6 nF/km`).
- **Độ nhạy vận hành:** Tăng quy mô EVCS từ `0.5×` lên `1.5×` đẩy $S_{\text{loss}}$ ở Case 2.3 lên `2089.82 kVAh` (`+19.86%`) và kéo $V_{\min}$ xuống `0.9317 p.u.`; tăng `wind_scale` lên `2.0×` giảm $S_{\text{loss}}$ của Case 3.1 về `1598.78 kVAh`; tăng tỷ lệ BESS từ `0%` lên `45%` làm lộ rõ độ dốc tăng tổn thất bất lợi của lịch `12D-12C` (`+10.92%`) so với `12C-12D` (`+1.43%`).

### 4.4 Synthesis: Gap Resolution Matrix, Practical Implications & Limitations
- **Gap Resolution Matrix:** Toàn bộ 4 Research Gaps đều được chứng minh định lượng ở mức **Đạt 100%** trên phiên bản `v2.0` (chi tiết tại `notebooks/main_results_discussion.ipynb` Khối 4.4 và `docs/q1_quality_review.md`).
- **Hàm ý thực tiễn:** Cần điều phối sạc BESS tránh khung giờ cao điểm dân cư-thương mại chồng lấn và kết hợp tái cấu trúc/điều áp tại khu vực trung gian Bus 14 nếu mở rộng EVCS vượt mức `250 kW/trạm`.
- **Giới hạn kỹ thuật:** (1) BESS vận hành theo lịch cố định chưa xét giới hạn SoC và hiệu suất chuyển đổi; (2) mô hình lưới cân bằng 3 pha; (3) đặc tính gió `Wind_PU` thu được từ hiệu chuẩn ngược bài báo gốc.
