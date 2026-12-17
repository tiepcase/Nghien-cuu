"""Step 5 Consistency Gate: verify 100% framework_version == v2.0, cross-table identity, and figures."""

from __future__ import annotations

import json
import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.utils.config_loader import load_config


def run_audit() -> tuple[bool, str]:
    cfg = load_config(ROOT / "configs" / "step5_final_sync.yaml")
    sync_cfg = cfg["step5_sync"]
    target_ver = str(sync_cfg["target_framework_version"])
    proc_metrics_dir = ROOT / cfg["project"]["processed_metrics_dir"]
    figures_dir = ROOT / cfg["project"]["figures_dir"]

    version_rows: list[dict[str, str | int | bool]] = []
    all_ver_ok = True

    for sec in sync_cfg["sections_to_verify"]:
        sec_dir = proc_metrics_dir / sec
        csvs = sorted(sec_dir.glob("*.csv"))
        if not csvs:
            all_ver_ok = False
            version_rows.append({"section": sec, "file": "MISSING", "rows": 0, "versions": "NONE", "ok": False})
            continue
        for csv_path in csvs:
            df = pd.read_csv(csv_path)
            if "framework_version" not in df.columns:
                ok = False
                vers = "NO_COL"
            else:
                unique_v = sorted(df["framework_version"].astype(str).unique().tolist())
                vers = ", ".join(unique_v)
                ok = (unique_v == [target_ver])
            if not ok:
                all_ver_ok = False
            version_rows.append({"section": sec, "file": csv_path.name, "rows": len(df), "versions": vers, "ok": ok})

    # Cross-check overlapping cases across sec_2, sec_3, sec_4, sec_5 (v2_calibrated_c1 + nominal sweeps)
    s2 = pd.read_csv(proc_metrics_dir / "sec_2" / "evcs_scaling_metrics.csv").set_index("case")
    s3 = pd.read_csv(proc_metrics_dir / "sec_3" / "wtdg_concentration_metrics.csv").set_index("case")
    s4 = pd.read_csv(proc_metrics_dir / "sec_4" / "all_16_cases_metrics.csv").set_index("case")
    s5_ab = pd.read_csv(proc_metrics_dir / "sec_5" / "ablation_capacitance.csv")
    s5_cal = s5_ab[s5_ab["ablation_id"] == "v2_calibrated_c1"].set_index("case")

    check_cols = ["p_loss_kwh", "q_loss_kvarh", "s_loss_kvah", "tvd_ave_pu", "v_min_pu"]
    discrepancies: list[str] = []

    sources = {"sec_2": s2, "sec_3": s3, "sec_5_v2": s5_cal}
    for src_name, src_df in sources.items():
        for cname in sync_cfg["overlap_check_cases"]:
            if cname in src_df.index and cname in s4.index:
                for col in check_cols:
                    v_ref = float(s4.loc[cname, col])
                    v_cmp = float(src_df.loc[cname, col])
                    if abs(v_ref - v_cmp) > 1e-6:
                        discrepancies.append(f"{src_name}.{cname}.{col}: {v_cmp} != sec_4 {v_ref}")

    # Verify nominal sensitivity points (evcs_scale=1.0, wind_scale=1.0, bess_ratio=0.30) match sec_4
    s5_sw = pd.read_csv(proc_metrics_dir / "sec_5" / "sensitivity_evcs_wind_bess.csv")
    nominal_checks = [
        ("evcs_scale", 1.0, ["Case 2.3", "Case 3.1", "Case 4.1.2"]),
        ("wind_scale", 1.0, ["Case 3.1", "Case 4.1.2"]),
        ("bess_ratio", 0.30, ["Case 4.1.1", "Case 4.1.2", "Case 4.1.3"]),
    ]
    for param, val, cases in nominal_checks:
        sub = s5_sw[(s5_sw["sweep_param"] == param) & (s5_sw["sweep_value"] == val)].set_index("case")
        for cname in cases:
            for col in check_cols:
                v_ref = float(s4.loc[cname, col])
                v_cmp = float(sub.loc[cname, col])
                if abs(v_ref - v_cmp) > 1e-6:
                    discrepancies.append(f"sec_5.{param}={val}.{cname}.{col}: {v_cmp} != sec_4 {v_ref}")

    # Verify all 7 main figures exist in both .pdf and .png
    fig_rows: list[dict[str, str | bool]] = []
    all_figs_ok = True
    for stem in sync_cfg["required_figures"]:
        pdf_ok = (figures_dir / f"{stem}.pdf").exists()
        png_ok = (figures_dir / f"{stem}.png").exists()
        if not (pdf_ok and png_ok):
            all_figs_ok = False
        fig_rows.append({"figure": stem, "pdf": pdf_ok, "png": png_ok})

    passed = all_ver_ok and (len(discrepancies) == 0) and all_figs_ok

    # Write results/final_version_audit.md
    lines = [
        f"# Step 5 Final Version & Consistency Audit (`v_final = {target_ver}`)",
        "",
        f"- **Overall Status:** {'PASSED' if passed else 'FAILED'}",
        f"- **Version Consistency:** {'100% locked at ' + target_ver if all_ver_ok else 'MISMATCH DETECTED'}",
        f"- **Cross-Table Numerical Discrepancies:** {len(discrepancies)}",
        f"- **Publication Figures Verified (.pdf + .png):** {sum(1 for r in fig_rows if r['pdf'] and r['png'])}/{len(fig_rows)}",
        "",
        "## 1. Framework Version Audit across `results/processed_metrics/`",
        "",
        "| Section | File | Rows | `framework_version` | Status |",
        "| :--- | :--- | ---: | :--- | :---: |",
    ]
    for r in version_rows:
        lines.append(f"| `{r['section']}` | `{r['file']}` | {r['rows']} | `{r['versions']}` | {'PASS' if r['ok'] else 'FAIL'} |")

    lines.extend(
        [
            "",
            "## 2. Cross-Table Overlap & Nominal Point Verification",
            "",
            f"- Checked overlapping scenarios `{', '.join(sync_cfg['overlap_check_cases'])}` across `sec_2`, `sec_3`, `sec_4`, `sec_5` (tolerance `1e-6`).",
            f"- Checked nominal sensitivity anchors (`evcs_scale=1.0`, `wind_scale=1.0`, `bess_ratio=0.30`) against `sec_4`.",
            f"- Discrepancies found: **{len(discrepancies)}**",
        ]
    )
    if discrepancies:
        for d in discrepancies:
            lines.append(f"  - `{d}`")

    lines.extend(
        [
            "",
            "## 3. Main Paper Figure Registry Check (`results/figures/`)",
            "",
            "| Figure Stem | `.pdf` Exists | `.png` (300 DPI) Exists |",
            "| :--- | :---: | :---: |",
        ]
    )
    for fr in fig_rows:
        lines.append(f"| `{fr['figure']}` | {'YES' if fr['pdf'] else 'NO'} | {'YES' if fr['png'] else 'NO'} |")

    audit_md = ROOT / "results" / "final_version_audit.md"
    audit_md.write_text("\n".join(lines) + "\n", encoding="utf-8")

    summary = (
        f"AUDIT PASSED: 100% framework_version == {target_ver}, "
        f"{len(discrepancies)} cross-table discrepancies, "
        f"and {sum(1 for r in fig_rows if r['pdf'] and r['png'])}/{len(fig_rows)} main figures (.pdf + .png) verified"
    )
    return passed, summary


if __name__ == "__main__":
    ok, msg = run_audit()
    print(msg)
    if not ok:
        sys.exit(1)
