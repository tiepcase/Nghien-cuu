# Idea & Research Alignment — Enhanced IEEE 33-Bus (EVCS + WTDG + BESS)

## 1. Target Journal & Scope
- **Lĩnh vực & Tạp chí mục tiêu (phù hợp định hướng Independent Validation, Physical Mechanism & Sensitivity hiện tại):** *Energy Reports*, *Results in Engineering*, *IEEE Access*, hoặc chuyên mục phân tích đánh giá/kiểm chứng chuẩn (*benchmarking & impact assessment*) của *Electric Power Systems Research*. *(Ghi chú: Nếu nhắm tới các tạp chí Q1 top đầu thiên về phát minh thuật toán như Applied Energy, cần bổ sung Giai đoạn 2 với đóng góp phương pháp mới, ví dụ điều khiển BESS thích ứng có ràng buộc SoC để nâng $V_{\min}$ tại Bus 14 lên $\ge 0.95\text{ p.u.}$).*
- **Tài liệu hướng dẫn cấu trúc:** File `template/Research Article template and guidance.docx` (xuất xứ từ hướng dẫn viết bài của tạp chí Elsevier *COMPAG*) chỉ được sử dụng để tham khảo **cấu trúc học thuật chuẩn của Elsevier** (Abstract $\le 400$ từ, Introduction 3 thành phần, tách Results và Discussion), không áp dụng scope hay quy chuẩn trích dẫn đặc thù của *COMPAG*.
- **Scope:** Phân tích trào lưu công suất chuỗi thời gian 24 giờ (Quasi-Static Time-Series — QSTS), đánh giá tác động tích hợp đồng thời trạm sạc nhanh xe điện (EVCS), nguồn điện gió phân tán (WTDG) và hệ thống lưu trữ năng lượng pin (BESS) trên lưới phân phối chuẩn cải tiến Enhanced IEEE 33-bus (12.66 kV), đối chiếu kiểm chứng độc lập với công trình tham chiếu của Rago et al. (2026).

## 2. Research Gaps (Khoảng trống nghiên cứu)
1. **Gap 1 — Thiếu tái lập độc lập và chuẩn hóa bộ tham số mở cho OpenDSS:** Công trình gốc của Rago et al. (2026) dùng MATLAB + thuật toán DE nhưng chưa công bố đầy đủ bảng chuỗi dữ liệu rời rạc 24 giờ, giá trị hiệu chuẩn các nguồn Base DG và quy chuẩn khai báo điện dung đường dây (`C1`, `C0`) khi tái lập trên phần mềm mã nguồn mở OpenDSS (đặc biệt dễ mắc sai lệch chuyển đổi đơn vị mặc định `nF/kft` vs `nF/km` trong `opendssdirect`).
2. **Gap 2 — Thiếu phân tích cơ chế vật lý theo thời gian (24h) và không gian (33 nút / 32 nhánh):** Các nghiên cứu tối ưu thường chỉ báo cáo tổng tổn thất cuối ngày mà chưa mổ xẻ diễn biến sụt áp từng giờ tại nút nhạy cảm (Bus 18, Bus 14), hiện tượng nâng áp cục bộ nhờ Base DG/tụ bù, và sự phân bố lại tổn thất trên 32 nhánh đường dây.
3. **Gap 3 — Chưa làm rõ đánh đổi khi phân tán vs. tập trung WTDG và tác động của lịch trình BESS cố định:** Chưa định lượng cụ thể vì sao chia nhỏ 1400 kW WTDG ra nhiều nút lại làm giảm hiệu quả bù tổn thất, cũng như chưa giải thích cơ chế lệch pha giữa lịch nạp/xả BESS (12D-12C, 12C-12D, 4D-4C-3X) với đường cong phụ tải EVCS và phụ tải nền.
4. **Gap 4 — Thiếu kiểm định độ nhạy và cắt bỏ thành phần (Ablation & Sensitivity):** Chưa đánh giá tác động của giả định điện dung đường dây (`C1/C0`), biên độ mở rộng công suất EVCS, hệ số công suất phát gió và tỷ lệ công suất BESS đến ngưỡng vi phạm điện áp `0.95 p.u.` và thứ hạng kịch bản.

## 3. Specific Objectives (Mục tiêu cụ thể)
- **Mục tiêu 1:** Xây dựng mô hình QSTS 24 giờ tái lập hoàn chỉnh 16 kịch bản (Case 1 → Case 4.3.3) trên lưới Enhanced IEEE 33-bus bằng OpenDSS–Python (`opendssdirect`), đạt sai số $S_{\text{loss}} \le 5.6\%$ ở **13/16 kịch bản** (nhóm nền, EVCS, WTDG, `12C-12D`, `4D-4C-3X`), giải thích định lượng nguyên nhân sai lệch `+8.85%` đến `+9.62%` ở 3 kịch bản `12D-12C`, và bảo toàn **100% nhất quán thứ hạng nội bộ** trên cả 5 họ kịch bản (Spearman $\rho = 0.8235, p = 8.84\times 10^{-5}$) so với Rago et al. (2026).
- **Mục tiêu 2:** Giải mã cơ chế vật lý của: (a) tác động phi tuyến bậc hai khi tăng quy mô EVCS (0 → 3 → 6 → 9 trạm), (b) hiệu quả tập trung (2×700 kW) so với phân tán (7×200 kW, 14×100 kW) của WTDG, và (c) ảnh hưởng quyết định của 3 lịch trình nạp/xả BESS lên tổn thất ($P_{\text{loss}}, Q_{\text{loss}}, S_{\text{loss}}$) và độ lệch điện áp ($\text{TVD}_{\text{ave}}, V_{\min}$).
- **Mục tiêu 3:** Thực hiện khảo sát cắt bỏ hiệu chuẩn điện dung (`v1.0` vs `v2.0` vs `C1=0`) và phân tích độ nhạy đa chiều (quy mô EVCS, công suất gió, tỷ lệ BESS) để cung cấp bằng chứng vững chắc về giới hạn vận hành và hàm ý kỹ thuật chuẩn Q1.

## 4. Proposed Methodology Framework & Preliminary Results & Discussion Outline
- **Khung phương pháp luận 5 bước có vòng phản hồi hiệu chuẩn:**
  1. Chuẩn bị & chuẩn hóa chuỗi dữ liệu 24 giờ (`LS_Comm`, `LS_Ind`, `LS_Res`, `EV_Comm`, `EV_Ind`, `EV_Res`, `Wind_PU`, 3 lịch `BESS_*`).
  2. Xây dựng & hiệu chuẩn lưới nền Enhanced IEEE 33-bus (32 nhánh có `C1=3.4 nF/km, C0=1.6 nF/km`, 32 phụ tải 3 vùng, 4 Base DGs `PF=0.98`, 2 tụ bù tĩnh `160` & `225 kVAR`).
  3. Tiêm phần tử EVCS (`250 kW/trạm`), WTDG (`1400 kW` tổng), BESS (`30%` công suất WTDG đồng vị trí) cho 16 kịch bản.
  4. Chạy QSTS 24 giờ (`mode=daily, stepsize=1h`) qua API Python `opendssdirect`.
  5. Trích xuất chỉ số, kiểm chứng đối chiếu sai số & thứ hạng với Rago et al. (2026), và phân tích độ nhạy/cơ chế vật lý.
- **Dàn ý phần *Results & Discussion* (4 Khối logic chuẩn Q1 ánh xạ thành 5 Tiểu mục theo `Skill/Huong dan.md` — trong đó Khối 2 được tách làm 2 tiểu mục 4.2 và 4.3):**
  - **4.1 (Khối 1 — Case Study & Input Data Characterization):** Đặc trưng phân vùng phụ tải lưới Enhanced IEEE 33-bus, đồ thị phụ tải nền, EVCS lệch pha theo khu vực, `Wind_PU` và 3 lịch BESS.
  - **4.2 (Khối 2a — Core Performance: EVCS Impact, WTDG Concentration & BESS Scheduling):** Phân tích định lượng 16 kịch bản (`P_loss, Q_loss, S_loss, TVD_ave, V_min`), đối chiếu sai số & thứ hạng với Rago et al. (2026).
  - **4.3 (Khối 2b — Spatial-Temporal Physical Mechanism):** Biến thiên điện áp 24h tại Bus 18, biên dạng điện áp 33 nút (điểm võng Bus 14 & hiệu ứng nâng áp Bus 18/33), và phân bố tổn thất trên 32 nhánh đường dây (`L1–L32`).
  - **4.4 (Khối 3 — Ablation & Sensitivity Analysis):** Tác động hiệu chuẩn điện dung `C1/C0` (`v1.0` vs `v2.0` vs `C1=0`), độ nhạy theo hệ số tải EVCS (`0.5×–1.5×`), hệ số phát gió (`0.5×–2.0×`), và tỷ lệ công suất BESS (`0%–45%`).
  - **4.5 (Khối 4 — Synthesis Discussion):** Ma trận ánh xạ Research Gaps ↔ Mục tiêu ↔ Bằng chứng, Hàm ý vận hành thực tế và Giới hạn nghiên cứu.
