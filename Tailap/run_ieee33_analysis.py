import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from mpl_toolkits.axes_grid1.inset_locator import inset_axes
import opendssdirect as dss

OUT_DIR = r"D:\DSS_Out\Ket_Qua_IEEE33"
os.makedirs(OUT_DIR, exist_ok=True)

# =========================================================================
# 1. KHAI BÁO MẠCH CƠ SỞ ENHANCED IEEE 33-BUS
# =========================================================================
BASE_DSS_SCRIPT = """
Clear
New Circuit.IEEE33 basekv=12.66 pu=1.00 phases=3 bus1=1

New LoadShape.LS_Comm npts=24 interval=1 mult=(0.55 0.55 0.55 0.55 0.55 0.54 0.53 0.82 0.96 0.97 0.95 0.88 0.85 0.94 1.00 0.96 0.87 0.80 0.79 0.78 0.76 0.75 0.54 0.54)
New LoadShape.LS_Ind  npts=24 interval=1 mult=(0.77 0.74 0.73 0.72 0.71 0.74 0.76 0.78 0.86 0.90 0.92 0.94 0.94 1.00 0.99 0.98 0.94 0.88 0.86 0.85 0.84 0.83 0.82 0.78)
New LoadShape.LS_Res  npts=24 interval=1 mult=(0.89 0.83 0.79 0.76 0.74 0.73 0.65 0.58 0.66 0.67 0.69 0.73 0.72 0.68 0.67 0.66 0.68 0.77 0.85 0.98 0.99 1.00 0.98 0.97)

New LoadShape.EV_Comm npts=24 interval=1 mult=(0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.08 0.59 1.00 0.82 0.37 0.08 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00)
New LoadShape.EV_Ind  npts=24 interval=1 mult=(0.92 0.75 0.34 0.07 0.00 0.00 0.04 0.45 0.99 0.82 0.41 0.11 0.00 0.00 0.07 0.48 1.00 0.75 0.55 0.07 0.00 0.00 0.03 0.55)
New LoadShape.EV_Res  npts=24 interval=1 mult=(0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.00 0.10 0.63 1.00 0.95 0.77 0.42 0.07 0.00)

New LoadShape.Wind_PU npts=24 interval=1 mult=(0.045 0.042 0.040 0.038 0.036 0.035 0.033 0.032 0.036 0.042 0.048 0.052 0.056 0.060 0.062 0.060 0.057 0.054 0.052 0.050 0.048 0.047 0.046 0.045)

New LoadShape.BESS_12D_12C  npts=24 interval=1 mult=(0.22 0.22 0.22 0.22 0.22 0.22 0.22 0.22 0.22 0.22 0.22 0.22 -0.42 -0.42 -0.42 -0.42 -0.42 -0.42 -0.42 -0.42 -0.42 -0.42 -0.42 -0.42)
New LoadShape.BESS_12C_12D  npts=24 interval=1 mult=(-0.22 -0.22 -0.22 -0.22 -0.22 -0.22 -0.22 -0.22 -0.22 -0.22 -0.22 -0.22 0.18 0.18 0.18 0.18 0.18 0.18 0.18 0.18 0.18 0.18 0.18 0.18)
New LoadShape.BESS_4D_4C_3X npts=24 interval=1 mult=(0.20 0.20 0.20 0.20 -0.25 -0.25 -0.25 -0.25 0.20 0.20 0.20 0.20 -0.25 -0.25 -0.25 -0.25 0.20 0.20 0.20 0.20 -0.25 -0.25 -0.25 -0.25)

New Line.L1  Phases=3 Bus1=1  Bus2=2  R1=0.0922 X1=0.0470 Length=1 Units=km
New Line.L2  Phases=3 Bus1=2  Bus2=3  R1=0.4930 X1=0.2511 Length=1 Units=km
New Line.L3  Phases=3 Bus1=3  Bus2=4  R1=0.3660 X1=0.1864 Length=1 Units=km
New Line.L4  Phases=3 Bus1=4  Bus2=5  R1=0.3811 X1=0.1941 Length=1 Units=km
New Line.L5  Phases=3 Bus1=5  Bus2=6  R1=0.8190 X1=0.7070 Length=1 Units=km
New Line.L6  Phases=3 Bus1=6  Bus2=7  R1=0.1872 X1=0.6188 Length=1 Units=km
New Line.L7  Phases=3 Bus1=7  Bus2=8  R1=1.7114 X1=1.2351 Length=1 Units=km
New Line.L8  Phases=3 Bus1=8  Bus2=9  R1=1.0300 X1=0.7400 Length=1 Units=km
New Line.L9  Phases=3 Bus1=9  Bus2=10 R1=1.0440 X1=0.7400 Length=1 Units=km
New Line.L10 Phases=3 Bus1=10 Bus2=11 R1=0.1966 X1=0.0650 Length=1 Units=km
New Line.L11 Phases=3 Bus1=11 Bus2=12 R1=0.3744 X1=0.1238 Length=1 Units=km
New Line.L12 Phases=3 Bus1=12 Bus2=13 R1=1.4680 X1=1.1550 Length=1 Units=km
New Line.L13 Phases=3 Bus1=13 Bus2=14 R1=0.5416 X1=0.7129 Length=1 Units=km
New Line.L14 Phases=3 Bus1=14 Bus2=15 R1=0.5910 X1=0.5260 Length=1 Units=km
New Line.L15 Phases=3 Bus1=15 Bus2=16 R1=0.7463 X1=0.5450 Length=1 Units=km
New Line.L16 Phases=3 Bus1=16 Bus2=17 R1=1.2890 X1=1.7210 Length=1 Units=km
New Line.L17 Phases=3 Bus1=17 Bus2=18 R1=0.7320 X1=0.5740 Length=1 Units=km
New Line.L18 Phases=3 Bus1=2  Bus2=19 R1=0.1640 X1=0.1565 Length=1 Units=km
New Line.L19 Phases=3 Bus1=19 Bus2=20 R1=1.5042 X1=1.3554 Length=1 Units=km
New Line.L20 Phases=3 Bus1=20 Bus2=21 R1=0.4095 X1=0.4784 Length=1 Units=km
New Line.L21 Phases=3 Bus1=21 Bus2=22 R1=0.7089 X1=0.9373 Length=1 Units=km
New Line.L22 Phases=3 Bus1=3  Bus2=23 R1=0.4512 X1=0.3083 Length=1 Units=km
New Line.L23 Phases=3 Bus1=23 Bus2=24 R1=0.8980 X1=0.7091 Length=1 Units=km
New Line.L24 Phases=3 Bus1=24 Bus2=25 R1=0.8960 X1=0.7011 Length=1 Units=km
New Line.L25 Phases=3 Bus1=6  Bus2=26 R1=0.2030 X1=0.1034 Length=1 Units=km
New Line.L26 Phases=3 Bus1=26 Bus2=27 R1=0.2842 X1=0.1447 Length=1 Units=km
New Line.L27 Phases=3 Bus1=27 Bus2=28 R1=1.0590 X1=0.9337 Length=1 Units=km
New Line.L28 Phases=3 Bus1=28 Bus2=29 R1=0.8042 X1=0.7006 Length=1 Units=km
New Line.L29 Phases=3 Bus1=29 Bus2=30 R1=0.5075 X1=0.2585 Length=1 Units=km
New Line.L30 Phases=3 Bus1=30 Bus2=31 R1=0.9744 X1=0.9630 Length=1 Units=km
New Line.L31 Phases=3 Bus1=31 Bus2=32 R1=0.3105 X1=0.3619 Length=1 Units=km
New Line.L32 Phases=3 Bus1=32 Bus2=33 R1=0.3410 X1=0.5302 Length=1 Units=km

New Load.Load2  Bus1=2  Phases=3 kV=12.66 kW=100 kVAR=60  Model=1 daily=LS_Comm
New Load.Load3  Bus1=3  Phases=3 kV=12.66 kW=90  kVAR=40  Model=1 daily=LS_Comm
New Load.Load4  Bus1=4  Phases=3 kV=12.66 kW=120 kVAR=80  Model=1 daily=LS_Comm
New Load.Load5  Bus1=5  Phases=3 kV=12.66 kW=60  kVAR=30  Model=1 daily=LS_Comm
New Load.Load6  Bus1=6  Phases=3 kV=12.66 kW=60  kVAR=20  Model=1 daily=LS_Comm
New Load.Load7  Bus1=7  Phases=3 kV=12.66 kW=200 kVAR=100 Model=1 daily=LS_Comm
New Load.Load8  Bus1=8  Phases=3 kV=12.66 kW=200 kVAR=100 Model=1 daily=LS_Comm
New Load.Load9  Bus1=9  Phases=3 kV=12.66 kW=60  kVAR=20  Model=1 daily=LS_Comm
New Load.Load10 Bus1=10 Phases=3 kV=12.66 kW=60  kVAR=20  Model=1 daily=LS_Comm
New Load.Load11 Bus1=11 Phases=3 kV=12.66 kW=45  kVAR=30  Model=1 daily=LS_Comm
New Load.Load12 Bus1=12 Phases=3 kV=12.66 kW=60  kVAR=35  Model=1 daily=LS_Comm
New Load.Load13 Bus1=13 Phases=3 kV=12.66 kW=60  kVAR=35  Model=1 daily=LS_Comm
New Load.Load14 Bus1=14 Phases=3 kV=12.66 kW=120 kVAR=80  Model=1 daily=LS_Comm
New Load.Load15 Bus1=15 Phases=3 kV=12.66 kW=60  kVAR=10  Model=1 daily=LS_Comm
New Load.Load16 Bus1=16 Phases=3 kV=12.66 kW=60  kVAR=20  Model=1 daily=LS_Comm
New Load.Load17 Bus1=17 Phases=3 kV=12.66 kW=60  kVAR=20  Model=1 daily=LS_Comm
New Load.Load18 Bus1=18 Phases=3 kV=12.66 kW=90  kVAR=40  Model=1 daily=LS_Comm

New Load.Load19 Bus1=19 Phases=3 kV=12.66 kW=90  kVAR=40  Model=1 daily=LS_Ind
New Load.Load20 Bus1=20 Phases=3 kV=12.66 kW=90  kVAR=40  Model=1 daily=LS_Ind
New Load.Load21 Bus1=21 Phases=3 kV=12.66 kW=90  kVAR=40  Model=1 daily=LS_Ind
New Load.Load22 Bus1=22 Phases=3 kV=12.66 kW=90  kVAR=40  Model=1 daily=LS_Ind
New Load.Load23 Bus1=23 Phases=3 kV=12.66 kW=90  kVAR=50  Model=1 daily=LS_Ind
New Load.Load24 Bus1=24 Phases=3 kV=12.66 kW=420 kVAR=200 Model=1 daily=LS_Ind
New Load.Load25 Bus1=25 Phases=3 kV=12.66 kW=420 kVAR=200 Model=1 daily=LS_Ind

New Load.Load26 Bus1=26 Phases=3 kV=12.66 kW=60  kVAR=25  Model=1 daily=LS_Res
New Load.Load27 Bus1=27 Phases=3 kV=12.66 kW=60  kVAR=25  Model=1 daily=LS_Res
New Load.Load28 Bus1=28 Phases=3 kV=12.66 kW=60  kVAR=20  Model=1 daily=LS_Res
New Load.Load29 Bus1=29 Phases=3 kV=12.66 kW=120 kVAR=70  Model=1 daily=LS_Res
New Load.Load30 Bus1=30 Phases=3 kV=12.66 kW=200 kVAR=600 Model=1 daily=LS_Res
New Load.Load31 Bus1=31 Phases=3 kV=12.66 kW=150 kVAR=70  Model=1 daily=LS_Res
New Load.Load32 Bus1=32 Phases=3 kV=12.66 kW=210 kVAR=100 Model=1 daily=LS_Res
New Load.Load33 Bus1=33 Phases=3 kV=12.66 kW=60  kVAR=40  Model=1 daily=LS_Res

New Capacitor.Comp18 Bus1=18 Phases=3 kV=12.66 kVAR=160
New Capacitor.Comp33 Bus1=33 Phases=3 kV=12.66 kVAR=225

New Generator.BaseDG18 Bus1=18 Phases=3 kV=12.66 kW=195 PF=0.98 Model=1 daily=LS_Comm
New Generator.BaseDG22 Bus1=22 Phases=3 kV=12.66 kW=195 PF=0.98 Model=1 daily=LS_Ind
New Generator.BaseDG25 Bus1=25 Phases=3 kV=12.66 kW=345 PF=0.98 Model=1 daily=LS_Ind
New Generator.BaseDG33 Bus1=33 Phases=3 kV=12.66 kW=285 PF=0.98 Model=1 daily=LS_Res
"""

EVCS_3 = [2, 3, 19]
EVCS_6 = [2, 3, 4, 19, 20, 22]
EVCS_9 = [2, 3, 4, 5, 6, 19, 20, 21, 22]

SCENARIOS = [
    {"case": "Case 1",     "evcs": [],     "dg_sites": [], "dg_kw": 0,   "bess_kw": 0,   "bess_sched": None},
    {"case": "Case 2.1",   "evcs": EVCS_3, "dg_sites": [], "dg_kw": 0,   "bess_kw": 0,   "bess_sched": None},
    {"case": "Case 2.2",   "evcs": EVCS_6, "dg_sites": [], "dg_kw": 0,   "bess_kw": 0,   "bess_sched": None},
    {"case": "Case 2.3",   "evcs": EVCS_9, "dg_sites": [], "dg_kw": 0,   "bess_kw": 0,   "bess_sched": None},
    {"case": "Case 3.1",   "evcs": EVCS_9, "dg_sites": [11, 13], "dg_kw": 700, "bess_kw": 0, "bess_sched": None},
    {"case": "Case 3.2",   "evcs": EVCS_9, "dg_sites": [10, 11, 12, 13, 14, 29, 30], "dg_kw": 200, "bess_kw": 0, "bess_sched": None},
    {"case": "Case 3.3",   "evcs": EVCS_9, "dg_sites": [8, 9, 11, 12, 13, 14, 15, 26, 28, 29, 30, 31, 32, 33], "dg_kw": 100, "bess_kw": 0, "bess_sched": None},
    {"case": "Case 4.1.1", "evcs": EVCS_9, "dg_sites": [8, 10],  "dg_kw": 700, "bess_kw": 210, "bess_sched": "BESS_12D_12C"},
    {"case": "Case 4.1.2", "evcs": EVCS_9, "dg_sites": [12, 29], "dg_kw": 700, "bess_kw": 210, "bess_sched": "BESS_12C_12D"},
    {"case": "Case 4.1.3", "evcs": EVCS_9, "dg_sites": [11, 29], "dg_kw": 700, "bess_kw": 210, "bess_sched": "BESS_4D_4C_3X"},
    {"case": "Case 4.2.1", "evcs": EVCS_9, "dg_sites": [8, 9, 10, 11, 13, 27, 30], "dg_kw": 200, "bess_kw": 60, "bess_sched": "BESS_12D_12C"},
    {"case": "Case 4.2.2", "evcs": EVCS_9, "dg_sites": [8, 9, 11, 13, 14, 26, 33], "dg_kw": 200, "bess_kw": 60, "bess_sched": "BESS_12C_12D"},
    {"case": "Case 4.2.3", "evcs": EVCS_9, "dg_sites": [8, 10, 12, 13, 14, 29, 30], "dg_kw": 200, "bess_kw": 60, "bess_sched": "BESS_4D_4C_3X"},
    {"case": "Case 4.3.1", "evcs": EVCS_9, "dg_sites": [8, 9, 11, 12, 13, 14, 24, 25, 26, 27, 28, 29, 30, 31], "dg_kw": 100, "bess_kw": 30, "bess_sched": "BESS_12D_12C"},
    {"case": "Case 4.3.2", "evcs": EVCS_9, "dg_sites": [8, 9, 10, 11, 12, 13, 14, 26, 27, 28, 30, 31, 32, 33], "dg_kw": 100, "bess_kw": 30, "bess_sched": "BESS_12C_12D"},
    {"case": "Case 4.3.3", "evcs": EVCS_9, "dg_sites": [8, 9, 10, 11, 12, 13, 14, 16, 25, 26, 28, 29, 30, 31], "dg_kw": 100, "bess_kw": 30, "bess_sched": "BESS_4D_4C_3X"},
]

def get_bus_voltages(sc):
    for line in BASE_DSS_SCRIPT.strip().splitlines():
        line = line.strip()
        if line and not line.startswith("!"):
            dss.Text.Command(line)
    for b in sc["evcs"]:
        prof = "EV_Comm" if b <= 18 else ("EV_Ind" if b <= 25 else "EV_Res")
        dss.Text.Command(f"New Load.EVCS_{b} Bus1={b} Phases=3 kV=12.66 kW=250 PF=0.95 Model=1 daily={prof}")
    for b in sc["dg_sites"]:
        dss.Text.Command(f"New Generator.WTDG_{b} Bus1={b} Phases=3 kV=12.66 kW={sc['dg_kw']} PF=0.95 Model=1 daily=Wind_PU")
        if sc["bess_kw"] > 0 and sc["bess_sched"]:
            dss.Text.Command(f"New Generator.BESS_{b} Bus1={b} Phases=3 kV=12.66 kW={sc['bess_kw']} PF=0.95 Model=1 daily={sc['bess_sched']}")

    dss.Text.Command("Set VoltageBases=[12.66]")
    dss.Text.Command("CalcVoltageBases")
    dss.Text.Command("Set mode=daily stepsize=1h number=1")

    v_24h = np.zeros((24, 33))
    for h in range(24):
        dss.Solution.Solve()
        for idx in range(33):
            dss.Circuit.SetActiveBus(str(idx + 1))
            mags = dss.Bus.puVmagAngle()[0::2]
            v_24h[h, idx] = np.mean(mags)
    return v_24h

v_map = {sc["case"]: get_bus_voltages(sc) for sc in SCENARIOS}

# =========================================================================
# 2. VẼ BIÊN DẠNG ĐIỆN ÁP DỌC 33 NÚT CHO TỪNG NHÓM CASE (CÓ KHUNG ZOOM)
# =========================================================================
buses = np.arange(1, 34)

profile_groups = [
    {
        "filename": "Fig_Bien_Dang_33Bus_Case2.png",
        "title": "(a) Biên dạng điện áp 33 nút – Case 1 & Case 2 (Tăng EVCS)",
        "cases": [
            ("Case 1",   "Case 1 (Cơ sở)",   "#222222", "--", "o"),
            ("Case 2.1", "Case 2.1 (3 EVCS)", "#1f77b4", "-",  "s"),
            ("Case 2.2", "Case 2.2 (6 EVCS)", "#ff7f0e", "-",  "^"),
            ("Case 2.3", "Case 2.3 (9 EVCS)", "#d62728", "-",  "d"),
        ]
    },
    {
        "filename": "Fig_Bien_Dang_33Bus_Case3.png",
        "title": "(b) Biên dạng điện áp 33 nút – Case 3 (Phân tán WTDG)",
        "cases": [
            ("Case 2.3", "Case 2.3 (Chưa WTDG)", "#d62728", "--", "o"),
            ("Case 3.1", "Case 3.1 (2x700 kW)",   "#2ca02c", "-",  "s"),
            ("Case 3.2", "Case 3.2 (7x200 kW)",   "#1f77b4", "-",  "^"),
            ("Case 3.3", "Case 3.3 (14x100 kW)",  "#9467bd", "-",  "d"),
        ]
    },
    {
        "filename": "Fig_Bien_Dang_33Bus_Case4_1.png",
        "title": "(c) Biên dạng điện áp 33 nút – Case 4.1 (2 cụm WTDG-BESS)",
        "cases": [
            ("Case 3.1",   "Case 3.1 (Không BESS)",  "#2ca02c", "--", "o"),
            ("Case 4.1.1", "Case 4.1.1 (12D-12C)",   "#e15759", "-",  "s"),
            ("Case 4.1.2", "Case 4.1.2 (12C-12D)",   "#1f77b4", "-",  "^"),
            ("Case 4.1.3", "Case 4.1.3 (4D-4C-3X)",  "#f28e2b", "-",  "d"),
        ]
    },
    {
        "filename": "Fig_Bien_Dang_33Bus_Case4_2.png",
        "title": "(d) Biên dạng điện áp 33 nút – Case 4.2 (7 cụm WTDG-BESS)",
        "cases": [
            ("Case 3.2",   "Case 3.2 (Không BESS)",  "#2ca02c", "--", "o"),
            ("Case 4.2.1", "Case 4.2.1 (12D-12C)",   "#e15759", "-",  "s"),
            ("Case 4.2.2", "Case 4.2.2 (12C-12D)",   "#1f77b4", "-",  "^"),
            ("Case 4.2.3", "Case 4.2.3 (4D-4C-3X)",  "#f28e2b", "-",  "d"),
        ]
    },
    {
        "filename": "Fig_Bien_Dang_33Bus_Case4_3.png",
        "title": "(e) Biên dạng điện áp 33 nút – Case 4.3 (14 cụm WTDG-BESS)",
        "cases": [
            ("Case 3.3",   "Case 3.3 (Không BESS)",  "#2ca02c", "--", "o"),
            ("Case 4.3.1", "Case 4.3.1 (12D-12C)",   "#e15759", "-",  "s"),
            ("Case 4.3.2", "Case 4.3.2 (12C-12D)",   "#1f77b4", "-",  "^"),
            ("Case 4.3.3", "Case 4.3.3 (4D-4C-3X)",  "#f28e2b", "-",  "d"),
        ]
    },
]

def draw_33bus_profile(ax, grp, is_single=False):
    # Khung phóng to vùng cuối tuyến thương mại (Bus 10 -> 18) đặt ở góc trên phải
    axins = inset_axes(ax, width="40%", height="38%", loc="upper right", borderpad=1.2)

    for cname, label, color, ls, mk in grp["cases"]:
        v_avg = np.mean(v_map[cname], axis=0)
        ax.plot(buses, v_avg, linestyle=ls, marker=mk, markersize=3.2, linewidth=1.4, color=color, label=label)
        axins.plot(buses[9:18], v_avg[9:18], linestyle=ls, marker=mk, markersize=2.8, linewidth=1.3, color=color)

    ax.axhline(0.95, color="red", linestyle=":", linewidth=1.1, label="Ngưỡng dưới (0.95 p.u.)")
    ax.set_ylim(0.948, 1.002)
    ax.set_xlim(0.5, 33.5)
    ax.set_xticks(buses if is_single else np.arange(1, 34, 2))
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend(fontsize=7.2 if not is_single else 8.2, loc="lower left", frameon=True)

    # Định dạng khung zoom Nút 10-18
    axins.set_xlim(9.8, 18.2)
    axins.set_ylim(0.9535, 0.9625)
    axins.set_xticks([10, 12, 14, 16, 18])
    axins.tick_params(labelsize=6.5)
    axins.grid(True, linestyle=":", alpha=0.4)
    axins.set_title("Zoom Nút 10–18", fontsize=7, pad=2)

# 1. Xuất 1 ảnh gộp đủ 5 nhóm (16 kịch bản)
fig = plt.figure(figsize=(16, 8.2), dpi=300)
gs = GridSpec(2, 6, figure=fig)
positions = [gs[0, 0:2], gs[0, 2:4], gs[0, 4:6], gs[1, 1:3], gs[1, 3:5]]

for pos, grp in zip(positions, profile_groups):
    ax = fig.add_subplot(pos)
    draw_33bus_profile(ax, grp, is_single=False)
    ax.set_title(grp["title"], fontsize=9.2, fontweight="bold")
    ax.set_ylabel("Điện áp TB 24h (p.u.)", fontsize=8.8)
    ax.set_xlabel("Thứ tự nút (Bus)", fontsize=8.8)

plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, "Fig_Bien_Dang_33Bus_Tong_Hop.png"), dpi=300)
plt.close(fig)

# 2. Xuất 5 ảnh riêng biệt cho từng nhóm Case
for grp in profile_groups:
    fig_s, ax_s = plt.subplots(figsize=(9.5, 4.5), dpi=300)
    draw_33bus_profile(ax_s, grp, is_single=True)
    ax_s.set_title(grp["title"].split(") ")[1], fontsize=11, fontweight="bold")
    ax_s.set_ylabel("Điện áp trung bình 24h (p.u.)", fontsize=10)
    ax_s.set_xlabel("Thứ tự nút (Bus)", fontsize=10)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, grp["filename"]), dpi=300)
    plt.close(fig_s)

print(f"Hoàn tất! Đã lưu ảnh gộp 'Fig_Bien_Dang_33Bus_Tong_Hop.png' và 5 ảnh lẻ từng Case tại:\n{OUT_DIR}")