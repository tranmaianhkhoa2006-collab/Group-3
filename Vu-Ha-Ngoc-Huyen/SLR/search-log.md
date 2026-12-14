# search-log.md — Semantic Scholar (cá nhân)

## 1. Tìm kiếm cơ sở dữ liệu

| Mục                        | Giá trị                                                                                                                                                                                                                                                                                   |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Nguồn                      | Semantic Scholar                                                                                                                                                                                                                                                                          |
| Query                      | `("JUnit 5" OR "unit test generation" OR "test case generation" OR "CodeNet") AND (ChatGPT OR Claude OR "large language model" OR LLM OR "two-step prompting" OR "structured prompting") AND ("compilation rate" OR "compilable" OR "compile" OR "executable tests" OR "runtime errors")` |
| Số kết quả (chưa bỏ trùng) | 69                                                                                                                                                                                                                                                                                        |
| Sau bỏ trùng               | 61 (loại 8 bản trùng EC-D: R006, R014, R024, R025, R027, R054, R062, R065; chi tiết ở cột `dup_of`/`dedup_note` của file 02)                                                                                                                                                              |

## 2. Snowballing (Bước 7)

### 2.1 Seed

- **Seed:** R045 — Siddiq et al., _Using Large Language Models to Generate JUnit Tests: An Empirical Study_, EASE 2024, pp. 313–322.
- **DOI:** 10.1145/3661167.3661216

### 2.2 Lý do chọn seed

| Điều kiện                 | R045                                                                                                                                                          | Kết quả |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| 1. Đã INCLUDE ở vòng 2    | Có trong `03_final_included`, `v2_decision` = INCLUDE                                                                                                         | Đạt     |
| 2. Sát RQ (≥ 3/4 P/I/C/O) | `near_rq` = P I C O: JUnit/Java; Codex, GPT-3.5-Turbo, StarCoder với nhiều kiểu ngữ cảnh prompt; so sánh LLM/kiểu prompt và với EvoSuite; đo compilation rate | Đạt 4/4 |
| 3. Loại paper             | Bài thực nghiệm, 71 references (tốt cho lùi); xuất bản 2024, trong 3 năm gần đây (tốt cho tiến)                                                               | Đạt     |
| 4. Citation 10–200        | 156 (Semantic Scholar)                                                                                                                                        | Đạt     |

**Phá hoà:** 13 bài đạt 4/4. Bỏ R023 (289 citation, vượt 200). Các bài còn lại đều khớp cả I và O, nên xét tiếp citation/năm: R045 ≈ 52/năm (156 citation, 2024) > R030 ≈ 36 > R020 ≈ 35 > R066 ≈ 28 > R059 ≈ 12. Chọn R045.

### 2.3 Bộ lọc đã dùng

- **Lùi:** lướt toàn bộ 71 references (danh mục tham khảo của bản arXiv 2305.00418v4, trùng với bản EASE).
- **Tiến:** lấy toàn bộ 156 citation qua Semantic Scholar API (`/paper/DOI:10.1145/3661167.3661216/citations`, truy cập 2026-12-10), lọc năm ≥ 2022 (IC-Y), lướt tất cả tiêu đề.
- Seed có dưới 200 citation nên **không** cần lọc theo từ khoá khối P/I.
- Bỏ qua ngay khi lướt: tiêu đề rõ ràng ngoài chủ đề (sinh code, bảo mật, code smell, fuzzing, GUI/game, Solidity, sinh test từ requirement, Python-only…).
- Trùng với dòng đã có trong 01 → EC-D, không thêm (13 bài, xem sheet `snowball_EC-D` của file 03).

### 2.4 Bảng snowballing

| Seed (DOI)              | Vòng | Hướng | Số đã lướt | Số thêm vào 01 | Số include cuối |
| ----------------------- | ---- | ----- | ---------- | -------------- | --------------- |
| 10.1145/3661167.3661216 | 1    | lùi   | 71         | 3              | 0               |
| 10.1145/3661167.3661216 | 1    | tiến  | 156        | 22             | 11              |

Dừng sau 1 lượt; không snowball tiếp từ 11 bài mới INCLUDE.

### 2.5 Rà các paper mới nhất ở hướng tiến

12 bài mới nhất trong danh sách citation (năm 2026):

| #   | Tiêu đề (rút gọn)                                                                     | Xử lý                                                                      |
| --- | ------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| 1   | Can Coding Agents Write and Transpile Unit Tests                                      | Thêm vào 01 (S04) → loại V1, IC-T (chỉ có arXiv)                           |
| 2   | Behavioral Regression Detection for Pull Requests via Structured Oracles              | Bỏ qua: phát hiện regression trên pull request, không phải sinh unit test  |
| 3   | Beyond Coverage and Mutation: A Blind-Spot Analysis of LLM-Generated Unit Tests       | Thêm vào 01 (S23) → loại V1, IC-T; khớp I C O nên vào danh sách phản chứng |
| 4   | CTForge: Automatically Generating Test Suites for Software Configuration              | Bỏ qua: test cấu hình phần mềm, không phải unit test cho mã nguồn          |
| 5   | (tiếng Ukraina) Độ phức tạp rẽ nhánh C# và thời gian chuẩn bị test                    | Bỏ qua: C#, không viết bằng tiếng Anh                                      |
| 6   | Evaluating the effectiveness of class-level LLM-generated test suites in Python       | Bỏ qua: chỉ Python                                                         |
| 7   | Enhancing Automated Unit Test Generation for NLP Libraries Using LLMs                 | EC-D: đã có (R038)                                                         |
| 8   | Towards a Multidimensional Diagnostic Framework for Automated Test Quality Assessment | Bỏ qua: đánh giá chất lượng test nói chung, không sinh test bằng LLM       |
| 9   | VibeCheck: Assessing the Quality of LLM-Generated Unit Tests                          | Thêm vào 01 (S24) → loại V1, IC-P (repo Python và JS/TS)                   |
| 10  | LLM-Based Automated Test Generation for Unity Games                                   | Bỏ qua: test game Unity, không phải Java                                   |
| 11  | XREPOTEST: Multilingual Repository-Level Unit Test Generation                         | Thêm vào 01 (S25) → loại V1, IC-P (Rust, Go, Julia, PHP, Ruby)             |
| 12  | Multi-SALLM: multilingual security assessment of generated code                       | Bỏ qua: bảo mật của code sinh ra                                           |

Hướng tiến có paper trong 12 tháng gần nhất (2026): có.

## 3. Các lần thử lấy full-text (EC-A)

| Record                                                        | Đã thử                                                                                                  | Kết quả                |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | ---------------------- |
| R015 SAGEN (AEMCSE 2025)                                      | IEEE Xplore (đóng); tìm theo tiêu đề/tác giả trên Google Scholar, arXiv, ResearchGate, Semantic Scholar | Không có bản mở → EC-A |
| R069 Benchmarking Software Test Cases Produced by GenAI (JDM) | Trang IGI Global (chỉ có abstract, bài 32 trang trả phí); tìm bản mở theo tiêu đề                       | Không có → EC-A        |
| S22 AI-Powered Multi-Agent Framework… (IEEE GCAT 2024)        | IEEE Xplore (đóng); tìm arXiv/ResearchGate theo tiêu đề                                                 | Không có → EC-A        |

_(Bổ sung các lần thử của chính bạn: thư viện trường, email tác giả, ngày thử.)_

## 4. Sử dụng tool AI

| Mục                      | Ghi chép                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tool                     | Claude (Anthropic), giao diện chat có web search, đọc trang web và trình duyệt Chrome                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| Ngày                     | 2026-12-08 đến 2026-12-10                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Câu hỏi nguyên văn       | (1) "từ những tiêu chí bỏ lọc và trùng trên, hãy lọc ra những papers và tạo file excel như trong mẫu after screening" · (2) "hãy làm lại theo form mẫu như file này. Rule như 2 hình trên" · (3) "tiếp tục làm vòng 2: xác định unsure là include hay exclude, cuối cùng là dùng phương pháp lấy mẫu snowball. Làm excel theo mẫu trong file này" · (4) "đây là yêu cầu và hướng dẫn để làm vòng 3 (lúc nãy tôi nhầm thành vòng 2), hãy xem và làm lại file excel theo mẫu lúc nãy. Giari thích dễ hiểu lại từng step" · (5) "thực hiện bước PRISMA tiếp theo, thay vì vẽ hãy viết. giải thích từng step, vì sao lại làm vậy, chọn vậy?" · (6) "ra quyết định cho unsure, include hoặc exclude luôn" · (7) "đây là checklist cần làm, hãy dựa theo, chỉ ra và giải thích từng step" |
| Việc tool làm            | Bỏ trùng; lọc vòng 1 theo bảng IC/EC; tra nơi đăng và full-text để lọc vòng 2; chọn seed; lấy references (arXiv HTML) và citations (Semantic Scholar API); lọc các dòng snowball; tạo file 01/02/03, prisma-flow.md, search-log.md                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Số paper đã mở / giữ lại | Lọc 69 record tìm kiếm + 25 record snowball. Giữ lại 30 INCLUDE (19 từ tìm kiếm + 11 từ snowball).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Kiểm chứng               | Mọi paper tool đưa ra đều có DOI trong 01/03; **sinh viên cần tự mở qua DOI để xác nhận** từng bài INCLUDE trước khi nộp                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
