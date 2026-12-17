# Kết quả và Thảo luận — Bản thảo Duyệt trực quan (Notion Review Draft)

> **Phiên bản số liệu:** `v2.0` (đã đồng bộ 100% ở Bước 5; đối chiếu Rago et al., 2026)

---

## 4.1. Đối tượng nghiên cứu và Đặc trưng bộ dữ liệu đầu vào (Case Study & Input Data)

| Phân vùng phụ tải | Các nút áp dụng | Tổng công suất tác dụng (kW) | Tổng công suất phản kháng (kVAR) | Tỷ trọng công suất tác dụng (%) |
| :--- | :---: | ---: | ---: | ---: |
| Thương mại (`LS_Comm`) | Nút 2–18 (17 nút) | 1505.0 | 740.0 | 40.51 |
| Công nghiệp (`LS_Ind`) | Nút 19–25 (7 nút) | 1290.0 | 610.0 | 34.72 |
| Dân cư (`LS_Res`) | Nút 26–33 (8 nút) | 920.0 | 950.0 | 24.76 |
| **Toàn lưới Enhanced IEEE 33-bus** | **Nút 2–33 (32 nút)** | **3715.0** | **2300.0** | **100.00** |

![Hình 1: Đặc tính chuỗi thời gian 24 giờ của phụ tải nền, EVCS, Wind_PU và lịch trình BESS](../../results/figures/fig01_input_profiles.png)

* **Mục tiêu kiểm chứng:** Làm rõ cấu trúc phân vùng phụ tải của lưới Enhanced IEEE 33-bus ($12.66\text{ kV}$, tích hợp 4 Base DGs tổng $1020\text{ kW}$ tại Nút 18, 22, 25, 33 và 2 tụ bù tại Nút 18 [$160\text{ kVAR}$], Nút 33 [$225\text{ kVAR}$]) cùng tính bất đối xứng theo giờ của dữ liệu đầu vào (Hình 1).
* **Đặc trưng định lượng:** Vùng Thương mại chiếm tỷ trọng lớn nhất (`40.51%`, $1505\text{ kW}$) đạt đỉnh phụ tải nền lúc `15h`; vùng Công nghiệp (`34.72%`, $1290\text{ kW}$) đạt đỉnh lúc `14h`; vùng Dân cư (`24.76%`, $920\text{ kW}$) đạt đỉnh vào buổi tối lúc `22h`. Phụ tải sạc xe điện (`250 kW/trạm`) thể hiện sự lệch pha rõ rệt: `EV_Comm` đạt đỉnh nhọn `1.00 p.u.` lúc `11h`, `EV_Ind` có 3 đỉnh theo ca (`1h, 9h, 17h`), còn `EV_Res` tập trung vào `19h`. Trong khi đó, đường cong gió `Wind_PU` dao động ở mức thấp (`0.032–0.062 p.u.`, trung bình `0.0465 p.u.`).
* **Ý nghĩa thách thức:** Sự cộng hưởng giữa đỉnh sạc `EV_Comm` lúc `11h` với phụ tải nền ban ngày cao trên tuyến thương mại dài (Nút 2–18) trong điều kiện nguồn gió phát thấp tạo áp lực sụt áp và tổn thất lớn, đóng vai trò phép thử nghiêm ngặt cho các phương án tích hợp WTDG và BESS.

---

## 4.2. Tổng hợp hiệu năng 16 kịch bản & Đối chiếu Rago et al. (2026)

| Kịch bản | Tham chiếu | Lịch BESS | $P_{\text{loss}}$ (kWh) | $\Delta P$ (%) | $Q_{\text{loss}}$ (kVARh) | $\Delta Q$ (%) | $S_{\text{loss}}$ (kVAh) | $\Delta S$ (%) | $\text{TVD}_{\text{ave}}$ (p.u.) | $\Delta\text{TVD}$ (%) | $V_{\min}$ (p.u.) | $\varepsilon_S$ vs Rago (%) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Case 1 | — | — | 1424.07 | 0.00 | 809.93 | 0.00 | 1638.28 | 0.00 | 0.92402 | 0.00 | 0.9446 | +0.44 |
| Case 2.1 | Case 1 | — | 1450.20 | +1.83 | 823.91 | +1.73 | 1667.91 | +1.81 | 0.93228 | +0.89 | 0.9446 | +0.66 |
| Case 2.2 | Case 1 | — | 1518.47 | +6.63 | 870.98 | +7.54 | 1750.53 | +6.85 | 0.95252 | +3.08 | 0.9434 | +1.71 |
| Case 2.3 | Case 1 | — | 1638.31 | +15.04 | 950.12 | +17.31 | 1893.88 | +15.60 | 0.97997 | +6.06 | 0.9367 | +2.80 |
| Case 3.1 | Case 2.3 | — | 1512.04 | -7.71 | 860.59 | -9.42 | 1739.79 | -8.14 | 0.92609 | -5.50 | 0.9405 | +4.73 |
| Case 3.2 | Case 2.3 | — | 1514.85 | -7.54 | 863.98 | -9.07 | 1743.91 | -7.92 | 0.93142 | -4.95 | 0.9397 | +4.68 |
| Case 3.3 | Case 2.3 | — | 1521.00 | -7.16 | 869.84 | -8.45 | 1752.16 | -7.48 | 0.93646 | -4.44 | 0.9390 | +5.05 |
| Case 4.1.1 | Case 3.1 | `12D-12C` | 1620.51 | +7.17 | 939.29 | +9.14 | 1873.05 | +7.66 | 0.96436 | +4.13 | 0.9409 | +9.62 |
| Case 4.1.2 | Case 3.1 | `12C-12D` | 1530.72 | +1.24 | 875.93 | +1.78 | 1763.62 | +1.37 | 0.94127 | +1.64 | 0.9358 | +5.35 |
| Case 4.1.3 | Case 3.1 | `4D-4C-3X` | 1538.80 | +1.77 | 882.28 | +2.52 | 1773.79 | +1.95 | 0.94408 | +1.94 | 0.9417 | +5.55 |
| Case 4.2.1 | Case 3.2 | `12D-12C` | 1618.13 | +6.82 | 937.39 | +8.50 | 1870.04 | +7.23 | 0.96457 | +3.56 | 0.9411 | +9.25 |
| Case 4.2.2 | Case 3.2 | `12C-12D` | 1533.19 | +1.21 | 876.98 | +1.50 | 1766.28 | +1.28 | 0.93969 | +0.89 | 0.9356 | +5.44 |
| Case 4.2.3 | Case 3.2 | `4D-4C-3X` | 1536.48 | +1.43 | 879.82 | +1.83 | 1770.55 | +1.53 | 0.94079 | +1.01 | 0.9431 | +5.36 |
| Case 4.3.1 | Case 3.3 | `12D-12C` | 1617.62 | +6.35 | 936.94 | +7.71 | 1869.37 | +6.69 | 0.96689 | +3.25 | 0.9414 | +8.85 |
| Case 4.3.2 | Case 3.3 | `12C-12D` | 1533.84 | +0.84 | 878.52 | +1.00 | 1767.61 | +0.88 | 0.94235 | +0.63 | 0.9358 | +5.28 |
| Case 4.3.3 | Case 3.3 | `4D-4C-3X` | 1542.50 | +1.41 | 884.78 | +1.72 | 1778.24 | +1.49 | 0.94449 | +0.86 | 0.9422 | +5.54 |

![Hình 2: So sánh tổn thất biểu kiến 24 giờ S_loss và sai số tương đối với Rago et al. (2026)](../../results/figures/fig02_losses_and_benchmark.png)

![Hình 3: So sánh chỉ số độ lệch điện áp tổng trung bình TVD_ave qua 16 kịch bản](../../results/figures/fig03_tvd_comparison.png)

* **Tác động phi tuyến của EVCS (Case 2):** Khi tăng số trạm sạc từ 0 lên 3, 6 và 9 trạm (`250 kW/trạm`), $S_{\text{loss}}$ tăng phi tuyến lần lượt `+1.81%`, `+6.85%` và `+15.60%` (`1638.28 → 1893.88 kVAh`), đồng thời $\text{TVD}_{\text{ave}}$ tăng `+6.06%` (`0.92402 → 0.97997 p.u.`) do quy luật tổn thất tỷ lệ bình phương dòng điện ($\Delta P = 3I^2R$).
* **Tập trung vs. Phân tán WTDG (Case 3):** Giữ tổng công suất $1400\text{ kW}$, cấu hình tập trung `2×700 kW` tại Bus 11, 13 (Case 3.1) cho hiệu quả cao nhất: giảm `-8.14%` $S_{\text{loss}}$ (`1739.79 kVAh`) và `-5.50%` $\text{TVD}_{\text{ave}}$ (`0.92609 p.u.`), vượt trội so với chia nhỏ ra 7 nút (`-7.92%`) và 14 nút (`-7.48%`) nhờ bơm công suất tập trung ngay trọng tâm tải thương mại.
* **Vai trò lịch trình BESS (Case 4) & Độ tin cậy tái lập:** Trong mọi nhóm công suất, lịch `12C-12D` đạt tổn thất thấp nhất (`1763.62–1767.61 kVAh`, chỉ nhỉnh hơn Case 3 từ `+0.88%` đến `+1.37%`), trong khi `12D-12C` làm tổn thất tăng vọt `+6.69%` đến `+7.66%` do pha sạc nặng `-0.42 p.u.` rơi vào 12 giờ chiều-tối trùng cao điểm dân cư. Đối chiếu Rago et al. (2026), sai số $\varepsilon_S$ toàn bộ 16 kịch bản đạt trung bình `5.02%` (Case 1 chỉ `+0.44%`), **Spearman $\rho = 0.8235$ ($p = 8.84 \times 10^{-5}$)** và **nhất quán thứ hạng 100%** trong cả 5 nhóm.

---

## 4.3. Cơ chế không gian – thời gian: Điện áp Bus 18, Biên dạng 33 nút & Tổn thất nhánh

![Hình 4: Diễn biến điện áp 24 giờ tại nút cuối tuyến Bus 18 qua 5 nhóm kịch bản](../../results/figures/fig04_bus18_voltage_24h.png)

![Hình 5: Biên dạng điện áp trung bình 24 giờ dọc 33 nút kèm khung zoom Bus 10–18](../../results/figures/fig05_voltage_profile_33bus.png)

![Hình 6: Phân bố tổn thất công suất tác dụng trên 32 nhánh đường dây và Top 12 nhánh trọng yếu](../../results/figures/fig06_branch_losses.png)

* **Biến thiên 24h & Tác động bù trưa của `4D-4C-3X` (Hình 4):** Đường cong điện áp tại Bus 18 sụt mạnh nhất lúc `11h` (đỉnh `EV_Comm`), chạm gần `0.940 p.u.` ở Case 2.3. Tuy `12C-12D` đạt tổng tổn thất 24h thấp nhất, lịch này lại đang ở pha sạc vào giờ `11h` nên làm $V_{\min}$ hạ xuống `0.9356–0.9358 p.u.`; ngược lại, lịch luân phiên `4D-4C-3X` chuyển sang pha xả ở khung `9h–12h`, giúp nâng $V_{\min}$ lên `0.9417–0.9431 p.u.`.
* **Điểm võng thực sự tại Bus 14 (Hình 5):** Khác với lưới IEEE 33-bus truyền thống có điện áp thấp nhất tại cuối nhánh Bus 18, lưới Enhanced IEEE 33-bus có Base DG18 (`195 kW`) + tụ bù `160 kVAR` tại Bus 18 và Base DG33 (`285 kW`) + tụ bù `225 kVAR` tại Bus 33 tạo hiệu ứng nâng áp cục bộ ở cuối nhánh, đẩy điểm võng sâu nhất toàn lưới về nút trung gian **Bus 14** (`0.9367 p.u.` ở Case 2.3 lúc `11h`).
* **Phân bố tổn thất 32 nhánh (Hình 6):** Tổn thất tập trung chủ yếu trên 4 nhánh đầu trục thương mại `L2` (`446.81 kWh` ở Case 2.3), `L5` (`275.76 kWh`), `L3` (`166.96 kWh`) và `L4` (`144.55 kWh`), chiếm trên `57%` tổng $P_{\text{loss}}$. Khi tích hợp cụm EVCS công nghiệp tại Bus 19–22, nhánh `L19` chứng kiến mức tăng đột biến từ `1.97 kWh` (Case 1) lên `48.43 kWh` (Case 2.3).

---

## 4.4. Khảo sát cắt bỏ thành phần (Ablation) và Độ nhạy đa tham số (Sensitivity)

| Thí nghiệm | Biến số / Giá trị | Kịch bản | $P_{\text{loss}}$ (kWh) | $Q_{\text{loss}}$ (kVARh) | $S_{\text{loss}}$ (kVAh) | $V_{\min}$ (p.u.) | Ghi chú kiểm chứng |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| Ablation `C1/C0` | `v1.0` Default (`11.155 nF/km`) | Case 1 | 1416.47 | 464.76 | 1490.77 | 0.9448 | $\varepsilon_Q = -45.29\%$ |
| Ablation `C1/C0` | `v2.0` Calibrated (`3.4/1.6 nF/km`) | Case 1 | 1424.07 | 809.93 | 1638.28 | 0.9446 | $\varepsilon_Q = -4.66\%$, $\varepsilon_S = +0.44\%$ |
| Ablation `C1/C0` | `C1=0, C0=0 nF/km` | Case 1 | 1427.42 | 961.23 | 1720.90 | 0.9445 | $\varepsilon_Q = +13.15\%$ |
| Sensitivity EVCS | `0.5×` → `1.5×` (`250 kW`) | Case 2.3 | 1513.56 → 1798.66 | 865.58 → 1064.04 | 1743.59 → 2089.82 | 0.9417 → 0.9317 | Tăng $+19.86\%$ $S_{\text{loss}}$ |
| Sensitivity Wind | `0.5×` → `2.0×` (`Wind_PU`) | Case 3.1 | 1573.99 → 1396.20 | 904.46 → 778.94 | 1815.35 → 1598.78 | 0.9386 → 0.9443 | Giảm $-11.93\%$ $S_{\text{loss}}$ |
| Sensitivity BESS | `0%` → `45%` (`12D-12C`) | Case 4.1.1 | 1524.09 → 1679.30 | 868.71 → 983.09 | 1754.29 → 1945.90 | 0.9394 → 0.9373 | Tăng $+10.92\%$ $S_{\text{loss}}$ |
| Sensitivity BESS | `0%` → `45%` (`12C-12D`) | Case 4.1.2 | 1519.40 → 1540.27 | 868.57 → 882.36 | 1750.14 → 1775.10 | 0.9390 → 0.9342 | Chỉ tăng $+1.43\%$ $S_{\text{loss}}$ |

![Hình 7: Khảo sát cắt bỏ hiệu chuẩn điện dung C1/C0 và Độ nhạy theo EVCS, BESS](../../results/figures/fig07_ablation_sensitivity.png)

* **Tính tất yếu của hiệu chuẩn `C1/C0`:** Kết quả cắt bỏ cho thấy chỉ một sai khác đơn vị mặc định `nF/kft` vs `nF/km` đã làm $Q_{\text{loss}}$ lệch tới `-45.29%`; khai báo tường minh `C1=3.4, C0=1.6 nF/km` (`v2.0`) là điều kiện cần để tái lập chính xác cả công suất tác dụng lẫn phản kháng.
* **Biên vận hành theo độ nhạy:** Khi công suất trạm sạc tăng lên `1.5×` ($375\text{ kW/trạm}$), ngay cả khi có WTDG + BESS (`Case 4.1.2`), $V_{\min}$ vẫn tụt xuống `0.9308 p.u.` dưới ngưỡng `0.95 p.u.`, chỉ ra rằng ở mức tải sạc cao, mạng lưới cần điều chỉnh lịch xả động hoặc nâng cấp điều áp thay vì chỉ dựa vào công suất gió nền thấp.

---

## 4.5. Thảo luận tổng hợp: Giải quyết Research Gaps, Hàm ý thực tiễn & Giới hạn

| Research Gap | Mục tiêu | Bằng chứng định lượng (`v2.0`) | Đánh giá |
| :--- | :--- | :--- | :---: |
| **Gap 1:** Tái lập & hiệu chuẩn OpenDSS | Mục tiêu 1 | Case 1 $\varepsilon_S = +0.44\%$, Spearman $\rho=0.8235$, nhất quán 100% 5 nhóm | **Đạt** |
| **Gap 2:** Cơ chế 24h & không gian 33 nút | Mục tiêu 2 | Điểm võng Bus 14 (`0.9367 p.u.`), `L2–L5` chiếm >57% $P_{\text{loss}}$ | **Đạt** |
| **Gap 3:** Phân tán WTDG & Lịch BESS | Mục tiêu 2 | `2×700 kW` giảm `-8.14%` $S_{\text{loss}}$; `12C-12D` ít tổn thất nhất; `4D-4C-3X` nâng $V_{\min}$ | **Đạt** |
| **Gap 4:** Ablation & Sensitivity | Mục tiêu 3 | Ablation `C1/C0` + quét EVCS (`0.5–1.5×`), Wind (`0.5–2.0×`), BESS (`0–45%`) | **Đạt** |

* **Hàm ý thực tiễn:** Khi vận hành lưới phân phối có EVCS thương mại công suất lớn, lịch BESS cần tránh pha sạc trùng giờ cao điểm dân cư tối và ưu tiên hỗ trợ khung `10h–12h`; đồng thời công tác giám sát điện áp nên tập trung vào các nút trung gian giữa hai điểm bù (như Bus 14) bên cạnh nút cuối tuyến.
* **Giới hạn khách quan:** (1) BESS sử dụng lịch cố định chưa xét giới hạn SoC và hiệu suất nạp/xả; (2) giả thiết lưới cân bằng 3 pha; (3) đường cong `Wind_PU` hiệu chuẩn ngược từ bài báo gốc thay cho dữ liệu gió thô nguyên thủy.
