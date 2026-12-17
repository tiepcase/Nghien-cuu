# Step 5 Q1 Quality Review (`docs/q1_quality_review.md`)

**Vai trò đánh giá:** Reviewer chuyên ngành phân phối điện – năng lượng (*Energy Reports* / *Results in Engineering* / *IEEE Access* / *Electric Power Systems Research*)  
**Phiên bản kiểm định:** `v_final = v2.0` (sau đồng bộ Bước 5)

## 1. Đánh giá theo 5 Tiêu chí Chuẩn Q1

1. **Mức độ trả lời Research Gaps:**
   - **Gap 1 (Tái lập & Hiệu chuẩn ngược OpenDSS):** Đã giải quyết triệt để. Phát hiện sai lệch đơn vị điện dung `C1/C0` mặc định (`nF/kft` vs `nF/km`) từ Bước 3 đã được khắc phục tường minh ở `v2.0` (`C1=3.4 nF/km, C0=1.6 nF/km`), đưa sai số $Q_{\text{loss}}$ của Case 1 từ `-45.29%` (`v1.0`) về `-4.66%` (`v2.0`) và sai số $S_{\text{loss}}$ chỉ còn `+0.44%`. Điều này cũng giải thích và đồng nhất hoàn toàn sự khác biệt trước đây giữa bảng Excel cũ (`Ket_Qua_Mo_Phong_IEEE33.xlsx`, vốn chạy `v1.0`) với bảng số liệu trong bản thảo `Bai_Bao_Nghien_Cuu_IEEE33_v2.docx`.
   - **Gap 2 (Cơ chế không gian – thời gian 24h & 33 nút):** Đã chứng minh qua dữ liệu giờ tại Bus 18 (`fig04`), biên dạng 33 nút với điểm võng thực sự tại **Bus 14** (`V_min = 0.9367 p.u.` ở Case 2.3 lúc 11h, `fig05`), và phân rã tổn thất 32 nhánh (`fig06`, riêng `L2–L5` chiếm >57% tổng tổn thất).
   - **Gap 3 (Phân tán WTDG & Lịch trình BESS):** Đã định lượng rõ vì sao cấu hình tập trung `2×700 kW` tại Bus 11, 13 (Case 3.1) tối ưu hơn `7×200 kW` (Case 3.2) và `14×100 kW` (Case 3.3), đồng thời chứng minh lịch `12C-12D` đạt tổn thất thấp nhất trong nhóm Case 4, còn `4D-4C-3X` cân bằng tốt hơn điện áp giờ cao điểm trưa (`V_min = 0.9417–0.9431 p.u.`).
   - **Gap 4 (Ablation & Sensitivity):** Đã bổ sung đầy đủ ở `sec_5` (`fig07` + `supp_fig02`), bao gồm cắt bỏ `C1/C0` và quét độ nhạy EVCS (`0.5×–1.5×`), gió (`0.5×–2.0×`) và tỷ lệ BESS (`0%–45%`).

2. **Độ tin cậy thống kê & đối sánh công bằng:**
   - Đối chiếu đầy đủ 16 kịch bản với Rago et al. (2026): Tương quan thứ hạng toàn cục **Spearman $\rho = 0.8235$ ($p = 8.84 \times 10^{-5}$)** và **100% nhất quán thứ hạng nội bộ** trong cả 5 họ kịch bản (`Case 2`, `Case 3`, `Case 4.1`, `Case 4.2`, `Case 4.3`).
   - Lưu ý minh bạch về sai số cao hơn (`+8.85%` đến `+9.62%`) ở riêng các kịch bản `12D-12C` (`Case 4.1.1, 4.2.1, 4.3.1`): nguyên nhân vật lý là do lịch `12D-12C` xả nhẹ ban ngày (`+0.22`) và sạc mạnh vào buổi chiều-tối (`-0.42`) trùng với phụ tải dân cư và đỉnh `LS_Res`/`EV_Res`, khuếch đại độ nhạy với đường cong `Wind_PU` tái tạo gián tiếp.

3. **Chiều sâu giải thích cơ chế & Giới hạn thẳng thắn:**
   - Giải thích được cơ chế phi tuyến bậc hai $\Delta P = 3I^2R$ khi tăng EVCS (`+1.81%` → `+6.85%` → `+15.60%` $S_{\text{loss}}$), hiệu ứng nâng áp cục bộ của Base DG18/DG33 và tụ bù 18/33 làm điểm võng rơi vào Bus 14 thay vì Bus 18, và xung đột pha của BESS `12D-12C`.
   - Nêu rõ 3 giới hạn thực tế: (i) mô hình BESS dùng lịch cố định không xét ràng buộc SoC động, (ii) lưới cân bằng 3 pha chưa xét mất cân bằng pha, (iii) `Wind_PU` hiệu chuẩn ngược từ bài báo gốc thay vì chuỗi tốc độ gió thô nguyên thủy.

4. **Tính đầy đủ của bằng chứng phụ trợ:**
   - Đã có đủ Ablation `C1/C0` (`v1.0` vs `v2.0` vs `C1=0`), Sensitivity EVCS/Wind/BESS, và biểu đồ chẩn đoán Pilot Bước 3.

5. **Cấu trúc mạch truyện (Storyline):**
   - Mạch logic 4 khối (Input Data → Core 16-Case Performance & Spatial-Temporal Mechanism → Ablation & Sensitivity → Gap Matrix & Limitations) liền mạch, không trùng lặp.

## 2. Bảng Phân loại Chính thức: Bài báo chính vs. Phụ lục (Appendix)

| STT | Tài nguyên | Vị trí đặt | Ghi chú |
| :---: | :--- | :--- | :--- |
| 1 | `fig01_input_profiles.{pdf,png}` | **Bài báo chính (4.1)** | Đồ thị 24h Input (Base Load, EVCS, Wind_PU & BESS) |
| 2 | `fig02_losses_and_benchmark.{pdf,png}` | **Bài báo chính (4.2)** | Tổn thất $S_{\text{loss}}$ 16 cases & Sai số đối chiếu Rago 2026 |
| 3 | `fig03_tvd_comparison.{pdf,png}` | **Bài báo chính (4.2)** | So sánh $\text{TVD}_{\text{ave}}$ qua 16 cases |
| 4 | `fig04_bus18_voltage_24h.{pdf,png}` | **Bài báo chính (4.3)** | Điện áp 24h tại Bus 18 qua 5 nhóm |
| 5 | `fig05_voltage_profile_33bus.{pdf,png}` | **Bài báo chính (4.3)** | Biên dạng điện áp 33 nút + Zoom Bus 10–18 |
| 6 | `fig06_branch_losses.{pdf,png}` | **Bài báo chính (4.3)** | Phân bố tổn thất 32 nhánh & Top 12 nhánh trọng yếu |
| 7 | `fig07_ablation_sensitivity.{pdf,png}` | **Bài báo chính (4.4)** | Ablation `C1/C0` & Sensitivity EVCS/BESS |
| 8 | `supp_fig01_pilot_c1_diagnosis.png` | **Phụ lục (`supp_03`)** | Chẩn đoán hiệu chuẩn Pilot Bước 3 (`v1.0` vs `v2.0`) |
| 9 | `supp_fig02_wind_vmin_sensitivity.png` | **Phụ lục (`supp_02`)** | Độ nhạy `wind_scale` và ngưỡng $V_{\min}$ dưới `0.95 p.u.` |
