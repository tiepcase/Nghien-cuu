# Untitled

## 1. Xác định và đánh giá tính khả thi của ý tưởng nghiên cứu

### 1.1 Xác định kết quả cần đạt và phương pháp luận nghiên cứu

- Lựa chọn ý tưởng.
- Phác thảo mục tiêu nghiên cứu và kết quả nghiên cứu cần đạt được dưới dạng ý gạch đầu dòng (ví dụ: *DR tòa nhà hoặc điều độ Microgrid bằng cách điều khiển phối hợp HVAC, Shading, Lighting, BESS, HESS, iTES, PV...*).
- Phác thảo phương pháp luận đạt được kết quả (ví dụ: *Classic MORL đối sánh với Quantum MORL sử dụng mạch lượng tử biến phân VQC*).

### 1.2 Literature review đánh giá tính mới và Research Gaps

- Dùng **Perplexity** rà soát rộng bối cảnh bài toán và khoanh vùng **Research Gaps**.
    
    > **📋 Prompt 1.2A — Tìm Research Gaps với Perplexity:**
    > 
    > 
    > ```
    > Hãy thực hiện Literature Review chuyên sâu từ các bài báo Q1 (ưu tiên giai đoạn 2022–2026 trên các tạp chí như Applied Energy, IEEE Transactions...) cho bài toán: [Mô tả bài toán, ví dụ: Điều độ đa mục tiêu Microgrid tích hợp BESS/HESS và DERs].
    > Phương pháp dự kiến sử dụng: [Mô tả phương pháp, ví dụ: Multi-Objective Reinforcement Learning kết hợp Quantum RL].
    > Yêu cầu:
    > 1. Phân nhóm các hướng tiếp cận hiện có và chỉ rõ hạn chế kỹ thuật chưa được giải quyết triệt để của từng nhóm.
    > 2. Xác định 3–4 Research Gaps cụ thể, rõ ràng để làm cơ sở biện luận cho phương pháp đề xuất.
    > 3. Trích dẫn đầy đủ tên bài báo, tác giả, năm, tạp chí và DOI dưới mỗi ý.
    > ```
    > 
- Dùng **Consensus** kiểm tra xem câu hỏi nghiên cứu và các khoảng trống dự kiến đã có nền tảng bài báo thực chứng hỗ trợ chưa.
- Dùng **Claude Opus** (hoặc Agent trong Antigravity) đánh giá tính mới và đối chiếu với **Scope & Aim** của tạp chí Q1 / Số đặc biệt (Special Issue) mục tiêu.
    
    > **📋 Prompt 1.2B — Đánh giá tính mới & Khớp Scope tạp chí Q1 (Claude Opus / Antigravity):**
    > 
    > 
    > ```
    > Dưới đây là ý tưởng nghiên cứu, các Research Gaps vừa xác định và nội dung Scope & Aim của tạp chí / Special Issue mục tiêu (ví dụ: Applied Energy):
    > - Ý tưởng & Phương pháp: [...]
    > - Kết quả dự kiến: [...]
    > - Scope & Aim tạp chí: [...]
    > 
    > Hãy đóng vai Associate Editor của tạp chí Q1 trên để:
    > 1. Đánh giá thẳng thắn tính mới (Novelty) và đóng góp học thuật: Đã đủ tầm Q1 chưa? Điểm nào dễ bị Reviewer bắt bẻ là "incremental" (cải tiến nhỏ)?
    > 2. Đề xuất hiệu chỉnh cụ thể về phương pháp luận và thiết kế kịch bản kết quả (Results & Discussion) để nâng cao tối đa khả năng được chấp nhận đăng.
    > 3. Đề xuất khung cấu trúc Proposed Methodology Framework và dàn ý sơ bộ các tiểu mục của phần Results and Discussion.
    > ```
    > 

### 1.3 Chốt định hướng trên Notion và khởi tạo 3 file điều hướng cốt lõi

Sau khi chốt trên Notion 4 nội dung vàng (**Research Gaps**, **Phương pháp luận**, **Mục tiêu cụ thể**, **Dàn ý sơ bộ Results & Discussion**), khởi tạo dự án trên Antigravity với 3 thành phần đầu vào:

- `docs/idea.md`: Lưu Research gaps, Mục tiêu cụ thể, Khung phương pháp luận và Dàn bài sơ bộ phần *Results & Discussion*.
- `docs/formulation_and_rules.md`: Lưu các giả định vật lý (`Assumptions`), mô hình toán học phần tử (`Formulation`), quy tắc code và **Quy chuẩn tạp chí Q1 (`Q1 Journal Rules`)**.
- `template/`: Lưu bộ template LaTeX của tạp chí Q1 mục tiêu (ví dụ `elsarticle` của Elsevier hoặc `IEEEtran`).

> **🔍 Điểm kiểm tra chất lượng — HITL Checkpoint #1 (Cuối Mục 1):**
> 
> - **Xem ở đâu:** Ngay trên trang Notion của bài báo và 2 file `docs/idea.md`, `docs/formulation_and_rules.md`.
> - **Tự kiểm tra:**
>     1. Research gaps đã chỉ ra được **mâu thuẫn kỹ thuật thực sự** chưa (hay chỉ là "chưa ai ghép A với B")?
>     2. Các tiểu mục dự kiến của *Results & Discussion* có trả lời trực tiếp cho từng Research Gap và từng Mục tiêu đã nêu không?
>     3. Đã kiểm tra chéo trên **Consensus** tối thiểu 3–5 bài báo tổng quan/cốt lõi để chắc chắn chưa có bài Q1 nào làm y hệt chưa?

---

## 2. Chạy kết quả nghiên cứu và chuẩn bị nội dung chính mục Results and Discussion trên Antigravity

### 2.1 Kiến trúc thư mục chuẩn cho dự án nghiên cứu (Tích hợp PaperOrchestra & Notion Review)

```
WORKSPACES DIRECTORIES

project_root/
├── .agent/
│   └── skills/                          # Bộ kỹ năng Ar9av/PaperOrchestra tích hợp trong Antigravity
│       ├── paper-orchestra/             # Orchestrator điều phối quy trình biên soạn bài báo
│       ├── agent-research-aggregator/   # [Bước 6] Tổng hợp kết quả thành docs/experimental_log.md
│       ├── outline-agent/               # [Mục 3] Lập dàn bài tổng thể manuscript/outline.json
│       ├── plotting-agent/              # [Mục 4] Vẽ sơ đồ Framework & biểu đồ chuẩn xuất bản
│       ├── literature-review-agent/     # [Mục 4] Tìm & xác thực TLTK (Semantic Scholar/Crossref/OpenAlex)
│       ├── section-writing-agent/       # [Mục 4] Đổ bảng booktabs, nhúng hình & viết các mục vào LaTeX
│       ├── content-refinement-agent/    # [Mục 4] Tinh chỉnh văn phong, mạch logic & quy chuẩn Q1
│       └── paper-autoraters/            # [Mục 4] Chấm điểm tự động (Citation F1, LR 6 trục, SxS Quality)
│
├── docs/                                # SINGLE SOURCE OF TRUTH (Đồng bộ xuyên suốt 6 bước)
│   ├── idea.md                          # [Bước 1] Research gaps, Mục tiêu, Khung Framework & Dàn ý R&D
│   ├── formulation_and_rules.md         # [Bước 1] Giả định, Mô hình toán học, Code rules & Q1 Journal rules
│   ├── experimental_log.md              # [Bước 6] Bảng số liệu định lượng & thảo luận 4 tầng cho PaperOrchestra
│   └── refs/                            # Tài liệu tham khảo gốc (PDF/ghi chú thô nếu cần lưu cục bộ)
│
├── template/                            # [Bước 1 / Mục 3] Template LaTeX tạp chí Q1 (elsarticle / IEEEtran)
│
├── data/                                # Dữ liệu đầu vào của bài toán (chỉ đọc, không sửa đè dữ liệu gốc)
│   ├── raw/                             # Dữ liệu thô ban đầu (phụ tải, PV/gió, giá điện...)
│   └── processed/                       # Dữ liệu đã tiền xử lý/chia tập
│
├── configs/
│   ├── base.yaml                        # [Bước 1] Tham số cố định của bài toán
│   ├── step2_unit_smoke.yaml            # [Bước 2] Ghi đè siêu nhỏ test từng component độc lập
│   ├── step3_framework_pilot.yaml       # [Bước 3] Ghi đè dữ liệu rút gọn & cờ bật/tắt từng phần Framework
│   ├── exp_sections/                    # [Bước 4] Cấu hình ngắn theo từng tiểu mục Results & Discussion
│   │   ├── sec_1_pareto.yaml
│   │   ├── sec_2_hess_dispatch.yaml
│   │   └── ...
│   └── step5_final_sync.yaml            # [Bước 5] Chạy tái lập đồng bộ về 1 phiên bản Framework cuối (v_final)
│
├── src/                                 # [Bước 2–5] Toàn bộ logic tính toán chia nhỏ tới cấp độ thành phần
│   ├── envs/
│   │   ├── components/                  # Các module vật lý/toán học độc lập
│   │   │   ├── bess_degradation.py      # Mô hình lão hóa Rainflow và giới hạn SoC của BESS
│   │   │   ├── hess_power_split.py      # Bộ lọc phân tách công suất BESS - Siêu tụ
│   │   │   └── ders_generator.py        # Mô hình phát công suất PV, Điện gió và phụ tải
│   │   ├── wrappers/                    # Các khối trung gian bổ sung khi hiệu chỉnh Framework ở Bước 3
│   │   │   └── utopia_nadir_norm.py     # Chuẩn hóa động không gian mục tiêu về [0, 1]
│   │   └── microgrid_morl_env.py        # Môi trường tích hợp chuẩn Gymnasium
│   ├── agents/
│   │   ├── classic_morl/                # Các thuật toán MORL cổ điển (MO-PPO, Envelope-MORL...)
│   │   └── quantum_morl/                # Các thành phần Quantum RL (VQC ansatz, data re-uploading)
│   ├── evaluation/
│   │   ├── pareto_metrics.py            # Tính toán Hypervolume (HV), Sparsity, Expected Utility
│   │   └── statistical_tests.py         # Kiểm định thống kê đa hạt giống (multi-seed)
│   └── visualization/
│       ├── main_paper_plots.py          # [Bước 5–6] Hàm xuất biểu đồ chuẩn Q1 (.pdf/.svg & .png 300 DPI)
│       └── supp_plots.py                # [Bước 3 & 5] Hàm xuất biểu đồ chẩn đoán & Phụ lục
│
├── tests/                               # [Bước 2] Kiểm thử tự động cấp độ thành phần (Smoke / Unit tests)
│   └── test_components.py               # Kiểm tra chiều dữ liệu, ràng buộc vật lý, NaN & đạo hàm
│
├── scripts/                             # [Bước 4] Kịch bản thực thi đầu cuối trên Server CPU/GPU qua CLI
│   ├── run_training_batch.py            # Chạy hàng loạt ma trận kịch bản (hỗ trợ checkpoint & resume)
│   └── evaluate_checkpoints.py          # Trích xuất kết quả từ trọng số mô hình ra bảng .parquet/.csv
│
├── results/                             # Toàn bộ kết quả đầu ra (phân tách rõ nháp – thô – tinh gọn)
│   ├── pilot_runs/                      # [Bước 3] Lưu log trung gian & ảnh chụp config của từng lần thử Framework
│   │   └── <run_id>/
│   │       └── config_snapshot.yaml     # Bản sao cấu hình tự động lưu kèm kết quả lần chạy <run_id>
│   ├── checkpoints/                     # [Bước 4] Trọng số mô hình (lưu trên Server, không đẩy lên Git)
│   ├── processed_metrics/               # [Bước 4] Bảng dữ liệu siêu nhẹ (.parquet, .csv) đồng bộ về Laptop
│   ├── server_run_summary.md            # [Bước 4] Báo cáo tự động trạng thái chạy batch trên Server
│   └── figures/                         # [Bước 5–6] Hình chuẩn xuất bản (.pdf/.svg cho LaTeX, .png cho Notion)
│
├── notebooks/                           # Quy tắc bắt buộc: ≤ 10 dòng code/cell, chỉ gọi hàm từ src/
│   ├── main_results_discussion.ipynb    # [Bước 6] NOTEBOOK CHÍNH: Cặp đôi Code hiển thị + Markdown 4 tầng
│   └── supplementary/                   # [Bước 3 & 5] NOTEBOOK PHỤ: Chẩn đoán, Ablation, Sensitivity & Appendix
│       ├── supp_01_hyperparam_ablation.ipynb
│       ├── supp_02_hess_filter_sensitivity.ipynb
│       └── supp_03_exploratory_failed_runs.ipynb
│
└── manuscript/                          # [Mục 3–6] Khu vực biên soạn bản thảo LaTeX & Review trên Notion
    ├── outline_sections/                # [Mục 3.1–3.6] Dàn ý chi tiết từng section đã duyệt tuần tự
    │   ├── 01_introduction_outline.md
    │   ├── 02_literature_review_outline.md
    │   ├── 03_problem_formulation_outline.md
    │   ├── 04_proposed_methodology_outline.md
    │   ├── 05_results_discussion_outline.md
    │   └── 06_conclusion_abstract_outline.md
    ├── outline.json                     # [Mục 3.7] File tổng hợp chuẩn hóa cho PaperOrchestra ở Mục 4
    ├── evidence_packs/                  # [Mục 4] Hồ sơ TLTK đã xác thực (Semantic Scholar/Crossref) cho section-writing-agent
    │   ├── lit_pack_01_intro.md
    │   ├── lit_pack_02_lr.md
    │   ├── lit_pack_03_formulation.md
    │   ├── lit_pack_04_method.md
    │   └── lit_pack_05_rd.md
    ├── sections/                        # [Mục 4.1–4.6] Toàn văn Structured Markdown từng section (.md)
    │   ├── 00_abstract.md
    │   ├── 00_nomenclature.md
    │   ├── 01_introduction.md
    │   ├── 02_literature_review.md
    │   ├── 03_problem_formulation.md
    │   ├── 04_proposed_methodology.md
    │   ├── 05_results_discussion.md
    │   └── 06_conclusion.md
    ├── full_draft.md                    # [Mục 4.7] Bản thảo Markdown hợp nhất đã chuốt xuôi (CONTENT LOCKED)
    ├── references.bib                   # [Mục 4] BibTeX duy nhất đã xác thực
    ├── evaluation_report.md             # [Mục 4.7] Báo cáo chấm điểm từ paper-autoraters
    ├── references.bib                   # [Mục 4] Danh mục BibTeX đã xác thực chống hallucination
    ├── main.tex                         # [Mục 4] Bản thảo LaTeX ghép nối hoàn chỉnh theo template Q1
    ├── main.pdf                         # [Mục 5] File PDF biên dịch cuối cùng để nộp tạp chí
    ├── supplementary_material.tex       # [Mục 5] Phụ lục đóng gói từ notebooks/supplementary/
    ├── highlights.md                    # [Mục 5] 3–5 gạch đầu dòng Highlights (≤ 85 ký tự/dòng)
    ├── submission_package.md            # [Mục 6] Cover Letter, CRediT Author Statement, Suggested Reviewers
    ├── reviewer_comments_R1.md          # [Mục 6] Lưu nhận xét phản biện các vòng R1..RN
    ├── response_to_reviewers_R1.md      # [Mục 6] Thư trả lời phản biện Point-by-Point
    └── notion_review/                   # Bản Markdown + hình .png đồng bộ lên Notion để đọc/duyệt như Word
        ├── 01_outline_review.md
        ├── 02_results_discussion_draft.md
        ├── 03_methodology_formulation_draft.md
        └── 04_intro_litreview_draft.md
    └── revisions/                       # [Mục 6.2] Quản lý độc lập từng vòng phản biện R1..RN
        └── R1/
            ├── reviewer_comments_R1.md
            ├── rebuttal_action_matrix.md
            ├── change_log_R1.md
            ├── full_draft_R1.md
            ├── evaluation_report_R1.md  # Đối sánh SxS giữa bản R0 và bản R1 bằng paper-autoraters
            ├── response_to_reviewers_R1.md
            ├── main_R1_clean.pdf
            └── main_R1_marked.pdf       # Bản tô màu xanh (\textcolor{blue} hoặc latexdiff)
```

### 2.2 Quy trình 6 bước từ ý tưởng sơ bộ đến dự thảo Results & Discussion hoàn chỉnh

> **Nguyên tắc xuyên suốt:** Mọi thay đổi về công thức, kiến trúc Framework hay dàn ý phát sinh trong 6 bước đều được yêu cầu Agent cập nhật đồng bộ ngay vào `docs/formulation_and_rules.md` và `docs/idea.md` để không bị lệch thông tin khi chuyển sang Giai đoạn viết bài (`PaperOrchestra` ở Mục 3).
> 

### Bước 1 - Antigravity App: Khởi tạo dự án, chuẩn hóa hồ sơ đầu vào và phân rã kiến trúc thành phần

- **Liên kết quy trình:**
    - *Đầu vào (từ Mục 1):* 4 nội dung đã chốt trên Notion (Research gaps, Phương pháp luận, Mục tiêu cụ thể, Dàn ý sơ bộ Results & Discussion) và Scope & Aim tạp chí mục tiêu.
    - *Đầu ra bàn giao (sang Bước 2):* Bộ khung thư mục dự án, cấu hình gốc `configs/base.yaml` và bản đồ ánh xạ toàn bộ các module `.py` cần lập trình.
- **Mô tả tổng quát:**
    1. Mở **Antigravity App**, khởi tạo Workspace mới và nạp thông tin từ Mục 1 vào 2 file điều hướng trong `docs/` cùng file cấu hình gốc `configs/base.yaml`.
    2. Quy định rõ ràng các nguyên tắc kỹ thuật trong `docs/formulation_and_rules.md`:
        - **Không viết logic tính toán dài quá 10 dòng trực tiếp trong Jupyter Notebook**; mọi hàm tính toán phải tách thành module con trong `src/` và nạp động qua `%autoreload 2`.
        - Toàn bộ cấu hình chạy thử nghiệm ở các bước sau phải kế thừa `configs/base.yaml` (không viết cứng tham số trong code).
    3. Giao cho **Planning Agent** chuyển hóa dàn ý sơ bộ phần *Results & Discussion* thành **Implementation Plan**, ánh xạ từng tiểu mục kết quả tới: (a) các module `.py` cần viết trong `src/`, (b) các file dữ liệu đầu ra `.parquet`/`.csv` cần lưu, và (c) vị trí hiển thị tại `main_results_discussion.ipynb` hay `notebooks/supplementary/`.
- **Hướng dẫn tạo nội dung các file sinh ra ở Bước 1:**
    - **`docs/idea.md`** *(tạo từ nội dung Mục 1 trên Notion)*: Gồm 4 mục gạch đầu dòng ngắn gọn: (1) *Target Journal & Scope*, (2) *Research Gaps*, (3) *Specific Objectives*, (4) *Proposed Methodology Overview* (mô tả các khối chức năng từ đầu vào đến đầu ra) & *Preliminary Results & Discussion Outline* (danh sách tiểu mục dự kiến).
    - **`docs/formulation_and_rules.md`**: Gồm 4 mục: (1) *Assumptions* (các giả định khoa học), (2) *Mathematical Formulation* (biến số, phương trình, ràng buộc vật lý/toán học kèm đơn vị đo), (3) *Coding Rules* (tách module `src/`, giới hạn notebook $\le 10$ dòng, kiểm tra kiểu dữ liệu), và (4) *Q1 Journal Style Rules* (yêu cầu cấu trúc mục, ẩn danh case-study, chuẩn bảng/hình).
    - `docs/implementation_plan.md`
    - **`configs/base.yaml`**: Chỉ chứa các **tham số cố định của bài toán** không đổi giữa các lần chạy thử, ví dụ:
        
        ```yaml
        project:
          name: "ten_du_an"
          raw_data_dir: "data/raw"
          processed_metrics_dir: "results/processed_metrics"
        system_params:      # Thông số vật lý / hệ thống cố định của bài toán
          time_step_hours: 1.0
          horizon_steps: 24
        evaluation_metrics: # Danh sách chỉ số đánh giá chính thức cần xuất
          - metric_1
          - metric_2
        ```
        
- **Ví dụ áp dụng (MORL Microgrid - Classic RL & Quantum RL) kết hợp Prompt:**
    - *Bối cảnh:* Bạn khởi tạo dự án điều độ đa mục tiêu Microgrid tối ưu 3 hàm mục tiêu ($f_1$: chi phí điện lưới, $f_2$: suy giảm dung lượng BESS, $f_3$: phát thải/cắt giảm DERs) với 4 tiểu mục kết quả dự kiến: (4.1) Mặt Pareto Classic vs. Quantum MORL, (4.2) Vai trò HESS bảo vệ BESS, (4.3) Hiệu quả tham số VQC, (4.4) Độ bền vững khi tải/PV biến động.
    - *Prompt sử dụng trong Antigravity App:*
        
        ```
        Hãy khởi tạo cấu trúc thư mục dự án nghiên cứu theo chuẩn (docs/, configs/, src/, scripts/, results/, notebooks/, manuscript/) cho đề tài: "Điều độ đa mục tiêu Microgrid tích hợp BESS, HESS và DERs bằng Classic MORL và Quantum MORL".
        1. Tạo `docs/idea.md` và `docs/formulation_and_rules.md` dựa trên phác thảo sau: [dán 4 mục từ Mục 1 Notion]. Ghi rõ quy tắc: không viết logic tính toán quá 10 dòng trong Notebook, toàn bộ code tính toán nằm trong `src/`.
        2. Tạo `configs/base.yaml` chứa các thông số vật lý cố định của Microgrid (dung lượng BESS, giới hạn SoC, công suất siêu tụ HESS, hệ số phát thải lưới điện, bước thời gian 1h, chu kỳ 24h).
        3. Lập một Implementation Plan ánh xạ 4 tiểu mục Results & Discussion sang danh sách các module `.py` cần tách nhỏ trong `src/` (tách riêng mô hình lão hóa Rainflow của BESS khỏi bộ lọc chia công suất HESS; tách riêng nhánh classic_morl và quantum_morl dùng chung bộ đánh giá Pareto) và tên các file `.parquet` đầu ra tương ứng.
        ```
        
    - *Kết quả bàn giao:* Agent tạo sẵn cây thư mục, 3 file cấu hình/điều hướng cốt lõi và bảng kế hoạch ánh xạ rõ từng file `.py` cần viết ở Bước 2.
- **🔍 Kiểm tra nhanh (HITL Checkpoint #1):** Mở `docs/formulation_and_rules.md` và `configs/base.yaml` kiểm tra xem thông số hệ thống, đơn vị đo và danh sách module trong Implementation Plan đã bao phủ hết các thành phần của bài toán chưa trước khi code.

### Bước 2 - Antigravity IDE: Lập trình module tính toán cấp độ thành phần và kiểm thử độc lập

- **Liên kết quy trình:**
    - *Đầu vào (từ Bước 1):* `docs/formulation_and_rules.md`, `configs/base.yaml` và `Implementation Plan`.
    - *Đầu ra bàn giao (sang Bước 3):* Toàn bộ các module thành phần và môi trường mô phỏng trong `src/` đã vượt qua kiểm thử độc lập (đảm bảo đúng công thức toán học và không lỗi cú pháp/số học).
- **Mô tả tổng quát:**
    1. Từ Antigravity App nhấn **Open in IDE** để chuyển sang **Antigravity IDE** trên Laptop.
    2. Lập trình từng module độc lập từ nhỏ đến lớn theo đúng `Implementation Plan`. Mỗi module chỉ đảm nhận một chức năng toán học/vật lý/thuật toán duy nhất, nhận tham số từ `configs/base.yaml`, có khai báo rõ kiểu dữ liệu đầu vào/đầu ra và ràng buộc biên.
    3. Tạo file cấu hình kiểm thử siêu nhẹ `configs/step2_unit_smoke.yaml` và bộ kịch bản kiểm thử tự động `tests/test_components.py` (chạy hoàn tất trong vài giây trên CPU Laptop) để xác nhận từng module độc lập thỏa mãn đúng công thức, chiều dữ liệu và các định luật bảo toàn/ràng buộc vật lý.
    4. **Cơ chế hiệu chỉnh vòng lặp lần 1 (Kỹ thuật & Toán học):** Nếu quá trình kiểm thử phát hiện bất ổn số học (chia cho 0, tràn số `NaN`, đạo hàm triệt tiêu, hoặc xung đột ràng buộc biên), yêu cầu Agent xử lý ngay trong `src/` và cập nhật công thức đã hiệu chỉnh vào `docs/formulation_and_rules.md`.
- **Hướng dẫn tạo nội dung các file sinh ra ở Bước 2:**
    - **Các module trong `src/`**: Mỗi file `.py` gồm: (1) Docstring dẫn chiếu trực tiếp đến số hiệu phương trình trong `docs/formulation_and_rules.md`, (2) Hàm/Class nhận dict tham số từ config, (3) Khẳng định (assertion/clipping) kiểm tra điều kiện biên đầu vào–đầu ra.
    - **`configs/step2_unit_smoke.yaml`** *(file siêu ngắn, chỉ 10–15 dòng, tách riêng hoàn toàn khỏi Bước 3)*: Kế thừa `base.yaml`, chỉ ghi đè kích thước dữ liệu giả lập tối thiểu để test chạy trong vài giây:
        
        ```yaml
        inherit: "base.yaml"
        smoke_test:
          num_samples_or_steps: 5    # Chỉ chạy vài bước/mẫu để kiểm tra công thức
          use_synthetic_data: true   # Dùng dữ liệu giả lập chuẩn hóa
          strict_nan_check: true     # Báo lỗi ngay nếu xuất hiện NaN/Inf
        ```
        
    - **`tests/test_components.py`**: Chứa các hàm test độc lập cho từng module: kiểm tra chiều vector/ma trận, kiểm tra điều kiện biên (vd. giá trị không vượt ngưỡng tối đa/tối thiểu), kiểm tra cân bằng vật lý/toán học và kiểm tra khả năng tính đạo hàm/ngược truyền (nếu có).
- **Ví dụ áp dụng (MORL Microgrid - Classic RL & Quantum RL) kết hợp Prompt:**
    - *Bối cảnh:* Bạn cần lập trình và kiểm thử độc lập bộ chia công suất siêu tụ HESS, mô hình lão hóa BESS, môi trường Microgrid và mạch lượng tử VQC trước khi lắp ghép toàn bộ Framework.
    - *Prompt sử dụng trong Antigravity IDE (Side Panel):*
        
        ```
        Căn cứ vào công thức trong `docs/formulation_and_rules.md` và tham số tại `configs/base.yaml`, hãy lần lượt lập trình các module độc lập sau:
        1. `src/envs/components/hess_power_split.py`: Bộ lọc phân tách công suất yêu cầu P_req(t) thành thành phần biến thiên chậm cho BESS và thành phần tần số cao cho Siêu tụ điện.
        2. `src/envs/components/bess_degradation.py`: Mô hình suy giảm dung lượng pin theo chu kỳ nạp xả và giới hạn SoC.
        3. `src/agents/quantum_morl/vqc_policy.py`: Mạch lượng tử biến phân (VQC) có Data Re-uploading nhận trạng thái Microgrid và vector trọng số đa mục tiêu ω = [ω1, ω2, ω3].
        Sau đó tạo `configs/step2_unit_smoke.yaml` (5 episodes, 24 bước/episode) và `tests/test_components.py` để chạy kiểm thử trên CPU Laptop nhằm xác nhận: (a) cân bằng công suất P_grid + P_DERs + P_HESS = P_load sai số < 1e-6, (b) SoC luôn nằm trong [SoC_min, SoC_max], và (c) đạo hàm lượng tử (Adjoint Differentiation) tính được không bị NaN. Nếu phát hiện lỗi số học, sửa và đồng bộ lại vào `docs/formulation_and_rules.md`.
        ```
        
    - *Kết quả bàn giao:* Toàn bộ `pytest tests/test_components.py` báo **PASSED** trong vài giây; các module đã sẵn sàng lắp ráp thành Framework ở Bước 3.
- **🔍 Kiểm tra nhanh (HITL Checkpoint #2):** Xem báo cáo chạy `tests/test_components.py` và rà nhanh công thức trong các file `src/` cốt lõi (những hàm chứa phương trình vật lý/toán học chính của bài báo) để chắc chắn Agent cài đặt đúng ý đồ toán học của bạn.

### Bước 3 - Antigravity App và IDE: Tích hợp và thử nghiệm theo từng phần của Framework phương pháp luận trên Laptop

- **Liên kết quy trình:**
    - *Đầu vào (từ Bước 2):* Các module thành phần và môi trường đã vượt qua kiểm thử độc lập trong `src/` và `configs/base.yaml`.
    - *Đầu ra bàn giao (sang Bước 4):* Luồng xử lý khép kín của **Framework phương pháp luận** đã được xác nhận vận hành ăn khớp, hợp lý ở quy mô nhỏ, kèm bộ cấu hình nền đã tinh chỉnh để mở rộng chạy thật ở Bước 4.
- **Mô tả tổng quát:**
    1. Thiết lập file cấu hình riêng `configs/step3_framework_pilot.yaml` (kế thừa `configs/base.yaml`, tách biệt hoàn toàn với `step2_unit_smoke.yaml`) nhằm kiểm soát phạm vi dữ liệu rút gọn, **cờ bật/tắt từng khối chức năng của Framework** và chế độ ghi log đầu ra trung gian.
    2. Ghép nối các module từ Bước 2 và chạy thử nghiệm **theo từng phần (từ thượng nguồn tới hạ nguồn)** của Framework trên Laptop để dễ dàng theo dõi và khoanh vùng lỗi:
        - **Phần A — Kiểm tra từng khớp nối & đầu ra trung gian:** Bật lần lượt từng khối chức năng của Framework (qua cờ trong `step3_framework_pilot.yaml`), kiểm tra đầu ra của khối trước có đáp ứng đúng bản chất kỹ thuật/khoa học và định dạng đầu vào của khối kế tiếp hay không.
        - **Phần B — Chạy thử nghiệm khép kín (End-to-End Pilot) ở quy mô nhỏ:** Khi từng phần đã khớp nhau, bật toàn bộ các khối của Framework để chạy một chu trình hoàn chỉnh trên tập dữ liệu rút gọn (chưa chạy toàn bộ các kịch bản so sánh hay quét tham số lớn của Bước 4; chỉ thêm tối đa 1 mốc tham chiếu cơ bản nhất nếu cần đánh giá tính hợp lý).
    3. Tại mỗi phần chạy thử, dùng Notebook chẩn đoán `notebooks/supplementary/supp_03_exploratory_failed_runs.ipynb` vẽ biểu đồ các đại lượng trung gian, đồng thời tự động lưu bản sao cấu hình kèm mã lần chạy (`results/pilot_runs/<run_id>/config_snapshot.yaml`) để không bị lẫn giữa các lần chỉnh sửa.
    4. **Cơ chế hiệu chỉnh vòng lặp lần 2 (Đánh giá & Hiệu chỉnh kiến trúc Framework):** Nếu kết quả ở bất kỳ phần nào cho thấy Framework chưa phù hợp (lệch thang đo, xung đột giữa các khối, đầu ra bất hợp lý, thời gian tính toán bất khả thi), yêu cầu Agent điều chỉnh trực tiếp khối tương ứng hoặc bổ sung module trung gian trong `src/`, chạy lại đúng phần đó để xác nhận cải thiện. Mọi thay đổi kiến trúc Framework được cập nhật ngay vào `docs/formulation_and_rules.md` và `docs/idea.md`.
- **Hướng dẫn tạo nội dung các file sinh ra ở Bước 3:**
    - **`configs/step3_framework_pilot.yaml`** *(ngắn gọn ~25–40 dòng, chỉ ghi đè các phần phục vụ thử nghiệm Framework)*:
        
        ```yaml
        inherit: "base.yaml"
        pilot_run:
          run_id: "pilot_v1_partA"
          data_subset: "7_typical_days"   # Dữ liệu đại diện rút gọn chạy nhanh trên Laptop
          budget_iterations: 150          # Quy mô vòng lặp nhỏ đủ quan sát xu hướng
          save_config_snapshot: true      # Tự động lưu bản sao config vào thư mục kết quả lần chạy
        framework_switches:               # Công tắc bật/tắt từng phần của Framework để test dần
          enable_stage_1_preprocessing: true
          enable_stage_2_physical_layer: true
          enable_stage_3_core_algorithm: false   # Tắt ở Phần A, bật true khi sang Phần B
          enable_normalization_wrapper: false
        diagnostics:
          log_intermediate_signals: true  # Lưu biến trung gian giữa các khối để vẽ hình kiểm tra
        ```
        
    - **`results/pilot_runs/<run_id>/config_snapshot.yaml`**: Bản sao đóng băng tự động của cấu hình đã tạo ra kết quả của `<run_id>`, giúp theo dõi lịch sử thử nghiệm mà không làm dài file config chính.
    - **`notebooks/supplementary/supp_03_exploratory_failed_runs.ipynb`**: Chia từng mục rõ theo `<run_id>` (Phần A, Phần B lần 1, Phần B lần 2 sau hiệu chỉnh...), mỗi mục chỉ gọi hàm vẽ biểu đồ chẩn đoán trung gian và ghi 2–3 dòng nhận xét nguyên nhân đạt/chưa đạt.
- **Ví dụ áp dụng (MORL Microgrid - Classic RL & Quantum RL) kết hợp Prompt:**
    - *Bối cảnh:* Bạn kiểm tra Framework Q-MORL điều độ Microgrid theo 2 phần: Phần A kiểm tra riêng khớp nối `HESS + BESS + Môi trường`, Phần B nối thêm `VQC Q-MORL` chạy thử 150 episodes trên 7 ngày dữ liệu.
    - *Prompt sử dụng cho Phần A & Phần B trong Antigravity App/IDE:*
        
        ```
        Hãy triển khai Bước 3 để thử nghiệm và đánh giá Framework phương pháp luận theo 2 phần nối tiếp trên Laptop:
        1. Tạo `configs/step3_framework_pilot.yaml` kế thừa `configs/base.yaml` với tập dữ liệu rút gọn 7 ngày điển hình, chế độ lưu `config_snapshot.yaml` và cờ bật/tắt từng khối (`enable_hess`, `enable_qmorl`, `enable_norm_wrapper`).
        2. Chạy Phần A (`enable_hess=true`, `enable_qmorl=false`, dùng hành động thử nghiệm đơn giản): kiểm tra đầu ra trung gian giữa `hess_power_split.py` và `bess_degradation.py`, xuất biểu đồ công suất BESS vs. Siêu tụ vào `notebooks/supplementary/supp_03_exploratory_failed_runs.ipynb`.
        3. Sau khi Phần A hợp lý, chạy Phần B (bật đầy đủ `enable_qmorl=true`, 150 episodes, 1 seed) và vẽ biểu đồ theo dõi riêng biên độ 3 hàm mục tiêu f1 (chi phí USD), f2 (suy giảm BESS %), f3 (phát thải) cùng thời gian chạy mỗi episode.
        4. Phân tích kết quả Phần B và chỉ rõ bất cập của Framework (nếu có).
        ```
        
    - *Tình huống hiệu chỉnh thực tế:* Khi biểu đồ Phần B chỉ ra $f_1$ (USD) lớn gấp hàng trăm lần $f_2$ (%) khiến Framework bỏ qua việc bảo vệ pin, bạn gửi tiếp prompt hiệu chỉnh:
        
        ```
        Kết quả Phần B cho thấy f1 đang lấn át f2. Hãy bổ sung module `src/envs/wrappers/utopia_nadir_norm.py` chuẩn hóa động 3 mục tiêu về [0, 1], bật cờ `enable_norm_wrapper=true` trong `configs/step3_framework_pilot.yaml` (đổi `run_id: pilot_v2_norm`), chạy lại Phần B để đối chiếu trên `supp_03_exploratory_failed_runs.ipynb`. Đồng thời cập nhật cơ chế chuẩn hóa này vào `docs/formulation_and_rules.md` và bổ sung ý thảo luận tương ứng vào Tiểu mục 4.1 trong `docs/idea.md`.
        ```
        
- **🔍 Kiểm tra nhanh (HITL Checkpoint #3):** Xem biểu đồ đối chiếu `pilot_v1` vs. `pilot_v2` trong `supp_03_exploratory_failed_runs.ipynb`. Chỉ chuyển sang Bước 4 khi: (1) từng phần của Framework cho đầu ra trung gian đúng bản chất kỹ thuật, (2) luồng khép kín chạy ổn định và cân bằng giữa các mục tiêu, (3) ước tính thời gian chạy mở rộng trên Server là khả thi.

### Bước 4 - Antigravity IDE, App và CLI: Vừa chạy thực nghiệm, vừa biên soạn dần bản Draft và Hình ảnh cho từng tiểu mục trong `main_results_discussion.ipynb`

- **Liên kết quy trình:**
    - *Đầu vào (từ Bước 3):* Các module lõi trong `src/` tạo thành khung Framework phiên bản cơ sở (`v1.0`) đã kiểm chứng tính logic, `configs/base.yaml`, cùng danh sách *Research Gaps*, *Mục tiêu nghiên cứu* và *Dàn ý sơ bộ Results & Discussion* trong `docs/idea.md`.
    - *Đầu ra bàn giao (sang Bước 5):* Một file `notebooks/main_results_discussion.ipynb` đã có đầy đủ **4 khối nội dung draft kèm bảng số liệu và biểu đồ** cho tất cả các tiểu mục, dữ liệu `.parquet` tương ứng trong `results/processed_metrics/sec_*`, và mã nguồn Framework đã được cải tiến thực tế (`v_final`).
- **A. Cấu trúc 4 khối nội dung chuẩn tạp chí Q1 cần hình thành trong `main_results_discussion.ipynb`**
    
    Trước khi chạy, khung mục lục của `notebooks/main_results_discussion.ipynb` được chia sẵn thành 4 khối logic (bám sát yêu cầu của các tạp chí Q1 như *Applied Energy*, *IEEE Transactions*):
    
    1. **Khối 4.1 — Mô tả & Phân tích dữ liệu đầu vào và Thiết lập kịch bản (*Case Study & Input Data Characterization*):** Trình bày đặc trưng thống kê, tính biến động, phân phối dữ liệu đầu vào, bảng thông số hệ thống và danh sách các phương pháp/kịch bản đối sánh.
    2. **Khối 4.2 — Trình bày & Phân tích các kết quả chính bám theo Outline và Framework (*Core Performance & Mechanism Analysis*):** Mỗi đóng góp hoặc khối chức năng chính của Framework tương ứng 1 tiểu mục (so sánh hiệu năng tổng thể → mổ xẻ cơ chế vận hành bên trong của từng thành phần → đối sánh với baselines).
    3. **Khối 4.3 — Kiểm định độ bền vững, độ nhạy & cắt bỏ thành phần (*Ablation, Sensitivity & Robustness Analysis*):** Đánh giá tác động của từng thành phần trong Framework, độ nhạy theo siêu tham số và độ ổn định khi điều kiện đầu vào biến động bất định.
    4. **Khối 4.4 — Đánh giá tổng hợp theo Mục tiêu – Research Gaps, Hàm ý thực tiễn & Giới hạn (*Synthesis Discussion, Practical Implications & Limitations*):** Tổng kết toàn bộ các phát hiện chính, ánh xạ trực tiếp xem mỗi phát hiện đã giải quyết *Research Gap* nào và đạt *Mục tiêu* nào, đối chiếu xu hướng với các nghiên cứu trước, nêu rõ hàm ý áp dụng thực tế và giới hạn kỹ thuật.
- **B. Hướng dẫn thực hiện từng bước cụ thể (4 chặng cầm tay chỉ việc)**
    1. **Chặng 4.0 — Khởi tạo bộ khung thực thi & khung Notebook chính (Chỉ làm 1 lần duy nhất trước khi bắt đầu):**
    Từ các module lõi `src/` đã ổn định ở Bước 3, yêu cầu Agent trong **Antigravity IDE** tạo mới sẵn 5 file khung dùng chung cho toàn bộ Bước 4:
        - `scripts/run_experiment.py`: Script nhận `-config <file_yaml>`, chạy tự động ma trận kịch bản/phương pháp/lần lặp từ `src/`, lưu kết quả thô/checkpoint và hỗ trợ chạy tiếp (`-resume`).
        - `scripts/extract_metrics.py`: Script đọc kết quả chạy thô, gọi `src/evaluation/` tính các chỉ số định lượng, gắn nhãn `framework_version` và xuất bảng gọn nhẹ `.parquet`/`.csv` vào `results/processed_metrics/sec_<k>/`.
        - `src/visualization/main_paper_plots.py` và `src/visualization/supp_plots.py`: Hai file rỗng có sẵn cấu hình định dạng hình chuẩn tạp chí Q1 (font chữ, cỡ chữ, bảng màu, hàm lưu đồng thời `.pdf` và `.png` 300 DPI) — sẽ bổ sung dần từng hàm vẽ khi làm tới từng tiểu mục.
        - `notebooks/main_results_discussion.ipynb`: Tạo sẵn khung tiêu đề 4 khối (4.1 → 4.4) theo đúng `docs/idea.md`, cell đầu tiên nạp `%autoreload 2` và đường dẫn thư mục.
    2. **Chặng 4.1 — Làm ngay Khối 4.1 (*Mô tả & Phân tích dữ liệu Input*):**
        - Thực hiện đầu tiên ngay trên Laptop vì dữ liệu đầu vào ít thay đổi và là nền tảng giải thích cho mọi tiểu mục sau.
        - Bổ sung hàm vẽ đặc trưng dữ liệu đầu vào (ví dụ: đồ thị chuỗi thời gian ngày điển hình, phân phối xác suất, bảng tóm tắt thống kê min/max/mean/std và bảng thông số hệ thống) vào `src/visualization/main_paper_plots.py`.
        - Đưa vào Khối 4.1 của `main_results_discussion.ipynb` gồm: **1 Code Block ($\le 10$ dòng)** gọi hàm hiển thị bảng/hình dữ liệu đầu vào + **1 Markdown Draft Block** mô tả đặc điểm nổi bật của dữ liệu và giải thích *vì sao bộ dữ liệu/case study này tạo ra thách thức đủ khó để kiểm chứng Framework*.
    3. **Chặng 4.2 — Vòng lặp "Vừa chạy – Vừa vẽ – Vừa draft – Vừa cải tiến" cho từng Tiểu mục thuộc Khối 4.2 & Khối 4.3:**
    Thực hiện tuần tự từng tiểu mục ($k = 1, 2, \dots, N$) thay vì chạy 1 lèo hết tất cả:
        - **Thao tác (i) — Cấu hình & Chạy thực nghiệm Tiểu mục $k$:**
        Tạo file cấu hình riêng `configs/exp_sections/sec_<k>_<ten>.yaml` (kế thừa `configs/base.yaml`, ghi rõ `framework_version`, kịch bản, phương pháp đối sánh, số lần lặp). Chạy `scripts/run_experiment.py` và `scripts/extract_metrics.py` trên Laptop (nếu nhẹ) hoặc trên Server GPU/CPU qua `tmux` + **Antigravity CLI** (nếu nặng), rồi kéo thư mục `results/processed_metrics/sec_<k>/` về Laptop.
        - **Thao tác (ii) — Sàng lọc & Bổ sung hàm vẽ cho Tiểu mục $k$:**
        Nếu Tiểu mục $k$ có nhiều biến thể/siêu tham số, vẽ khảo sát trước ở `notebooks/supplementary/supp_<k>_*.ipynb` (thêm hàm vào `supp_plots.py`) để chọn kịch bản/biểu đồ đắt giá nhất. Sau đó **bổ sung hàm vẽ chuẩn của Tiểu mục $k$** vào `src/visualization/main_paper_plots.py`.
        - **Thao tác (iii) — Biên soạn bản Draft Tiểu mục $k$ ngay trong `main_results_discussion.ipynb`:**
        Thêm vào đúng vị trí Tiểu mục $k$ cặp đôi **1 Code Block ($\le 10$ dòng)** hiển thị bảng/hình + **1 Markdown Draft Block viết theo Khung 5 phần chuẩn Q1**:
            1. *Mục tiêu & Research Gap đang kiểm chứng:* Nêu ngắn gọn tiểu mục này nhằm trả lời câu hỏi/mục tiêu nào.
            2. *Trình bày kết quả định lượng nổi bật:* Nêu xu hướng chính kèm con số cụ thể (trung bình $\pm$ độ lệch chuẩn, % cải thiện) lấy trực tiếp từ bảng/hình phía trên.
            3. *Nhận định & Giải thích cơ chế vật lý/toán học:* Giải thích **tại sao** lại xảy ra xu hướng đó (liên kết ngược với đặc trưng dữ liệu Input ở Khối 4.1 và cấu tạo các khối trong Framework).
            4. *So sánh & Đánh giá phát hiện:* Đánh giá ưu/nhược điểm so với các phương pháp đối sánh và ý nghĩa thực tiễn.
            5. *Kết luận tiểu mục & Phán quyết cải tiến:* Chốt lại phát hiện cốt lõi; ghi rõ trạng thái **[ĐẠT — chuyển sang tiểu mục tiếp theo]** hoặc **[CẦN CẢI TIẾN FRAMEWORK — ghi rõ điểm yếu cần sửa]**.
        - **Thao tác (iv) — Vòng lặp cải tiến Framework (khi trạng thái là CẦN CẢI TIẾN):**
        Nâng cấp trực tiếp khối thuật toán/ràng buộc trong `src/`, **tăng số phiên bản** (`framework_version: v1.0 → v2.0`), đồng bộ thay đổi vào `docs/formulation_and_rules.md`, rồi chạy lặp lại từ Thao tác (i) cho Tiểu mục $k$ đến khi bản draft và hình vẽ đạt chuẩn Q1.
    4. **Chặng 4.3 — Biên soạn Khối 4.4 (*Thảo luận tổng hợp & Đánh giá giải quyết Research Gaps*):**
    Sau khi toàn bộ tiểu mục của Khối 4.2 và 4.3 đã có hình vẽ và bản draft:
        - Thêm cụm Markdown tổng hợp vào cuối `main_results_discussion.ipynb` gồm 3 nội dung bắt buộc cho tạp chí Q1:
            1. **Bảng ma trận kiểm chứng (Research Gap ↔ Mục tiêu nghiên cứu ↔ Phát hiện & Bằng chứng Hình/Bảng ↔ Mức độ giải quyết):** Chứng minh không bỏ sót bất kỳ mục tiêu nào đề ra ở Mục 1.
            2. **Hàm ý kỹ thuật/thực tiễn (*Practical & Operational Implications*):** Kết quả mang lại giá trị gì cho người vận hành/thiết kế hệ thống thực tế?
            3. **Giới hạn nghiên cứu (*Limitations & Trade-offs*):** Thẳng thắn chỉ ra các đánh đổi (như chi phí tính toán, giả định mô hình) để tăng tính khách quan học thuật trước Reviewer Q1.
- **C. Hướng dẫn tạo nội dung các file sinh ra ở Bước 4**
    - **`scripts/run_experiment.py`** *(tạo ở Chặng 4.0)*: Đọc `-config`, chạy vòng lặp toàn bộ phương pháp/kịch bản/seeds, lưu checkpoint/raw outputs và tự bắt lỗi bộ nhớ/NaN.
    - **`scripts/extract_metrics.py`** *(tạo ở Chặng 4.0)*: Tính toán chỉ số định lượng bằng `src/evaluation/`, bắt buộc gắn cột `framework_version`, lưu thành bảng phẳng `.parquet` tại `results/processed_metrics/sec_<k>/` kèm tóm tắt `run_summary.md`.
    - **`configs/exp_sections/sec_<k>_<ten>.yaml`** *(tạo dần ở từng tiểu mục $k$)*: File ngắn 20–35 dòng kế thừa `../base.yaml`, khai báo `section_id`, `framework_version`, `output_dir`, danh sách baselines và tham số riêng của tiểu mục đó.
    - **`src/visualization/main_paper_plots.py` & `supp_plots.py`** *(khởi tạo ở Chặng 4.0, bổ sung hàm ở Chặng 4.1–4.2)*: Mỗi hàm chỉ làm nhiệm vụ vẽ 1 hình hoặc xuất 1 bảng định dạng sạch từ file `.parquet` tương ứng.
    - **`notebooks/main_results_discussion.ipynb`** *(khởi tạo ở Chặng 4.0, lấp đầy qua Chặng 4.1 → 4.3)*: Nơi lưu toàn bộ hình ảnh, bảng biểu và bản Draft 5 phần của *Results & Discussion*, làm nguyên liệu trực tiếp cho Bước 5 và Bước 6.
- **D. Ví dụ áp dụng chi tiết (MORL Microgrid - Classic RL & Quantum RL) kết hợp trọn bộ Prompt**
    
    Giả sử mục *Results & Discussion* của bài báo dự kiến gồm 5 tiểu mục tương ứng 4 khối:
    
    - **4.1 (Khối 1):** *Case Study & Input Data Analysis* (dữ liệu phụ tải, bức xạ PV có dao động mây che, điện gió, biểu giá điện theo giờ TOU, thông số BESS/HESS).
    - **4.2 (Khối 2):** *Pareto Front & Multi-Objective Performance* (so sánh Q-MORL vs. MO-PPO, Envelope-MORL).
    - **4.3 (Khối 2):** *24h HESS Power-Split & BESS Degradation Mechanism* (mổ xẻ cơ chế siêu tụ bảo vệ pin BESS).
    - **4.4 (Khối 3):** *VQC Depth Ablation, Parameter Efficiency & Uncertainty Robustness* (độ sâu mạch $L \in \{2,4,6\}$, hiệu quả tham số & biến động phụ tải/PV $\pm 20\%$).
    - **4.5 (Khối 4):** *Synthesis Discussion: Linking Findings to Research Gaps, Practical Implications & Limitations*.
    
    **1. Prompt Chặng 4.0 — Khởi tạo bộ script chạy và khung `main_results_discussion.ipynb` (làm 1 lần):**
    
    ```
    Dựa trên các module đã kiểm chứng ở Bước 3 trong `src/`, hãy khởi tạo bộ khung chuẩn bị cho Bước 4:
    1. Tạo `scripts/run_training_batch.py` (vai trò `run_experiment.py`) đọc `--config`, chạy tuần tự các thuật toán và random seeds, lưu checkpoint và hỗ trợ `--resume`.
    2. Tạo `scripts/evaluate_checkpoints.py` (vai trò `extract_metrics.py`) tính Hypervolume, Expected Utility, Sparsity, chỉ số lão hóa BESS và lịch trình 24h, gắn cột `framework_version` rồi xuất `.parquet` vào thư mục đích của config.
    3. Tạo file khung `src/visualization/main_paper_plots.py` và `src/visualization/supp_plots.py` (cài sẵn style chuẩn tạp chí Applied Energy: font Times/Arial rõ nét, bảng màu chuẩn, tự xuất `.pdf` và `.png` 300 DPI).
    4. Tạo `notebooks/main_results_discussion.ipynb` với cell đầu bật `%autoreload 2` và dựng sẵn khung 5 tiểu mục (4.1 đến 4.5) bám sát `docs/idea.md`.
    ```
    
    **2. Prompt Chặng 4.1 — Hoàn thiện ngay Tiểu mục 4.1 (*Phân tích dữ liệu Input & Case Study*):**
    
    ```
    Hãy triển khai Tiểu mục 4.1 (Case Study & Input Data Analysis) từ dữ liệu trong `data/processed/` và thông số trong `configs/base.yaml`:
    1. Bổ sung vào `src/visualization/main_paper_plots.py` hai hàm: `render_system_params_table()` (bảng thông số kỹ thuật BESS, siêu tụ HESS, công suất PV/Wind, biểu giá TOU) và `plot_input_profiles_and_variability()` (đồ thị biên dạng 24h theo mùa và biểu đồ độ biến động bức xạ PV theo phút/giờ do mây che).
    2. Điền vào Tiểu mục 4.1 của `notebooks/main_results_discussion.ipynb` 1 Code Block (≤ 10 dòng) gọi 2 hàm trên và 1 Markdown Draft Block phân tích:
       - Các đặc trưng thống kê chính (đỉnh/đáy phụ tải, biên độ dao động PV, chênh lệch giá điện giờ cao điểm/thấp điểm).
       - Chỉ rõ chính sự dao động tần số cao của PV và chênh lệch giá điện này tạo ra xung đột trực tiếp giữa 3 mục tiêu (chi phí – lão hóa pin – phát thải), làm nền tảng chứng minh sự cần thiết của Framework HESS + MORL ở các tiểu mục sau.
    ```
    
    **3. Prompt Chặng 4.2 — Vòng lặp cho Tiểu mục 4.2 (*Mặt Pareto*) & Tình huống cải tiến Framework:**
    
    - *Tạo config & chạy thực nghiệm Tiểu mục 4.2:(Đẩy code lên Server chạy trong `tmux` qua Antigravity CLI, sau đó `rsync` `results/processed_metrics/sec_2/` về Laptop).*
        
        ```
        Tạo `configs/exp_sections/sec_2_pareto.yaml` kế thừa `configs/base.yaml`, ghi `framework_version: "v1.0"`, cấu hình dữ liệu đầy đủ, 5 seeds × 10 vector trọng số ω cho Q-MORL, MO-PPO và Envelope-MORL, lưu kết quả vào `results/processed_metrics/sec_2/`.
        ```
        
    - *Vẽ hình & Draft thảo luận 5 phần cho Tiểu mục 4.2:*
        
        ```
        Đọc `results/processed_metrics/sec_2/`, hãy:
        1. Bổ sung hàm `plot_3d_pareto_front()` và `render_pareto_metrics_table()` vào `src/visualization/main_paper_plots.py`.
        2. Điền vào Tiểu mục 4.2 của `notebooks/main_results_discussion.ipynb` 1 Code Block (≤ 10 dòng) và 1 Markdown Draft Block theo Khung 5 phần chuẩn Q1:
           (1) Mục tiêu/Gap đang kiểm chứng;
           (2) Kết quả định lượng (Hypervolume, Expected Utility, Sparsity dạng mean ± std và % cải thiện);
           (3) Giải thích cơ chế toán/lượng tử (tại sao VQC + chuẩn hóa Utopia–Nadir đạt phân bố nghiệm tốt hơn);
           (4) So sánh ưu/nhược điểm với MO-PPO & Envelope-MORL;
           (5) Kết luận tiểu mục & chỉ rõ nếu còn vùng trọng số nào Q-MORL yếu để tôi quyết định có cải tiến Framework không.
        ```
        
    - *Tình huống cải tiến thực tế ngay trong vòng lặp:* Khi đọc bản Draft Tiểu mục 4.2 thấy Sparsity của Q-MORL còn kém ở vùng biên trọng số ưu tiên bảo vệ pin ($\omega_2 > 0.7$), bạn gửi Prompt cải tiến trước khi sang Tiểu mục 4.3:*(Sau khi Tiểu mục 4.2 đạt trạng thái `[ĐẠT]`, tiếp tục lặp y hệt cho Tiểu mục 4.3 — HESS 24h móc nối ngược với dao động PV ở Tiểu mục 4.1, và Tiểu mục 4.4 — Ablation $L \in \{2,4,6\}$ & Robustness).*
        
        ```
        Bản draft Tiểu mục 4.2 chỉ ra Sparsity của Q-MORL giảm mạnh khi ω2 > 0.7. Hãy nâng cấp cơ chế mã hóa góc trọng số phi tuyến trong `src/agents/quantum_morl/vqc_policy.py`, cập nhật công thức vào `docs/formulation_and_rules.md`, nâng `framework_version` lên `"v2.0"` trong `configs/exp_sections/sec_2_pareto.yaml`, chạy lại và cập nhật hình + bản draft Tiểu mục 4.2.
        ```
        
    
    **4. Prompt Chặng 4.3 — Hoàn thiện Tiểu mục 4.5 (*Thảo luận tổng hợp Khối 4*):**
    
    ```
    Dựa trên toàn bộ bảng, hình và bản draft của các Tiểu mục 4.1 đến 4.4 trong `notebooks/main_results_discussion.ipynb`, kết hợp với `docs/idea.md`, hãy biên soạn Tiểu mục 4.5 (Synthesis Discussion) vào cuối Notebook gồm:
    1. Bảng ánh xạ 4 cột: [Research Gap từ Mục 1] | [Mục tiêu nghiên cứu tương ứng] | [Phát hiện & Bằng chứng định lượng từ Hình/Bảng 4.x] | [Kết luận mức độ giải quyết].
    2. Phân tích hàm ý vận hành thực tế (Practical Implications) cho hệ thống Microgrid thực khi triển khai HESS kết hợp Q-MORL.
    3. Thảo luận thẳng thắn 2–3 giới hạn kỹ thuật (Limitations: chi phí mô phỏng lượng tử, độ nhạy theo mô hình lão hóa pin, điều kiện phần cứng NISQ) để đảm bảo tính khách quan theo chuẩn tạp chí Applied Energy.
    ```
    
- **🔍 Điểm kiểm tra chất lượng — HITL Checkpoint #4 (Kiểm soát xuyên suốt Bước 4):**
    - Sau mỗi tiểu mục trong `main_results_discussion.ipynb`, tự kiểm tra 3 câu hỏi trước khi làm tiếp tiểu mục kế tiếp:
        1. Hình/bảng hiển thị ngay trên Notebook đã trực quan, đủ đơn vị và thuyết phục chưa?
        2. Bản Draft 5 phần đã giải thích được **bản chất cơ chế** (móc nối với dữ liệu Input ở 4.1) thay vì chỉ đọc lại số liệu trên đồ thị chưa?
        3. Có cần cải tiến Framework ngay tại đây (và nâng `framework_version`) trước khi chuyển sang tiểu mục kế tiếp không?

*(Sau khi cả 4 khối 4.1 → 4.4 trong `main_results_discussion.ipynb` đều đã có hình ảnh và bản draft hoàn chỉnh, bạn chuyển sang **Bước 5** để kiểm toán tính đồng bộ về một phiên bản `v_final` duy nhất và tự phản biện toàn diện theo tiêu chuẩn tạp chí Q1 mục tiêu.)*

### Bước 5 - Antigravity CLI, App và IDE: Kiểm tra tính đồng bộ toàn bộ kết quả và Đánh giá chất lượng đạt chuẩn tạp chí Q1 mục tiêu

- **Liên kết quy trình:**
    - *Đầu vào (từ Bước 4):* Toàn bộ các file `configs/exp_sections/sec_*.yaml`, dữ liệu `results/processed_metrics/sec_*`, các Notebook phụ và bản draft đủ tất cả tiểu mục trong `notebooks/main_results_discussion.ipynb`.
    - *Đầu ra bàn giao (sang Bước 6):* Bộ kết quả và bản draft *Results & Discussion* **đã được đồng bộ hóa 100% theo phiên bản Framework cuối (`v_final`)** và **vượt qua vòng kiểm định chất lượng theo tiêu chuẩn tạp chí Q1 mục tiêu** (không còn thiếu bằng chứng hay mâu thuẫn số liệu).
- **Mô tả tổng quát:**
Bước 5 đóng vai trò **cổng kiểm soát kép (Consistency Gate + Q1 Quality Gate)** sau khi đã hoàn thiện draft ở Bước 4:
    1. **Kiểm tra & Đảm bảo tính đồng bộ của toàn bộ kết quả đạt được:**
        - **Đồng bộ phiên bản Framework:** Rà soát thẻ `framework_version` trên toàn bộ `results/processed_metrics/sec_1 .. sec_N`. Nếu trong Bước 4 bạn có nâng cấp lõi Framework ở các tiểu mục sau (ví dụ từ `v1.0` lên `v2.1`), tạo `configs/step5_final_sync.yaml` và chạy tái lập tự động riêng các tiểu mục cũ bằng đúng `v_final` để **mọi bảng biểu, đường cong trong bài báo đều xuất phát từ cùng một phiên bản code duy nhất**.
        - **Đồng bộ số liệu – ký hiệu – đơn vị:** Chạy `Run All Cells` trên toàn bộ `notebooks/supplementary/` và `notebooks/main_results_discussion.ipynb`; đối chiếu kiểm tra chéo để đảm bảo cùng một đại lượng/kịch bản xuất hiện ở nhiều bảng/hình khác nhau phải có số liệu, ký hiệu và đơn vị đo khớp tuyệt đối 100%.
    2. **Đánh giá lại tổng thể chất lượng khoa học theo tiêu chuẩn tạp chí Q1 mục tiêu:**
        - Yêu cầu Agent đóng vai **Reviewer khó tính của tạp chí Q1 mục tiêu** (căn cứ trực tiếp vào *Scope & Aim*, *Research Gaps* và *Mục tiêu cụ thể* trong `docs/idea.md`) để chấm và phản biện toàn bộ kết quả + bản draft trong `main_results_discussion.ipynb` theo 5 tiêu chí Q1:
            1. *Mức độ trả lời Research Gaps:* Mỗi Research Gap đặt ra ở Mục 1 đã có bằng chứng định lượng rõ ràng trả lời chưa?
            2. *Độ tin cậy thống kê & đối sánh công bằng:* Đã đủ số lần lặp/kiểm định thống kê, so sánh có công bằng với các baseline mạnh và mới không?
            3. *Chiều sâu giải thích cơ chế:* Thảo luận đã giải thích được **tại sao** phương pháp đề xuất vượt trội (cơ chế vật lý/toán học) và nêu thẳng **giới hạn (limitations)** chưa?
            4. *Tính đầy đủ của bằng chứng phụ trợ:* Đã đủ phân tích độ nhạy (sensitivity) và khảo sát cắt bỏ thành phần (ablation) để chặn trước câu hỏi bắt bẻ của Reviewer chưa?
            5. *Cấu trúc mạch truyện (Storyline):* Trình tự giữa các tiểu mục có liên kết logic, không trùng lặp hình/bảng hay thiếu hụt mắt xích nào không?
        - **Cơ chế bổ khuyết (nếu chưa đạt chuẩn Q1):** Nếu vòng tự kiểm định phát hiện thiếu một kịch bản kiểm chứng quan trọng (ví dụ thiếu phân tích độ nhạy giá điện hoặc thiếu kiểm định ý nghĩa thống kê), quay lại bổ sung đúng 1 kịch bản đó bằng `v_final`, cập nhật vào Notebook chính hoặc Phụ lục (`notebooks/supplementary/`), đồng thời chốt danh mục hình/bảng Chính vs. Phụ lục trong `docs/idea.md`.
- **Hướng dẫn tạo nội dung các file sinh ra ở Bước 5:**
    - **`configs/step5_final_sync.yaml`** *(chỉ tạo khi có tiểu mục lệch `framework_version`)*: Liệt kê các tiểu mục cần chạy tái lập theo `v_final` bằng đúng `scripts/run_experiment.py` và `scripts/extract_metrics.py`.
    - **`results/final_version_audit.md`**: Bảng kiểm toán tự động liệt kê từng tiểu mục (`sec_1 .. sec_N`), `framework_version`, mã Git commit, số seeds, và kết quả kiểm tra khớp chéo số liệu giữa các bảng/hình.
    - **`docs/q1_quality_review.md`**: Báo cáo đánh giá chất lượng theo 5 tiêu chí Q1 (so với *Scope & Aim* tạp chí mục tiêu), liệt kê các điểm mạnh, điểm yếu dễ bị Reviewer bắt bẻ, hành động bổ sung đã thực hiện, và bảng phân loại cuối cùng *Hình/Bảng đưa vào Bài báo chính* vs. *Hình/Bảng đưa vào Phụ lục (Appendix)*.
- **Ví dụ áp dụng (MORL Microgrid - Classic RL & Quantum RL) kết hợp Prompt:**
    - *Bối cảnh:* Sau Bước 4, bạn đã có đủ 4 cụm draft trong `main_results_discussion.ipynb`, nhưng Tiểu mục 4.1–4.2 chạy ở `v2.0` trong khi Tiểu mục 4.3–4.4 chạy ở `v2.1`. Bạn cần đồng bộ toàn bộ về `v2.1` và kiểm định chất lượng theo chuẩn tạp chí *Applied Energy*.
    - *Prompt 5A — Kiểm tra & Đồng bộ toàn bộ kết quả về `v_final`:*
        
        ```
        Hãy thực hiện kiểm toán đồng bộ cho toàn bộ kết quả sau Bước 4:
        1. Quét thẻ `framework_version` trong tất cả `results/processed_metrics/sec_*`. Với các tiểu mục đang ở bản cũ hơn `v2.1`, tạo `configs/step5_final_sync.yaml` để chạy tái lập đồng bộ về đúng `v2.1`.
        2. Sau khi toàn bộ dữ liệu đã là `v2.1`, chạy `Run All Cells` cho `notebooks/main_results_discussion.ipynb` và `notebooks/supplementary/`, kiểm tra chéo số liệu giữa các bảng/hình và xuất báo cáo `results/final_version_audit.md`.
        ```
        
    - *Prompt 5B — Đánh giá chất lượng theo tiêu chuẩn tạp chí Q1 mục tiêu:*
        
        ```
        Hãy đóng vai Reviewer tạp chí Applied Energy, đọc `docs/idea.md` (Scope & Aim, Research Gaps, Mục tiêu), `docs/formulation_and_rules.md` và toàn bộ bảng/hình + bản draft trong `notebooks/main_results_discussion.ipynb` cùng `notebooks/supplementary/` để lập báo cáo `docs/q1_quality_review.md`:
        1. Kiểm tra xem từng Research Gap đã được chứng minh thuyết phục bằng số liệu chưa.
        2. Chỉ ra các lỗ hổng dễ bị Reviewer Q1 yêu cầu Major Revision (ví dụ: thiếu p-value kiểm định Wilcoxon giữa Q-MORL và MO-PPO, thiếu phân tích thời gian tính toán thực tế khi triển khai online, hoặc giải thích cơ chế còn nông).
        3. Đề xuất cụ thể các bổ sung cần thiết (nếu có) và lập bảng chốt rạch ròi các hình/bảng đưa vào bài báo chính vs. Phụ lục, đồng thời cập nhật đồng bộ vào `docs/idea.md`.
        ```
        
- **🔍 Điểm kiểm tra chất lượng — HITL Checkpoint #5 (Chốt kiểm định Q1 trước khi chuyển sang Bước 6):**
    
    Đọc `results/final_version_audit.md` và `docs/q1_quality_review.md`:
    
    - 100% tiểu mục đã chạy trên cùng một `framework_version` (`v_final`) và không có sai lệch số liệu chéo giữa các bảng/hình.
    - Các điểm yếu trọng yếu trong `q1_quality_review.md` đã được bổ sung số liệu hoặc giải thích thỏa đáng.
    - Đã chốt dứt điểm bộ hình/bảng của bài báo chính và bộ hình/bảng Phụ lục.

### Bước 6 - Antigravity IDE & `agent-research-aggregator`: Chuẩn hóa hồ sơ Results & Discussion, Duyệt trực quan trên Notion và Khóa đầu vào bàn giao cho `PaperOrchestra`

- **Liên kết quy trình:**
    - *Đầu vào (từ Bước 5):* Bộ dữ liệu `.parquet` đã đồng bộ 100% theo phiên bản `v_final`, báo cáo `results/final_version_audit.md`, `docs/q1_quality_review.md`, `notebooks/main_results_discussion.ipynb`, `notebooks/supplementary/`, `src/visualization/main_paper_plots.py`, `docs/idea.md` và `docs/formulation_and_rules.md`.
    - *Đầu ra bàn giao (Bộ Hồ sơ Đóng băng cho `Ar9av/PaperOrchestra` ở Mục 3):*
        1. `docs/idea.md` *(đã đồng bộ phạm vi & dàn ý cuối cùng)*
        2. `docs/formulation_and_rules.md` *(đã đồng bộ công thức `v_final` & Q1 Journal Rules)*
        3. `docs/experimental_log.md` *(hồ sơ số liệu & thảo luận chuẩn hóa bởi `agent-research-aggregator`)*
        4. `results/figures/` *(kho hình ảnh chuẩn xuất bản `.pdf`/`.svg` cho LaTeX và `.png` 300 DPI cho Notion)*
        5. `template/` *(template LaTeX của tạp chí Q1 mục tiêu)*
- **A. Mô tả tổng quát (4 chặng thực hiện tuần tự, rõ đầu vào – công cụ – đầu ra)**
    1. **Chặng 6.1 — Khóa số liệu cuối trên `main_results_discussion.ipynb` và Xuất kho hình chuẩn xuất bản (`results/figures/`):**
        - *Mục đích:* Đảm bảo 100% con số trong các đoạn Markdown Draft của Notebook chính khớp tuyệt đối với bảng/hình phiên bản `v_final` sau Bước 5 (không còn sót số liệu cũ từ `v1`/`v2`), đồng thời xuất toàn bộ hình vẽ theo đúng chuẩn quy ước tên file.
        - *Cách thực hiện (Antigravity IDE):*
            - Yêu cầu Agent chạy `Run All Cells` trên `notebooks/main_results_discussion.ipynb`, rà soát đối chiếu tự động từng con số trong mọi Markdown Draft Block với bảng output của Code Block ngay phía trên và cập nhật lại bất kỳ sai lệch nào.
            - Tinh chỉnh lần cuối thẩm mỹ đồ họa trong `src/visualization/main_paper_plots.py` (cỡ chữ, nhãn trục, đơn vị, chú thích, tỷ lệ khung hình 1 cột / 2 cột của tạp chí Q1) và xuất toàn bộ hình vào `results/figures/` với **quy ước đặt tên theo thứ tự** (`fig01_<ten>.pdf` & `.png`, `fig02_<ten>.pdf` & `.png`...).
        - *Đầu ra chặng 6.1:* `notebooks/main_results_discussion.ipynb` (đã khóa số liệu `v_final`) + kho ảnh `results/figures/fig01..fig0N.{pdf,png}`.
    2. **Chặng 6.2 — Kích hoạt skill `agent-research-aggregator` để đóng gói `docs/experimental_log.md` (và đồng bộ `docs/idea.md`):**
        - *Mục đích:* Chuyển đổi toàn bộ kết quả phân tán (file `.ipynb` nặng JSON/base64, bảng `.parquet`, cấu hình YAML, ảnh trong `results/figures/`) thành **1 file Markdown thuần túy, đầy đủ và chuẩn định dạng** mà các Agent của `PaperOrchestra` (`outline-agent`, `plotting-agent`, `section-writing-agent`) ở Mục 3–4 đọc vào là viết được ngay mà không bịa số liệu.
        - *Cách thực hiện (Antigravity IDE — gọi skill `agent-research-aggregator`):*
            - Yêu cầu Agent kích hoạt đúng skill `agent-research-aggregator`, đọc đồng loạt: `configs/base.yaml`, `configs/exp_sections/*.yaml`, `results/processed_metrics/sec_*`, `notebooks/main_results_discussion.ipynb`, `notebooks/supplementary/`, `results/figures/` và `docs/q1_quality_review.md`.
            - Skill tự động thực hiện 4 việc: (a) tóm tắt cấu hình thực nghiệm chính thức `v_final`, (b) xuất toàn bộ bảng số liệu định lượng tĩnh (mean $\pm$ std, % cải thiện, p-value), (c) lập bảng *Figure Registry* gắn đường dẫn file hình trong `results/figures/` với thông điệp khoa học, và (d) kết tinh toàn bộ nội dung thảo luận 4 khối (Input → Kết quả & Cơ chế → Ablation/Robustness → Tổng hợp đối chiếu Gap/Hàm ý/Giới hạn) vào **`docs/experimental_log.md`**.
            - Đồng thời kiểm tra và cập nhật lại **`docs/idea.md`** nếu Bước 4–5 có thay đổi nhỏ về tiêu đề tiểu mục hoặc phạm vi kết quả.
        - *Đầu ra chặng 6.2:* `docs/experimental_log.md` + `docs/idea.md` (đã đồng bộ).
    3. **Chặng 6.3 — Tạo bản xem trước trực quan (`02_results_discussion_draft.md`) và Đồng bộ lên Notion Review Studio:**
        - *Mục đích:* Chuyển hóa nội dung kỹ thuật từ `docs/experimental_log.md` sang định dạng đọc mượt mà như tài liệu Word (có bảng biểu và hình ảnh `.png` hiển thị ngay dưới từng tiểu mục) để bạn đọc duyệt thuận tiện trên Notion.
        - *Cách thực hiện (Antigravity IDE + Notion MCP):*
            - Yêu cầu Agent trích xuất phần nội dung *Results & Discussion* từ `docs/experimental_log.md` kết hợp ảnh `.png` trong `results/figures/` để xuất ra file cục bộ **`manuscript/notion_review/02_results_discussion_draft.md`** (lược bỏ các metadata kỹ thuật nội bộ chỉ dành cho AI).
            - Agent sử dụng **Notion MCP** đẩy toàn bộ nội dung file này (kèm đính kèm/chèn ảnh `.png`) lên một trang con mới mang tên **"[Tên bài báo] - Results & Discussion Review"** dưới trang quản lý dự án trên Notion.
            - *(Ghi chú tùy chọn: Nếu không cần lưu bản sao cục bộ trong thư mục `manuscript/notion_review/`, bạn có thể yêu cầu Agent đọc trực tiếp `docs/experimental_log.md` và đẩy thẳng lên trang con Notion).*
        - *Đầu ra chặng 6.3:* `manuscript/notion_review/02_results_discussion_draft.md` + Trang con hiển thị trực quan trên Notion.
    4. **Chặng 6.4 — Duyệt chất lượng trên Notion (Human-in-the-Loop) và Đồng bộ ngược về khóa Bộ hồ sơ `PaperOrchestra`:**
        - *Mục đích:* Hoàn tất vòng kiểm duyệt của tác giả chính trước khi bàn giao sang Mục 3; mọi chỉnh sửa trên Notion phải được kéo ngược về `docs/experimental_log.md` để `PaperOrchestra` nhận đúng bản cuối cùng bạn đã duyệt.
        - *Cách thực hiện:*
            - Bạn mở trang con **Results & Discussion Review** trên Notion, đọc mạch toàn văn kèm bảng/hình như trên Word. Nếu muốn chỉnh ý lập luận, sửa cách diễn giải cơ chế hoặc yêu cầu chỉnh một chi tiết trên hình, bạn **sửa trực tiếp câu chữ hoặc chèn ghi chú `[SỬA: ...]`** ngay trên trang Notion đó.
            - Quay lại Antigravity IDE, chạy 1 prompt ngắn để Agent đọc lại trang con Notion qua **Notion MCP**, cập nhật các thay đổi của bạn ngược vào **`docs/experimental_log.md`** (và sửa lại hình trong `src/visualization/main_paper_plots.py` nếu có yêu cầu `[SỬA HÌNH]`), sau đó chạy kiểm tra tính đầy đủ của **Bộ 5 thành phần hồ sơ bàn giao cho `PaperOrchestra`**.
        - *Đầu ra chặng 6.4:* Bộ hồ sơ bàn giao hoàn chỉnh, đã khóa phiên bản (`git commit -m "Freeze Step 6 handoff package for PaperOrchestra"`), sẵn sàng chuyển sang **Mục 3 (`outline-agent`)**.
- **B. Hướng dẫn cấu trúc nội dung chuẩn của các file sinh ra ở Bước 6**
    1. **Khung cấu trúc chuẩn của `docs/experimental_log.md`** *(đầu vào cốt lõi cho `PaperOrchestra`)*:
        
        ```markdown
        # Experimental Log — [Tên dự án] (Framework Version: v_final)
        
        ## 1. Final Experimental Setup
        - Dataset & Case Study specs (từ configs/base.yaml)
        - Methods & Baselines compared, number of seeds, hardware/runtime summary
        - Statistical tests used (e.g., Wilcoxon signed-rank test, significance level α = 0.05)
        
        ## 2. Verified Quantitative Tables (Nguồn sự thật để đổ vào bảng LaTeX booktabs)
        ### Table 1: System Parameters & Experimental Configuration
        | Parameter | Symbol | Value | Unit |
        ...
        ### Table 2: Main Performance Comparison (Mean ± Std across N seeds)
        | Method | Metric 1 | Metric 2 | Improvement (%) | p-value |
        ...
        
        ## 3. Figure Registry (Ánh xạ file hình sang nội dung khoa học)
        - `results/figures/fig01_input_profiles.pdf` (`.png`): [Tiểu mục 4.1] Mô tả trục, đơn vị, thông điệp chính...
        - `results/figures/fig02_pareto_front.pdf` (`.png`): [Tiểu mục 4.2] ...
        
        ## 4. Structured Results & Discussion Insights (Bám theo 4 khối chuẩn Q1)
        ### 4.1 Case Study & Input Data Characterization
        - [Các con số thống kê + nhận định thách thức của dữ liệu đầu vào]
        ### 4.2 Core Results & Mechanism Analysis
        - [Từng tiểu mục: Mục tiêu/Gap → Con số chính xác → Cơ chế vật lý/toán học → Đối sánh → Kết luận]
        ### 4.3 Ablation, Sensitivity & Robustness Analysis
        - [Các kết quả chính đưa vào bài + ghi chú phần nào đưa sang Supplementary Material]
        ### 4.4 Synthesis: Gap Resolution Matrix, Practical Implications & Limitations
        - [Bảng ánh xạ Research Gap ↔ Mục tiêu ↔ Bằng chứng Hình/Bảng ↔ Mức độ giải quyết]
        - [Hàm ý vận hành thực tế & Giới hạn kỹ thuật]
        ```
        
    2. **Khung cấu trúc của `manuscript/notion_review/02_results_discussion_draft.md`** *(bản đọc trên Notion)*:
        - Giữ lại đúng **Mục 4 (Structured Results & Discussion Insights)** của `experimental_log.md`, nhưng **chèn trực tiếp từng Bảng số liệu và Ảnh `.png` (từ `results/figures/`) ngay phía trên đoạn phân tích tương ứng** để khi hiển thị trên Notion bạn đọc liền mạch từ trên xuống dưới như một file Word.
- **C. Ví dụ áp dụng chi tiết (MORL Microgrid - Classic RL & Quantum RL) kết hợp trọn bộ Prompt theo từng chặng**
    
    *(Chia nhỏ thành 4 prompt ngắn rõ việc để Agent thực thi chính xác 100%, không bị quá tải hay bỏ sót bước)*
    
    - **Prompt 6.1 — Khóa số liệu trên Notebook chính & Xuất kho hình chuẩn xuất bản:**
        
        ```
        Hãy thực hiện Chặng 6.1 trên phiên bản Framework đã đồng bộ `v2.1`:
        1. Chạy `Run All Cells` cho `notebooks/main_results_discussion.ipynb`, sau đó tự động đối chiếu toàn bộ các con số (Hypervolume, Expected Utility, Sparsity, % giảm suy giảm pin BESS, p-value, số tham số VQC) trong tất cả các Markdown Draft Block với bảng output thực tế của Code Block ngay phía trên. Sửa lại ngay mọi con số chưa cập nhật theo `v2.1`.
        2. Rà soát `src/visualization/main_paper_plots.py` để đảm bảo đủ nhãn trục, đơn vị đo, cỡ chữ chuẩn Applied Energy và xuất toàn bộ hình chính vào `results/figures/` dưới cả 2 định dạng `.pdf` và `.png` (300 DPI) theo quy ước: `fig01_input_profiles`, `fig02_pareto_front`, `fig03_hess_dispatch_24h`, `fig04_vqc_ablation_params`, `fig05_uncertainty_robustness`.
        ```
        
    - **Prompt 6.2 — Kích hoạt skill `agent-research-aggregator` đóng gói `docs/experimental_log.md`:**
        
        ```
        Hãy kích hoạt skill `agent-research-aggregator` của PaperOrchestra để thực hiện Chặng 6.2:
        1. Đọc toàn bộ nguồn dữ liệu đã khóa: `configs/base.yaml`, `configs/exp_sections/*.yaml`, `results/processed_metrics/sec_*`, `results/final_version_audit.md`, `docs/q1_quality_review.md`, `notebooks/main_results_discussion.ipynb`, `notebooks/supplementary/` và danh sách ảnh trong `results/figures/`.
        2. Xuất file chuẩn `docs/experimental_log.md` gồm đầy đủ 4 phần: (1) Final Experimental Setup (`v2.1`), (2) Verified Quantitative Tables (đầy đủ mean ± std, % cải thiện, p-value), (3) Figure Registry ánh xạ chính xác từng file `results/figures/fig01..fig05`, và (4) toàn bộ nội dung phân tích của 5 tiểu mục Results & Discussion (từ 4.1 Input Data đến 4.5 Synthesis Discussion & Gap Matrix).
        3. Kiểm tra và cập nhật đồng bộ lại `docs/idea.md` nếu có thay đổi về tên tiểu mục hoặc phạm vi kết quả so với ban đầu.
        ```
        
    - **Prompt 6.3 — Tạo bản xem trước trực quan và đẩy lên Notion Review Studio:**
        
        ```
        Hãy thực hiện Chặng 6.3:
        1. Từ `docs/experimental_log.md` và các ảnh `.png` trong `results/figures/`, tạo file `manuscript/notion_review/02_results_discussion_draft.md` được trình bày sạch sẽ như bản thảo bài báo (đặt mỗi bảng số liệu và hình `.png` ngay trên đoạn thảo luận tương ứng, lược bỏ metadata kỹ thuật nội bộ).
        2. Dùng Notion MCP tạo (hoặc cập nhật) trang con "[MORL Microgrid] - Results & Discussion Review" trong trang dự án Notion của tôi, đồng bộ toàn bộ nội dung và hình ảnh `.png` lên đó để tôi đọc duyệt trực quan.
        ```
        
    - **Prompt 6.4 — Kéo chỉnh sửa của bạn từ Notion về & Kiểm tra khóa Bộ hồ sơ bàn giao `PaperOrchestra`:***(Chạy sau khi bạn đã đọc duyệt và sửa/ghi chú `[SỬA: ...]` trực tiếp trên trang con Notion)*
        
        ```
        Tôi đã duyệt và chỉnh sửa trực tiếp trên trang con Notion "[MORL Microgrid] - Results & Discussion Review". Hãy thực hiện Chặng 6.4:
        1. Dùng Notion MCP đọc lại nội dung và mọi ghi chú `[SỬA: ...]` trên trang Notion đó, cập nhật đồng bộ ngược về `docs/experimental_log.md` (và sửa lại hình trong `src/visualization/main_paper_plots.py` nếu có yêu cầu chỉnh hình).
        2. Chạy kiểm tra checklist Bộ 5 thành phần bàn giao cho PaperOrchestra (`docs/idea.md`, `docs/formulation_and_rules.md`, `docs/experimental_log.md`, `results/figures/fig01..fig05`, `template/`): xác nhận không thiếu file nào, không có đường dẫn hình bị hỏng và các con số giữa bảng – văn bản khớp 100%.
        ```
        
- **D. 🔍 Điểm kiểm tra chất lượng — HITL Checkpoint #6 (Xác nhận đủ điều kiện chuyển sang Mục 3: `outline-agent`)**
    
    Chỉ chính thức đóng Mục 2 và chuyển sang Mục 3 khi bạn kiểm tra đạt đủ 4 tiêu chí sau:
    
    - **Trên trang con Notion Review:** Mạch câu chuyện từ Tiểu mục 4.1 (*Input Data*) đến Tiểu mục cuối (*Synthesis Discussion*) trôi chảy, hình ảnh sắc nét, mọi nhận định cơ chế vật lý/toán học đều sắc bén và khớp với đồ thị ngay phía trên.
    - **Trong `docs/experimental_log.md`:** Có đủ bảng số liệu định lượng chính xác, *Figure Registry* khớp tên file trong `results/figures/`, và đã kéo đủ mọi chỉnh sửa bạn vừa làm trên Notion.
    - **Trong `docs/idea.md` & `docs/formulation_and_rules.md`:** Đã phản ánh đúng phiên bản Framework cuối (`v_final`) và quy chuẩn tạp chí Q1 (`Q1 Journal Rules`).
    - **Trong `template/`:** Đã có sẵn bộ file LaTeX chuẩn của tạp chí Q1 mục tiêu (ví dụ `elsarticle.cls`, `.bst` của *Applied Energy*).