---
name: agent-research-aggregator
description: >-
  Aggregates locked v_final experimental configs, processed metric tables,
  notebooks, and publication figures into docs/experimental_log.md for PaperOrchestra.
---

# Agent Research Aggregator (Bước 6 — Mục 2.2)

## Mục đích
Chuyển đổi toàn bộ kết quả nghiên cứu phân tán (file `.ipynb`, bảng `.csv` trong `results/processed_metrics/`, cấu hình YAML trong `configs/`, kho hình `results/figures/`) thành **1 file Markdown thuần túy, chuẩn hóa và khóa số liệu** tại `docs/experimental_log.md`.

## Đầu vào bắt buộc
1. `configs/base.yaml` và `configs/exp_sections/*.yaml`
2. `results/processed_metrics/sec_*/*.csv` (đã qua kiểm toán đồng bộ `framework_version == v2.0`)
3. `results/final_version_audit.md` và `docs/q1_quality_review.md`
4. `notebooks/main_results_discussion.ipynb` và `notebooks/supplementary/*.ipynb`
5. Danh sách hình ảnh trong `results/figures/`

## Quy tắc đầu ra (`docs/experimental_log.md`)
1. `## 1. Final Experimental Setup`: Mô tả đối tượng lưới Enhanced IEEE 33-bus, phần mềm OpenDSS/opendssdirect, phiên bản `v_final = v2.0`, các kịch bản, và phương pháp kiểm định thống kê/thứ hạng.
2. `## 2. Verified Quantitative Tables`: Xuất bảng tĩnh đầy đủ với đơn vị, `%` cải thiện và chỉ số đối chiếu Rago et al. (2026) — không làm tròn sai lệch so với `.csv`.
3. `## 3. Figure Registry`: Bảng ánh xạ chính xác từng file `results/figures/fig01..fig07.{pdf,png}` sang tiểu mục, trục tọa độ, đơn vị và thông điệp khoa học.
4. `## 4. Structured Results & Discussion Insights`: Tổng hợp 4 khối Q1 (4.1 Input Data → 4.2 Core Results & Physical Mechanisms → 4.3 Ablation & Sensitivity → 4.4 Synthesis: Gap Resolution Matrix, Practical Implications & Limitations).
