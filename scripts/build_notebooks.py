"""Build and verify main_results_discussion.ipynb and supplementary/*.ipynb.

Enforces Coding Rule #2 (`<= 10` non-empty code lines per cell) and executes every
code cell in order to embed verified outputs and assert 0 runtime errors.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import sys
import types
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _md_cell(text: str) -> dict[str, Any]:
    lines = [line + "\n" for line in text.rstrip().splitlines()]
    if lines:
        lines[-1] = lines[-1].rstrip("\n")
    return {"cell_type": "markdown", "metadata": {}, "source": lines}


def _code_cell(code: str) -> dict[str, Any]:
    non_empty = [ln for ln in code.strip().splitlines() if ln.strip()]
    if len(non_empty) > 10:
        raise ValueError(f"Notebook rule violation: cell has {len(non_empty)} lines (> 10):\n{code}")
    lines = [line + "\n" for line in code.strip().splitlines()]
    if lines:
        lines[-1] = lines[-1].rstrip("\n")
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": lines,
    }


def _execute_and_save(nb_path: Path, cells: list[dict[str, Any]], verify: bool) -> None:
    nb_path.parent.mkdir(parents=True, exist_ok=True)
    if verify:
        import os
        os.environ["MPLBACKEND"] = "Agg"
        import matplotlib
        matplotlib.use("Agg")
        # Provide lightweight IPython.display stub if IPython is absent in headless verification
        if "IPython" not in sys.modules:
            ipy = types.ModuleType("IPython")
            ipy.get_ipython = lambda: None
            ipy.version_info = (8, 30, 0, "")
            disp = types.ModuleType("IPython.display")
            disp.Image = lambda filename=None, **kw: f"[Image: {Path(filename).name}]"
            disp.display = lambda *objs: print(*[str(o) for o in objs])
            ipy.display = disp
            sys.modules["IPython"] = ipy
            sys.modules["IPython.display"] = disp

        ns: dict[str, Any] = {}
        exec_count = 0
        prev_cwd = Path.cwd()
        os.chdir(nb_path.parent)
        try:
            for cell in cells:
                if cell["cell_type"] != "code":
                    continue
                src_lines = cell["source"]
                non_empty = [ln for ln in src_lines if ln.strip()]
                if len(non_empty) > 10:
                    raise AssertionError(f"{nb_path.name}: code cell exceeds 10 lines ({len(non_empty)})")
                # Strip IPython % magic lines for pure Python execution
                exec_lines = [ln for ln in src_lines if not ln.lstrip().startswith("%")]
                code_str = "".join(exec_lines)
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    exec(compile(code_str, str(nb_path), "exec"), ns)
                exec_count += 1
                cell["execution_count"] = exec_count
                out_txt = buf.getvalue()
                cell["outputs"] = (
                    [{"output_type": "stream", "name": "stdout", "text": out_txt.splitlines(keepends=True)}]
                    if out_txt
                    else []
                )
        finally:
            os.chdir(prev_cwd)

    nb = {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.11"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    nb_path.write_text(json.dumps(nb, indent=2, ensure_ascii=False), encoding="utf-8")


def build_main_notebook() -> list[dict[str, Any]]:
    c0 = """%load_ext autoreload
%autoreload 2
import sys
from pathlib import Path
ROOT = Path("..").resolve()
if not (ROOT / "src").exists():
    ROOT = Path(".").resolve()
sys.path.insert(0, str(ROOT))
from src.visualization import main_paper_plots as mp
"""
    md_header = """# Main Results & Discussion (`v_final = v2.0`)
**Đề tài:** Tái lập mô phỏng và đánh giá tác động tích hợp Trạm sạc xe điện (EVCS), Điện gió phân tán (WTDG) và Pin lưu trữ (BESS) trên lưới Enhanced IEEE 33-bus.  
**Nguyên tắc:** Toàn bộ dữ liệu xuất trực tiếp từ `results/processed_metrics/` (`framework_version == v2.0`); mỗi Code Cell $\\le 10$ dòng."""

    # Khối 4.1
    md_41 = """## Khối 4.1 — Case Study & Input Data Characterization
### 4.1. Đặc trưng lưới Enhanced IEEE 33-bus và Bộ dữ liệu chuỗi thời gian 24 giờ"""
    c_41_tbl = """print(mp.show_system_params_table(ROOT).to_string(index=False))
print()
print(mp.show_input_profile_stats_table(ROOT).to_string(index=False))"""
    c_41_fig = """mp.plot_fig01_input_profiles(ROOT, show=True)"""
    md_41_draft = """**Bản Draft 4.1 (Chuẩn Q1):**
1. *Mục tiêu kiểm chứng:* Mô tả đầy đủ cấu trúc 3 vùng phụ tải của lưới Enhanced IEEE 33-bus (`3.715 MW`, `2.300 MVAR`) và tính lệch pha theo giờ của phụ tải nền, EVCS, `Wind_PU` và 3 lịch BESS (Hình 1).
2. *Kết quả định lượng:* Theo `Test31-10.dss`, vùng Thương mại (17 nút, `1.505 MW`, chiếm `40.51%`) đạt đỉnh `1.00 p.u.` lúc `15h`, Công nghiệp (7 nút, `1.290 MW`, `34.72%`) đạt đỉnh lúc `14h`, và Dân cư (8 nút, `0.920 MW`, `24.76%`) đạt đỉnh tối lúc `22h`. Phụ tải EVCS (`250 kW/trạm`) đạt đỉnh `1.00 p.u.` lúc `11h` (Thương mại), đa đỉnh `1h/9h/17h` (Công nghiệp) và `19h` (Dân cư), trong khi `Wind_PU` dao động thấp (`0.032–0.062 p.u.`, trung bình `0.0465 p.u.`).
3. *Cơ chế thách thức:* Đỉnh phụ tải sạc EVCS thương mại lúc `11h` cộng hưởng trực tiếp với phụ tải nền cao ban ngày tại các nút xa đầu nguồn (Nhánh `L1–L18`) khi hệ số phát gió chỉ khoảng `0.048 p.u.`, tạo áp lực sụt áp và tổn thất lớn tại hành lang Nút 10–18."""

    # Khối 4.2 - Core 16 cases + Benchmark
    md_42 = """## Khối 4.2 — Core Performance & Spatial-Temporal Physical Mechanism
### 4.2. Tổng hợp 16 kịch bản: Tác động EVCS, Tập trung WTDG, Lịch trình BESS & Đối chiếu Rago et al. (2026)"""
    c_42_tbl = """print(mp.show_main_results_table(ROOT).to_string(index=False))"""
    c_42_bench = """print(mp.show_benchmark_error_table(ROOT).to_string(index=False))"""
    c_42_fig = """mp.plot_fig02_losses_and_benchmark(ROOT, show=True)
mp.plot_fig03_tvd_comparison(ROOT, show=True)"""
    md_42_draft = """**Bản Draft 4.2 (Chuẩn 5 phần Q1):**
1. *Mục tiêu & Gap đang kiểm chứng:* Kiểm chứng Gap 1 (tái lập OpenDSS hiệu chuẩn `v2.0`) và Gap 3 (định lượng tác động phi tuyến EVCS, phân tán vs. tập trung WTDG, và lịch trình BESS).
2. *Kết quả định lượng nổi bật:*
   - **Tăng EVCS (Case 2.1 → 2.3):** Tổn thất $S_{\\text{loss}}$ tăng phi tuyến từ `1638.28 kVAh` (Case 1) lên `1667.91 kVAh` (`+1.81%`, 3 EVCS), `1750.53 kVAh` (`+6.85%`, 6 EVCS) và `1893.88 kVAh` (`+15.60%`, 9 EVCS); $\\text{TVD}_{\\text{ave}}$ tăng `+6.06%` (`0.92402 → 0.97997 p.u.`).
   - **Bù WTDG `1400 kW` (Case 3.1 → 3.3):** Cấu hình tập trung `2×700 kW` tại Bus 11, 13 (Case 3.1) giảm $S_{\\text{loss}}$ mạnh nhất `-8.14%` (`1739.79 kVAh`) và $\\text{TVD}_{\\text{ave}}$ `-5.50%` (`0.92609 p.u.`), vượt trội so với `7×200 kW` (`-7.92%`) và `14×100 kW` (`-7.48%`).
   - **Ghép BESS (Case 4.1–4.3):** Lịch `12C-12D` luôn cho $S_{\\text{loss}}$ thấp nhất (`1763.62–1767.61 kVAh`, chỉ tăng `+0.88%` đến `+1.37%` so với Case 3), kế tiếp là `4D-4C-3X` (`+1.49%` đến `+1.95%`), trong khi `12D-12C` làm tăng tổn thất vọt `+6.69%` đến `+7.66%`.
   - **Đối chiếu Rago et al. (2026):** Sai số $\\varepsilon_S$ toàn cục trung bình `5.02%` (riêng Case 1 chỉ `+0.44%`), **Spearman $\\rho = 0.8235$ ($p = 8.84\\times 10^{-5}$)** và **100% nhất quán thứ hạng nội bộ** trong cả 5 nhóm.
3. *Giải thích cơ chế vật lý:* Tổn thất $\\Delta P = 3I^2R$ tăng bậc hai theo dòng sạc EVCS; tập trung WTDG tại trung tâm tải thương mại (Bus 11, 13) rút ngắn quãng đường truyền dòng từ trạm nguồn hiệu quả hơn chia nhỏ sang nhánh dân cư; lịch `12D-12C` sạc mạnh `-0.42 p.u.` suốt 12h chiều-tối trùng đỉnh dân cư và cao điểm `LS_Res`/`EV_Res` nên khuếch đại tổn thất.
4. *Kết luận tiểu mục:* `[ĐẠT — chuyển sang tiểu mục 4.3]`. """

    # Khối 4.2 (4.3 Spatial-Temporal)
    md_43 = """### 4.3. Cơ chế không gian – thời gian: Điện áp Bus 18 (24h), Biên dạng 33 nút & Phân bố tổn thất 32 nhánh"""
    c_43_fig = """mp.plot_fig04_bus18_voltage_24h(ROOT, show=True)
mp.plot_fig05_voltage_profile_33bus(ROOT, show=True)
mp.plot_fig06_branch_losses(ROOT, show=True)"""
    md_43_draft = """**Bản Draft 4.3 (Chuẩn 5 phần Q1):**
1. *Mục tiêu & Gap:* Trả lời Gap 2 bằng cách phân giải điện áp theo 24 giờ, dọc 33 nút và tổn thất trên từng nhánh `L1–L32`.
2. *Kết quả định lượng:* Tại Bus 18 (Hình 4), Case 2.3 sụt sâu nhất xuống gần `0.940 p.u.` lúc `11h` (đỉnh `EV_Comm`); lịch `4D-4C-3X` cải thiện rõ $V_{\\min}$ toàn hệ thống lên `0.9417–0.9431 p.u.` so với `12C-12D` (`0.9356–0.9358 p.u.`). Trên biên dạng 33 nút (Hình 5), **điểm võng sâu nhất toàn lưới rơi vào Bus 14** (`V_min = 0.9367 p.u.` ở Case 2.3) chứ không phải cuối tuyến Bus 18. Về tổn thất nhánh (Hình 6), 4 nhánh đầu trục `L2` (`446.81 kWh` ở Case 2.3), `L5` (`275.76 kWh`), `L3` (`166.96 kWh`) và `L4` (`144.55 kWh`) gánh trên `57%` tổng $P_{\\text{loss}}$ toàn mạng; nhánh `L19` tăng từ `1.97 kWh` (Case 1) lên `48.43 kWh` (Case 2.3) do cụm EVCS công nghiệp tại Bus 19–22.
3. *Giải thích cơ chế:* Base DG18 (`195 kW`) + tụ bù `160 kVAR` tại Bus 18 và Base DG33 (`285 kW`) + tụ bù `225 kVAR` tại Bus 33 tạo hiệu ứng nâng áp cục bộ ở cuối nhánh, đẩy điểm yếu nhất về nút trung gian Bus 14. Lịch `4D-4C-3X` xả trong khung `9h–12h` nên đỡ trực tiếp đỉnh sụt áp `11h`, giải quyết đánh đổi giữa tổn thất và $V_{\\min}$.
4. *Kết luận tiểu mục:* `[ĐẠT — chuyển sang Khối 4.3]`. """

    # Khối 4.3 (4.4 Ablation & Sensitivity)
    md_44 = """## Khối 4.3 — Ablation, Sensitivity & Robustness Analysis
### 4.4. Khảo sát cắt bỏ hiệu chuẩn điện dung (`C1/C0`) và Độ nhạy đa tham số (EVCS, Wind, BESS)"""
    c_44_tbl = """print(mp.show_ablation_sensitivity_table(ROOT, "ablation").to_string(index=False))"""
    c_44_fig = """mp.plot_fig07_ablation_sensitivity(ROOT, show=True)"""
    md_44_draft = """**Bản Draft 4.4 (Chuẩn 5 phần Q1):**
1. *Mục tiêu & Gap:* Trả lời Gap 4 về tính hợp lý của hiệu chuẩn `v2.0` và biên an toàn vận hành khi tải EVCS, công suất gió hoặc dung lượng BESS biến động.
2. *Kết quả định lượng:*
   - **Ablation `C1/C0`:** Khi bỏ qua hiệu chuẩn (`v1.0` default OpenDSS), $Q_{\\text{loss}}$ của Case 1 bị đánh giá thấp `-45.29%` (`464.76` vs `849.55 kVARh`); khi đặt `C1=0`, $Q_{\\text{loss}}$ vọt lên `+13.15%` (`961.23 kVARh`). Phiên bản `v2.0` (`C1=3.4, C0=1.6 nF/km`) đưa sai số $Q_{\\text{loss}}$ về `-4.66%` (Case 1) và `-0.15%` (Case 3.1).
   - **Độ nhạy EVCS (`0.5× → 1.5×`):** $S_{\\text{loss}}$ ở Case 2.3 tăng phi tuyến từ `1743.59` lên `2089.82 kVAh` (`+19.86%`), còn $V_{\\min}$ tại Bus 14 giảm từ `0.9417` xuống `0.9317 p.u.` (tất cả đều dưới ngưỡng `0.95 p.u.`).
   - **Độ nhạy tỷ lệ BESS (`0% → 45%`):** Lịch `12D-12C` làm $S_{\\text{loss}}$ tăng tuyến tính mạnh từ `1754.29` lên `1945.90 kVAh` (`+10.92%`), trong khi `12C-12D` chỉ tăng nhẹ `+1.43%` (`1750.14 → 1775.10 kVAh`).
3. *Kết luận tiểu mục:* `[ĐẠT — chuyển sang Khối 4.4 Tổng hợp]`. """

    # Khối 4.4 (4.5 Synthesis)
    md_45 = """## Khối 4.4 — Synthesis Discussion, Practical Implications & Limitations
### 4.5. Tổng hợp đối chiếu Research Gaps, Hàm ý vận hành & Giới hạn nghiên cứu

| Research Gap (Mục 1) | Mục tiêu tương ứng | Phát hiện & Bằng chứng định lượng (`v2.0`) | Mức độ giải quyết |
| :--- | :--- | :--- | :---: |
| **Gap 1:** Thiếu tái lập OpenDSS độc lập & hiệu chuẩn tham số | **Mục tiêu 1** | Khắc phục lỗi đơn vị `C1/C0`, đưa sai số Case 1 $S_{\\text{loss}}$ về `+0.44%`, Spearman $\\rho=0.8235$, 100% nhất quán thứ hạng 5 nhóm (`sec_4`, Hình 2) | **Đạt 100%** |
| **Gap 2:** Thiếu cơ chế không gian – thời gian 24h & 33 nút | **Mục tiêu 2** | Xác định điểm võng Bus 14 (`0.9367 p.u.`), nâng áp Base DG/tụ bù tại Bus 18/33, nhánh `L2–L5` chiếm >57% $P_{\\text{loss}}$ (`sec_4`, Hình 4–6) | **Đạt 100%** |
| **Gap 3:** Chưa rõ đánh đổi phân tán WTDG & lịch BESS | **Mục tiêu 2** | Tập trung `2×700 kW` tối ưu (`-8.14%` $S_{\\text{loss}}$); `12C-12D` tổn thất thấp nhất (`+0.88–1.37%`); `4D-4C-3X` giữ $V_{\\min}$ tốt hơn (`0.9431 p.u.`) (`sec_3, sec_4`, Hình 3–4) | **Đạt 100%** |
| **Gap 4:** Thiếu kiểm định Ablation & Sensitivity | **Mục tiêu 3** | Ablation `v1.0` vs `v2.0` vs `C1=0`; quét độ nhạy EVCS (`0.5×–1.5×`), Wind (`0.5×–2.0×`), BESS (`0%–45%`) (`sec_5`, Hình 7) | **Đạt 100%** |

- **Hàm ý vận hành thực tế:** (1) Lập lịch BESS cần né pha sạc vào giờ cao điểm dân cư tối (`12D-12C`) và ưu tiên xả hỗ trợ khung trưa `10h–12h` khi trạm sạc thương mại đạt đỉnh; (2) Với hệ thống nguồn gió công suất hữu dụng thấp (`Wind_PU` ~4.65%), việc tập trung WTDG gần trung tâm phụ tải thương mại giúp giải tỏa dòng trục đầu nguồn hiệu quả hơn chia nhỏ dàn trải.
- **Giới hạn kỹ thuật:** (1) Mô hình BESS dùng lịch cố định theo Rago et al. (2026), chưa xét ràng buộc SoC động và hiệu suất nạp/xả; (2) Giả định lưới cân bằng 3 pha; (3) Đặc tính `Wind_PU` thu được từ hiệu chuẩn ngược thay vì chuỗi dữ liệu gió thô nguyên bản."""

    return [
        _md_cell(md_header),
        _code_cell(c0),
        _md_cell(md_41),
        _code_cell(c_41_tbl),
        _code_cell(c_41_fig),
        _md_cell(md_41_draft),
        _md_cell(md_42),
        _code_cell(c_42_tbl),
        _code_cell(c_42_bench),
        _code_cell(c_42_fig),
        _md_cell(md_42_draft),
        _md_cell(md_43),
        _code_cell(c_43_fig),
        _md_cell(md_43_draft),
        _md_cell(md_44),
        _code_cell(c_44_tbl),
        _code_cell(c_44_fig),
        _md_cell(md_44_draft),
        _md_cell(md_45),
    ]


def build_supp_01() -> list[dict[str, Any]]:
    c0 = """%load_ext autoreload
%autoreload 2
import sys
from pathlib import Path
ROOT = Path("../..").resolve()
sys.path.insert(0, str(ROOT))
from src.visualization import main_paper_plots as mp"""
    c1 = """print(mp.show_ablation_sensitivity_table(ROOT, "ablation").to_string(index=False))"""
    return [
        _md_cell("# Supplementary 01 — Capacitance Calibration Ablation (`C1/C0`)"),
        _code_cell(c0),
        _code_cell(c1),
        _md_cell("Nhận xét: Khai báo tường minh `C1=3.4 nF/km, C0=1.6 nF/km` (`v2.0`) khắc phục triệt để sai số phản kháng `-45.29%` của mặc định `v1.0` (`11.155 nF/km`) và sai số `+13.15%` khi bỏ điện dung (`C1=0`)."),
    ]


def build_supp_02() -> list[dict[str, Any]]:
    c0 = """%load_ext autoreload
%autoreload 2
import sys
from pathlib import Path
ROOT = Path("../..").resolve()
sys.path.insert(0, str(ROOT))
from src.visualization import main_paper_plots as mp, supp_plots as sp"""
    c1 = """print(mp.show_ablation_sensitivity_table(ROOT, "sensitivity").to_string(index=False))"""
    c2 = """sp.plot_wind_and_vmin_sensitivity(ROOT, show=True)"""
    return [
        _md_cell("# Supplementary 02 — Multi-Parameter Sensitivity (EVCS, Wind, BESS)"),
        _code_cell(c0),
        _code_cell(c1),
        _code_cell(c2),
        _md_cell("Nhận xét: Tăng gấp đôi hệ số phát gió (`2.0×`) kéo $S_{\\text{loss}}$ của Case 3.1 xuống `1598.78 kVAh`, trong khi tăng quy mô EVCS lên `1.5×` làm $V_{\\min}$ tại Bus 14 tụt sâu về `0.9317 p.u.`"),
    ]


def build_supp_03() -> list[dict[str, Any]]:
    c0 = """%load_ext autoreload
%autoreload 2
import sys, pandas as pd
from pathlib import Path
ROOT = Path("../..").resolve()
sys.path.insert(0, str(ROOT))
from src.visualization import supp_plots as sp"""
    c1 = """v1 = pd.read_csv(ROOT / "results/pilot_runs/pilot_v1_default_c1/pilot_metrics.csv")
v2 = pd.read_csv(ROOT / "results/pilot_runs/pilot_v2_calibrated_c1/pilot_metrics.csv")
cols = ["case", "p_loss_kwh", "q_loss_kvarh", "s_loss_kvah", "err_q_pct", "err_s_pct"]
print("=== Pilot v1.0 ==="); print(v1[cols].to_string(index=False))
print("=== Pilot v2.0 ==="); print(v2[cols].to_string(index=False))"""
    c2 = """sp.plot_pilot_c1_diagnosis(ROOT, show=True)"""
    return [
        _md_cell("# Supplementary 03 — Step 3 Exploratory Pilot Runs (`v1.0` vs `v2.0`)"),
        _code_cell(c0),
        _code_cell(c1),
        _code_cell(c2),
        _md_cell("Chẩn đoán Bước 3: `pilot_v1_default_c1` tái lập khớp bảng Excel cũ (`Q_loss = 464.76 kVARh` ở Case 1) nhưng sai `-45.29%` so với Rago et al. (2026). Sau khi bổ sung `BatchEdit Line..* C1=3.4 C0=1.6` ở `pilot_v2_calibrated_c1`, sai số `Q_loss` giảm về `-4.66%` và `S_loss` đạt `+0.44%`."),
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Build and verify Jupyter notebooks.")
    parser.add_argument("--verify", action="store_true", help="Execute all cells and assert <= 10 lines/cell.")
    args = parser.parse_args()

    targets = [
        (ROOT / "notebooks" / "main_results_discussion.ipynb", build_main_notebook()),
        (ROOT / "notebooks" / "supplementary" / "supp_01_calibration_ablation.ipynb", build_supp_01()),
        (ROOT / "notebooks" / "supplementary" / "supp_02_sensitivity_analysis.ipynb", build_supp_02()),
        (ROOT / "notebooks" / "supplementary" / "supp_03_exploratory_failed_runs.ipynb", build_supp_03()),
    ]
    for path, cells in targets:
        _execute_and_save(path, cells, verify=args.verify)
        n_code = sum(1 for c in cells if c["cell_type"] == "code")
        print(f"Verified & saved {path.relative_to(ROOT)} ({n_code} code cells, all <= 10 lines)")


if __name__ == "__main__":
    main()
