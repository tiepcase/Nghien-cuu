# Mathematical Formulation, Physical Assumptions & Rules

## 1. Physical & Modeling Assumptions (`Assumptions`)
1. **Lưới phân phối cân bằng 3 pha (Balanced 3-Phase Radial Network):** Lưới Enhanced IEEE 33-bus vận hành tại điện áp dây định mức $U_{\text{base}} = 12.66\text{ kV}$, Nút 1 là Slack Bus đấu với nguồn áp định mức $1.00\text{ p.u.}$ kèm trở kháng ngắn mạch mặc định của OpenDSS (`MVAsc3 = 2000 MVA`, $R_1 = 0.0194\;\Omega$, $X_1 = 0.0777\;\Omega$, cho điện áp nút 1 thực tế $V_1 \approx 0.9989\text{--}0.9993\text{ p.u.}$). Tổng phụ tải nền định mức là $3.715\text{ MW}$ và $2.300\text{ MVAR}$, phân thành 3 vùng chuẩn theo `Test31-10.dss` *(nguồn chuẩn hóa chính thức thay cho phép cộng lệch vùng ở Bảng 1 bản Word cũ)*: Thương mại (Nút 2–18: $1.505\text{ MW}, 0.740\text{ MVAR}$), Công nghiệp (Nút 19–25: $1.290\text{ MW}, 0.610\text{ MVAR}$), Dân cư (Nút 26–33: $0.920\text{ MW}, 0.950\text{ MVAR}$).
2. **Phần tử nền mở rộng của Enhanced IEEE 33-bus:** Gồm 2 tụ bù phản kháng tĩnh ($160\text{ kVAR}$ tại Nút 18, $225\text{ kVAR}$ tại Nút 33) và 4 nguồn phát nền Base DG (`PF = 0.98`, bám đồ thị vùng phụ tải): Nút 18 ($195\text{ kW}$), Nút 22 ($195\text{ kW}$), Nút 25 ($345\text{ kW}$), Nút 33 ($285\text{ kW}$), tổng $1020\text{ kW}$.
3. **Thông số điện dung đường dây hiệu chuẩn (`v2.0`):** Khai báo tường minh $C_1 = 3.4\text{ nF/km}$ và $C_0 = 1.6\text{ nF/km}$ cho toàn bộ 32 nhánh (`L1–L32`, `Length=1 km`) nhằm khắc phục sai lệch chuyển đổi đơn vị mặc định (`nF/kft` vs `nF/km`) trong OpenDSSDirect.
4. **Mô hình phụ tải và nguồn công suất không đổi (`Model=1`):** Các phụ tải nền, EVCS, WTDG và BESS sử dụng mô hình công suất không đổi theo bước thời gian rời rạc $\Delta t = 1\text{ h}$ trên chu kỳ $T = 24\text{ h}$ (Quasi-Static Time-Series — QSTS).
5. **Mô hình BESS lịch trình cố định:** Kế thừa giả định của Rago et al. (2026), BESS đặt đồng vị trí với WTDG có công suất định mức bằng $30\%$ công suất WTDG tại nút, vận hành hai chiều theo 3 lịch trình cố định (`12D-12C`, `12C-12D`, `4D-4C-3X`) với `PF = 0.95`, chưa xét giới hạn động trạng thái sạc (SoC) và hiệu suất nạp/xả nội bộ.

## 2. Mathematical Formulation (`Formulation`)
- **Phương trình (1) — Phân bố xác suất Weibull hai tham số của tốc độ gió ($\beta$: hệ số hình dạng, $\eta$: hệ số tỷ lệ):**
  $$f(v) = \frac{\beta}{\eta}\left(\frac{v}{\eta}\right)^{\beta-1}\exp\left[-\left(\frac{v}{\eta}\right)^\beta\right], \quad v \ge 0$$
- **Phương trình (2) — Đường cong công suất tua-bin gió ($v_c = 2.5\text{ m/s}, v_r = 10\text{ m/s}, v_s = 20\text{ m/s}, P_{\text{rated}} = 100\text{ kW}$):**
  $$P_{\text{WT}}(v) = \begin{cases} 0, & v < v_c \text{ hoặc } v > v_s \\ P_{\text{rated}}\dfrac{v - v_c}{v_r - v_c}, & v_c \le v < v_r \\ P_{\text{rated}}, & v_r \le v \le v_s \end{cases}$$
- **Phương trình (3) — Công suất tác dụng và phản kháng cụm WTDG tại nút $i$, giờ $t$ ($\text{PF} = 0.95$):**
  $$P_{\text{WTDG},i}(t) = P_{\text{WTDG},i}^{\text{rated}} \cdot m_{\text{wind}}(t), \qquad Q_{\text{WTDG},i}(t) = P_{\text{WTDG},i}(t)\tan(\arccos(0.95))$$
- **Phương trình (4) — Phụ tải trạm sạc nhanh EVCS tại nút $j$, giờ $t$ ($P_{\text{EVCS}}^{\text{rated}} = 250\text{ kW}, \text{PF} = 0.95$):**
  $$P_{\text{EVCS},j}(t) = P_{\text{EVCS}}^{\text{rated}} \cdot m_{\text{EV},z(j)}(t), \qquad Q_{\text{EVCS},j}(t) = P_{\text{EVCS},j}(t)\tan(\arccos(0.95))$$
  trong đó $z(j) \in \{\text{Comm}, \text{Ind}, \text{Res}\}$.
- **Phương trình (5) — Công suất tác dụng và phản kháng hai chiều của BESS tại nút $i$, giờ $t$ ($P_{\text{BESS},i}^{\text{rated}} = 0.30\,P_{\text{WTDG},i}^{\text{rated}}, \text{PF} = 0.95$):**
  $$P_{\text{BESS},i}(t) = P_{\text{BESS},i}^{\text{rated}} \cdot m_{\text{BESS},s}(t), \qquad Q_{\text{BESS},i}(t) = P_{\text{BESS},i}(t)\tan(\arccos(0.95))$$
  với $m_{\text{BESS},s}(t) > 0$ ứng với pha xả (phát lên lưới) và $m_{\text{BESS},s}(t) < 0$ ứng với pha sạc (nhận từ lưới), khớp với khai báo `Generator (PF=0.95)` trong `src/grid/components/der_evcs_models.py`.
- **Phương trình (6) — Hàm mục tiêu tổn thất biểu kiến 24h (từ bài toán tối ưu vị trí tham chiếu):**
  $$\min F = S_{\text{loss}}$$
- **Phương trình (7) — Ngưỡng đánh giá giới hạn điện áp kỹ thuật trên lưới ($\pm 5\%$):**
  $$0.95\text{ p.u.} \le V_i(t) \le 1.05\text{ p.u.}, \quad \forall i \in \{1,\dots,33\},\; t \in \{1,\dots,24\}$$
  *(Lưu ý chẩn đoán: Trong mô phỏng QSTS 24 giờ trên OpenDSS, biểu thức (7) đóng vai trò **ngưỡng kiểm tra tuân thủ (diagnostic threshold)**; thực tế cả 16 kịch bản gồm cả Case 1 đều ghi nhận $V_{\min} \in [0.9356, 0.9446]\text{ p.u.} < 0.95\text{ p.u.}$ tại Nút 14 vào giờ cao điểm).*
- **Phương trình (8) — Tổng tổn thất năng lượng 24h trích xuất từ `EnergyMeter` (`Reg 13`, `Reg 14`; đơn vị: $\text{kWh}$, $\text{kVARh}$, $\text{kVAh}$):**
  $$P_{\text{loss}} = \sum_{t=1}^{24} P_{\text{loss}}(t)\,\Delta t, \qquad Q_{\text{loss}} = \sum_{t=1}^{24} Q_{\text{loss}}(t)\,\Delta t, \qquad S_{\text{loss}} = \sqrt{P_{\text{loss}}^2 + Q_{\text{loss}}^2}$$
  *(Lưu ý: $S_{\text{loss}}$ được tính từ cặp tổng năng lượng tích lũy 24h $P_{\text{loss}}, Q_{\text{loss}}$ theo chuẩn OpenDSS/Rago et al., phân biệt với tổng tức thời $\sum_{t=1}^{24}\sqrt{P_{\text{loss}}(t)^2 + Q_{\text{loss}}(t)^2}\,\Delta t$).*
- **Phương trình (9) — Tỷ lệ biến thiên nội bộ giữa kịch bản $2$ và kịch bản tham chiếu $1$:**
  $$\Delta X(\%) = \frac{X_2 - X_1}{X_1} \times 100\%, \qquad X \in \{P_{\text{loss}}, Q_{\text{loss}}, S_{\text{loss}}, \text{TVD}_{\text{ave}}\}$$
- **Phương trình (10)–(11) — Độ lệch điện áp tổng trung bình ($\text{TVD}_{\text{ave}}$, đơn vị $\text{p.u.}$):**
  $$\text{TVD}_\phi(t) = \sum_{i=1}^{33} |V_{i,\phi}(t) - 1.0|, \qquad \text{TVD}_{\text{ave}} = \frac{1}{24}\sum_{t=1}^{24}\left(\frac{\text{TVD}_A(t) + \text{TVD}_B(t) + \text{TVD}_C(t)}{3}\right)$$
- **Phương trình (12) — Sai số phần trăm tương đối đối chiếu Rago et al. (2026) và tương quan thứ hạng Spearman:**
  $$\varepsilon_X(\%) = \frac{X_{\text{sim}} - X_{\text{ref}}}{X_{\text{ref}}} \times 100\%, \qquad \rho = \text{Spearman}(X_{\text{sim}}, X_{\text{ref}})$$

## 3. Coding Rules (`Coding Rules`)
1. Toàn bộ logic tính toán, mô phỏng OpenDSS, đánh giá chỉ số và vẽ biểu đồ phải tách thành module độc lập trong `src/`.
2. **Giới hạn Notebook:** Mỗi Code Cell trong `notebooks/main_results_discussion.ipynb` và `notebooks/supplementary/*.ipynb` tuyệt đối **$\le 10$ dòng code thực thi**, chỉ gọi hàm từ `src/` và nạp qua `%autoreload 2`.
3. Không viết cứng tham số vật lý hoặc đường dẫn tuyệt đối trong code; mọi cấu hình chạy thử nghiệm đều kế thừa từ `configs/base.yaml` qua `src/utils/config_loader.py`.
4. Mọi dữ liệu đầu ra trong `results/processed_metrics/` lưu dưới định dạng chuẩn `.csv` (tùy chọn bổ sung `.parquet` khi môi trường có `pyarrow`), bắt buộc gắn cột `framework_version` (`v1.0`, `v2.0`) và kiểm tra không chứa `NaN`/`Inf`.
5. Không sửa đổi, di chuyển hay xóa các file gốc trong `Tailap/`, `Skill/` hoặc các tài liệu PDF/DOCX/XLSX tại thư mục gốc.

## 4. Q1 Journal Style Rules (`Q1 Journal Rules`)
1. Mọi bảng và hình ảnh phải có đơn vị đo rõ ràng ($\text{kWh}, \text{kVARh}, \text{kVAh}, \text{p.u.}, \text{kW}, \%$).
2. Toàn bộ hình vẽ chính phải xuất đồng thời định dạng vector `.pdf` (cho LaTeX) và `.png` 300 DPI (cho Notion/Word) vào `results/figures/`.
3. Thảo luận từng tiểu mục phải theo chuẩn 5 phần: (1) Mục tiêu/Gap kiểm chứng, (2) Số liệu định lượng chính xác, (3) Giải thích cơ chế vật lý/điện lưới, (4) Đối sánh & ý nghĩa, (5) Kết luận/Hạn chế khách quan.
4. Báo cáo trung thực cả các hạn chế (lịch BESS cố định chưa xét SoC, nguồn gió hiệu chuẩn ngược, cân bằng 3 pha) theo đúng tinh thần chuẩn bị phản biện Q1.
