# Search Log — SLR: LLM-based Java Unit Test Generation

## 0. Thông tin chung

- **RQ:** Trên 100 bài toán Java thuộc IBM CodeNet, test JUnit 5 do ChatGPT và Claude sinh bằng prompt hai bước (kịch bản rồi mã) có tỷ lệ biên dịch và chạy được cao hơn prompt một bước trực tiếp không?
- **PICO:** P = Sinh test JUnit 5 cho 100 lời giải Java chọn ngẫu nhiên (seed cố định) từ tập con Java của IBM CodeNet, theo cách TestForge dùng CodeNet (Java
11 | I = ChatGPT và Claude, prompt hai bước: bước 1 mô tả kịch bản kiểm thử, bước 2 sinh mã JUnit 5 từ kịch bản; temperature 0 | C = Cùng hai mô hình với prompt một bước trực tiếp (prompt A) trên cùng 100 bài | O = Tỷ lệ test biên dịch và chạy được (không lỗi biên dịch, không lỗi chạy ngoài assertion fail); ngưỡng chênh lệch xác định bằng mini-pilot 5-10 bài
- **Tiêu chí (theo mã dùng trong `v1_reason`/`v2_reason`):**
  - IC-P: Automatic generate executable unit tests (test methods or test classes) for Java source code (a program, function, or class). Any dataset and any JUnit version are acceptable. — IC-I: Uses a pre-trained generative LLM (e.g., GPT-3.5/4, Claude, Gemini, Llama/Code Llama, StarCoder, DeepSeek-Coder, Codex) to generate the unit tests, and reports the prompt design (a template or example in the paper, appendix, or replication package), identifying it as single-step, multi-step, or using an intermediate artifact (test scenario, test plan, chain-of-thought, test description) — IC-L: Paper is written in English — IC-Y: tối thiểu 2022
  - EC-O: Mention code generation, code completion, program repair, or debugging, and unit tests appear only as a means to validate generated code or patches (not as the generated artifact) — EC-D: Duplicate of a paper already in the set
- **Cột `near_rq`:** các yếu tố P/I/C/O mà paper đáp ứng.
- **Thời gian thực hiện:** 2026-12-08 (tìm kiếm chính) → 2026-12-15 (snowballing).

## 1. Tìm kiếm chính (database search)

| # | Ngày | Database | Query string | Bộ lọc | Số record | File |
|---|------|----------|--------------|--------|-----------|------|
| 1 | 2026-12-08 | ACM Digital Library | (
    "JUnit 5"
    OR JUnit5
    OR "JUnit Jupiter"
    OR "unit test generation"
    OR "unit test synthesis"
    OR "test case generation"
)
AND
(
    ChatGPT
    OR Claude
    OR "large language model"
    OR LLM
)
AND
(
    "two-step prompting"
    OR "two step prompting"
    OR "multi-step prompting"
    OR "step-by-step prompting"
    OR "one-step prompting"
    OR "prompt engineering"
    OR "prompting strategy"
)
AND
(
    "compilation rate"
    OR "compile success"
    OR compilable
    OR "executable tests"
    OR "test execution"
    OR "execution success"
    OR "compile-and-run"
) | năm trong kết quả: 2022–2026 | 337 | `01_all_records.csv` (R001–R299) |

Phân bố năm của 299 record tìm kiếm: 2015 (1), 2022 (2), 2023 (18), 2024 (71), 2025 (58), 2026 (149).

**Khử trùng lặp (trong `01_all_records.csv`):**
- 1 cặp trùng DOI: R106 / R107 (`10.1145/3832783.3834388`).
- 2 cặp trùng tiêu đề khác (kỷ yếu hội thảo, không có DOI): R138 / R139 (GREENS '26), R168 / R169 (LAMPS '24).
- 127 record không có DOI → khử trùng lặp theo tiêu đề.
- Cả 3 cặp trùng vẫn còn trong file; giữ nguyên dữ liệu thô. Việc loại trùng được thực hiện ở bước sàng lọc v1 trong `02_after_screening_v1.csv`.

## 2. Snowballing

- **Seed (1 seed):** DOI `10.1145/3691620.3695501` (HITS: High-coverage LLM-based Unit Test Generation via Method Slicing, ASE '24).
- **Lý do chọn seed:** số trích dẫn 99
- **Nguồn:** Semantic Scholar, IEEE, ACM DL, ngày **2026-12-15**. Một vòng duy nhất.

| Hướng | Nguồn | Số record trong `01` | Khoảng năm |
|-------|-------|----------------------|----------------------|-----------|
| Backward | References (`snowball-back`) | 11 | 2020–2024 |
| Forward | Citations (`snowball-fwd`) | 53 | 2025–2027 (chỉ lấy ≥ 2025) |
| **Tổng** |  **64** |

- Quy tắc năm forward: toàn bộ ≥ 2025 (khớp IC-Y; Published in 2022 or later (year of the peer-reviewed version, not the arXiv date), because LLM-based test generation emerges from 2022 (ChatGPT in Nov 2022, Claude in 2023); earlier LLM work such as Codex-2021 is out of scope).

## 3. Tổng hợp số record qua các giai đoạn

| Giai đoạn | File | Số record |
|-----------|------|-----------|
| Tìm kiếm ACM DL | `01` | 299 |
| + Snowball | `01` | 64 → **363** |
| Sàng lọc v1 | `02` (`v1_decision`) | 363 |
| Đưa vào danh sách cuối (v2) | `03` | **34** |

## 4. Sàng lọc v1 (`02_after_screening_v1.csv`)

| Nguồn | INCLUDE | Unsure | EXCLUDE | Chưa có quyết định | Tổng |
|-------|---------|--------|---------|--------------------|------|
| search (ACM DL) | 17 | 23 | 259 | 0 | 299 |
| snowball-back | 2 | 5 | 4 | 0 | 11 |
| snowball-fwd | 8 | 31 | 13 | 1 | 53 |
| **Tổng** | **27** | **59** | **276** | **1** | **363** |

**Lý do loại ở v1 (276 record EXCLUDE):** IC-P 241 · EC-O 29 · EC-D 3 · IC-Y 2 · IC-L 1.

## 5. Sàng lọc v2 và danh sách cuối (`03_final_included.csv`)

- **34 paper**, tất cả có `v2_decision = INCLUDE`.
- Xuất phát từ v1: 23 INCLUDE + 11 Unsure.
- Nguồn: 22 từ tìm kiếm ACM DL, 12 từ snowball (3 backward, 9 forward) — đối chiếu theo `record_id` với file `02`.
- Năm xuất bản: 2026 (25), 2025 (4), 2024 (3), 2023 (2).
- `v2_reason`: IC-P 32, IC-I 1, trống 1 (R222).
- `near_rq`: P I O 23 · P I C O 7 · P C O 2 · I C O 1 · trống 1 (R222).
- Trong `02`, **4 record INCLUDE và 48 record Unsure không có mặt** ở file `03` (không được giữ lại ở v2).

## 6. Vấn đề cần xử lý / ghi chú

1. **Cột `query` trống trong cả 3 file** → cần điền query string nguyên văn ở mục 1.
2. **R348** (snowball-fwd, IDEAL 2025) chưa có `v1_decision`; `v1_reason` ghi EC-D. Cần quyết định EXCLUDE hoặc giữ.
3. **R222** (Repair Loops) trong `03` thiếu `v2_reason` và `near_rq`; `evidence-table.md` đang ghi `IC-P (P I O)`.
4. File `03_final_included.csv` thực chất là file **Excel (.xlsx)** đổi đuôi `.csv`, cần mở bằng Excel hoặc `pandas.read_excel`.