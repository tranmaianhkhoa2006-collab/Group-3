# rq-check.md — Kiểm chứng RQ (phần cá nhân, nguồn Semantic Scholar)

Ngày: 2026-12-15

> **Giả định quan trọng.** Nhóm chưa có thẻ RQ trong file chung. Thẻ RQ dưới đây được **suy ra từ search query** đã dùng ở RBL-1. Khi nhóm chốt thẻ RQ thật, phải so lại từng cột P/I/C/O.

## 0. Thẻ RQ dùng để đối chiếu (suy ra)

| Yếu tố | Giá trị giả định |
|---|---|
| **P** | Sinh unit test JUnit 5 cho chương trình Java; dữ liệu **CodeNet** (bài lập trình độc lập) |
| **I** | Prompt **hai bước / có cấu trúc** với ChatGPT hoặc Claude: LLM tạo artifact trung gian trước (kịch bản, kế hoạch, lập luận), rồi mới sinh code test |
| **C** | Prompt **một bước** (sinh test trực tiếp) |
| **O** | **Tỷ lệ compile được** và **lỗi runtime** của test sinh ra |

**Cách chấm "giống":**
- **I:** chỉ ✓ khi bài có bước tạo artifact trung gian **trước** khi sinh test. Vòng sinh → sửa theo lỗi compile (TestART, ChatUniTest…) là khác bản chất nên ghi ✗.
- **C:** ✓ khi bài so với prompt một bước hoặc sinh trực tiếp. So với EvoSuite hay các công cụ khác thì ghi ✗.
- **O:** ✓ khi bài báo cáo tỷ lệ compile hoặc lỗi runtime/execution. Chỉ đo coverage hay mutation thì ghi ✗.
- **P:** chấm 2 cách, vì giá trị cuối phụ thuộc thẻ RQ thật.
  - Cột "Giống (P = Java)": P ✓ nếu bài sinh unit test cho Java.
  - Cột "Giống (P = CodeNet)": P chỉ ✓ nếu bài dùng CodeNet. **Không bài nào dùng CodeNet**, nên cột này bằng cột trước trừ 1.

## 1. Bảng đối chiếu P/I/C/O và hạn chế

Phạm vi gồm 30 bài INCLUDE của nguồn Semantic Scholar, cộng 3 bài mạnh gần đây tìm thêm ở việc 4 (N1–N3). Bài được xếp theo mức giống giảm dần.

| ID | Paper | P | I | C | O | Giống (P = Java) | Giống (P = CodeNet) | Hạn chế cụ thể (trích nguyên văn + mục) |
|---|---|---|---|---|---|---|---|---|
| R023 | ChatTester (FSE 2024) | ✓ | ✓ bước hiểu ý định → sinh → refine | ✓ ChatGPT mặc định (1 prompt) | ✓ % compile được | **4/4** | 3/4 | "Our findings might not generalize to other datasets." (§7); tính ngẫu nhiên của ChatGPT (§7) |
| R037 | Prompt engineering & mutation (SBES 2026) | ✓ | ✓ PoT, CoC (lập luận có cấu trúc) | ✓ Zero-shot | ✓ eligibility = compile + chạy được | **4/4** | 3/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| R058 | Ouédraogo et al. (EMSE 2026) | ✓ | ✓ CoT, ToT, GToT | ✓ ZSL (1 prompt) | ✓ compilability (Table 9) | **4/4** | 3/4 | "Our study does not assess fault detection." (§5.2.1); dataset có thể không đại diện thực tế, CMD chỉ 2 dự án (§5.1) |
| R068 | IntelliUnitGen (IEEE Access 2025) | ✓ | ✓ CoT + prompt có cấu trúc | ✓ chỉ prompt LLM (không phân tích tĩnh) | ✓ compilability & executability | **4/4** | 3/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| S05 | Root-cause prompt design (AITest 2026) | ✓ | ✓ prompt có cấu trúc theo 3 chiến lược | ✓ baseline prompt | ✓ test execution success rate | **4/4** | 3/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| N2 | Misguidance of buggy code (PACMSE/ISSTA 2026) | ✓ (Defects4J v3) | ✓ hai bước: sinh đặc tả → sinh test | ✓ "Only Code" (1 bước) | ✓ compilation failure rate (Table 12) | **4/4** | 3/4 | "Defects4J may not fully capture two real-world scenarios." (§6, External Validity) |
| R013 | LegaTest (TOSEM 2026) | ✓ | ✓ dual-prompt | ✗ so với công cụ khác | ✓ generation success | **3/4** | 2/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| R019 | Konstantinou et al. (ICST 2026) | ✓ | ✓ công cụ nhiều bước (HITS, SymPrompt…) | ✓ plain LLM 1 prompt | ✗ coverage, mutation (compile chỉ để lọc) | **3/4** | 2/4 | "A potential threat to the validity of this study is data leakage" (§VIII.C); kết quả phụ thuộc LLM, đầu ra không tất định (§VIII.B); nhiều test vẫn không compile (§VII.A) |
| R020 | TestART (TOSEM 2024) | ✓ | ✗ vòng sinh–sửa (không lập kế hoạch trước) | ✓ ChatGPT-3.5 trực tiếp | ✓ tỷ lệ lỗi compile/runtime | **3/4** | 2/4 | Chỉ dùng ChatGPT-3.5; kết quả với model khác không công bố (§7, diễn giải, cần câu nguyên văn) |
| R034 | AutoTestGen (IJRASET 2025) | ✓ | ✗ vòng compile–run–repair | ✓ lần sinh đầu | ✓ compile success | **3/4** | 2/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| R035 | AgoneTest (ASE 2025) | ✓ | ✗ zero-shot / few-shot | ✓ so giữa các chiến lược prompt | ✓ compilation rate | **3/4** | 2/4 | "low compilation success rates observed represent a limitation" (§VII-a); chỉ 2 chiến lược prompt (§VII-e); chỉ Java (§VII-b); rò rỉ dữ liệu (§VII-d); chạy 1 lần (§VII-f) |
| R039 | CANDOR vs one-shot (BDAI 2026) | ✓ | ✓ multi-agent (CANDOR) | ✓ one-shot prompt | ✗ mutation score | **3/4** | 2/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| R050 | CATGen (PACMSE 2026) | ✓ | ✓ nhiều giai đoạn, khung test cố định | ✗ phương pháp LLM khác | ✓ compile success | **3/4** | 2/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| R059 | CasModaTest (ISSRE 2025) | ✓ | ✓ hai giai đoạn: prefix → oracle | ✗ 4 phương pháp SOTA | ✓ kiểm compile/execute, accuracy | **3/4** | 2/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| R064 | HieraTest (SANER 2026) | ✓ | ✓ prompt có cấu trúc từ phụ thuộc | ✗ baseline SOTA | ✓ compilation success | **3/4** | 2/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| S12 | CANDOR (TOSEM 2025) | ✓ | ✓ multi-agent | ✓ LLM-Empirical (1 prompt) | ✗ oracle correctness, coverage | **3/4** | 2/4 | "One threat is that our evaluation is conducted on method-level datasets" (§6.2); không đo phát hiện lỗi thật, kết quả phụ thuộc LLM, rò rỉ dữ liệu (§6.2) — theo bản arXiv v2 |
| S16 | IntUT (ICSE 2025) | ✓ | ✓ test intention (artifact trung gian) | ✓ LLM sinh trực tiếp | ✗ coverage | **3/4** | 2/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| S19 | MultiFileTest (Findings ACL 2026) | ✓ (phần Java) | ✗ vanilla + tự sửa | ✓ vanilla (1 prompt) | ✓ executability rate | **3/4** | 2/4 | "scale of projects in our benchmark is limited to approximately 1600 lines of code" (Limitations); chỉ Python/Java/JS (Limitations) |
| R045 | Siddiq et al. — SEED (EASE 2024) | ✓ | ✗ 1 prompt, đổi ngữ cảnh | ✗ so các kiểu ngữ cảnh và EvoSuite | ✓ compilation rate (Table 1) | **2/4** | 1/4 | Lời giải HumanEval-Java do tác giả tự viết "introduced an internal validity threat" (§6.1) |
| S07 | TestCTRL (TOSEM 2026) | ✓ | ✓ CoT + RL | ✗ SOTA | ? validity | **2/4** | 1/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| S10 | LLMs as Test Generators (SBES 2025) | ✓ | ✓ prompt ý định → sinh | ✗ so model và EvoSuite | ? có vòng sửa lỗi compile | **2/4** | 1/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| S13 | MutGen (TSE 2026) | ✓ | ✓ tóm tắt → sinh → sửa | ? baseline LLM | ✗ mutation score | **2/4** | 1/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| S20 | Test Wars (ICST 2025) | ✓ | ✗ TestSpark mặc định | ✗ EvoSuite, Kex | ✓ compilation rate | **2/4** | 1/4 | "the projects used in GitBug Java were still available for LLMs for (pre)training." (§VII); dataset có thể không đại diện (§VII) |
| S21 | JsonATG (APSEC 2025) | ✓ | ✓ multi-agent có agent tóm tắt | ✗ 2 phương pháp LLM | ✗ coverage, bug | **2/4** | 1/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| R067 | GEM (CIbSE 2026) | ✓ (phần Java) | ✗ sinh–sửa–mutation | ✗ Pynguin | ✓ executability | **2/4** | 1/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| N1 | 2SZSP — From Scenario to Code (WSSE 2025) | ✓ (Java, so với EvoSuite) | ✓ hai bước: kịch bản → code | ✗ EvoSuite | ✗ coverage, phát hiện lỗi | **2/4** | 1/4 | ⏳ chưa đọc được full-text (ACM chặn trình đọc) |
| R030 | ChatUniTest (FSE Comp. 2024) | ✓ | ✗ sinh–kiểm–sửa | ✗ EvoSuite, AthenaTest, A3Test | ✗ coverage | **1/4** | 0/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| R032 | MOCKMILL (ICSTW 2026) | ✓ | ✗ thông tin mock + sửa | ? baseline LLM | ✗ coverage, mutant | **1/4** | 0/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| R055 | AdverTest (PACMSE 2026) | ✓ | ✗ vòng đối kháng | ✗ LLM khác, EvoSuite | ✗ fault detection | **1/4** | 0/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| R066 | ASTER (ICSE-SEIP 2025) | ✓ | ✗ ngữ cảnh phân tích tĩnh + sửa | ✗ EvoSuite, CodaMosa | ✗ coverage, naturalness | **1/4** | 0/4 | Chỉ 3 lần chạy mỗi model vì chi phí (§Threats, diễn giải, cần câu nguyên văn) |
| S17 | Panta (ICSE 2026) | ✓ | ✗ phân tích lặp CFG + coverage | ✗ SOTA | ✗ coverage | **1/4** | 0/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| S18 | CubeTesterAI (ICST 2025) | ✓ | ✗ sinh + sửa lặp | ✗ ChatUniTest, TestSpark, EvoSuite | ✗ coverage | **1/4** | 0/4 | ⏳ cần trích nguyên văn từ PDF (mục Threats to Validity) |
| N3 | Code Health in LLM Test Generation (preprint 2026) | ✓ (JUnit 5, CodeContests — bài lập trình độc lập) | ✗ 1 prompt | ✗ không so | ✗ coverage, mutation | **1/4** | 0/4 | "we use a single LLM, Qwen3-Coder-30B" (§V) |

**Bài 4/4 (khi P = Java):** R023, R037, R058, R068, S05, N2
**Bài 3/4 (khi P = Java):** R013, R019, R020, R034, R035, R039, R050, R059, R064, S12, S16, S19

## 2. Kết luận phần của tôi

| Cách hiểu P | Mức giống cao nhất | Kết luận | Bài giống nhất |
|---|---|---|---|
| P = sinh unit test Java nói chung | **4/4** (6 bài) | **Replication (tái hiện)** → báo PL và giảng viên ngay. Nếu nhóm không muốn tái hiện thì **cần đổi I hoặc C** | N2 (ISSTA 2026: prompt hai bước, so với prompt một bước, đo compilation failure rate, Java) và R058 (EMSE 2026: CoT/ToT/GToT so với ZSL, đo compilability) |
| P = Java **trên CodeNet** | **3/4** | **Extension (mở rộng)**. Phần khác biệt, cũng là đóng góp của nhóm, là **dataset CodeNet**: chương trình độc lập, ngôn ngữ thi lập trình, khác Defects4J/SF110 | Như trên, vì các bài đó khớp đủ I, C, O |

**Nhận xét để nhóm cân nhắc:**
- Nếu nhóm giữ "extension nhờ CodeNet" thì đóng góp chỉ nằm ở P. Đây là một khác biệt yếu: N3 đã làm JUnit 5 trên CodeContests, một tập bài lập trình độc lập rất giống CodeNet (nhưng không đo compile và không so prompt).
- N2 (2026) gần RQ nhất. Bài này đã so prompt hai bước với prompt một bước trên 11 LLM, trong đó có Claude 4 Sonnet, và đo tỷ lệ compile thất bại. Nhóm cần đọc kỹ bài này.
- N1 (2SZSP) dùng **đúng kỹ thuật** "kịch bản → code" nhưng chỉ so với EvoSuite và đo coverage/phát hiện lỗi. Như vậy "so với prompt một bước + đo compile" vẫn là phần N1 chưa làm.

**Nhãn tính mới trên thẻ RQ:** chưa có thẻ nên chưa so được. Nếu thẻ ghi "new" thì **không khớp** với kết quả đối chiếu: ở cả hai cách hiểu P, mức giống đều ≥ 3/4.

## 3. Rà khả thi (chuẩn bị số liệu, nhóm chốt ở Bước 3)

| Câu hỏi | Gợi ý từ bảng đối chiếu |
|---|---|
| Dữ liệu (P) có sẵn hay phải tạo? | CodeNet công khai. Phải tự lọc tập con Java và tự **dựng harness JUnit 5** để chạy test (dạng đắt: cần ước tính giờ) |
| Đối chứng (C) có sẵn? | Prompt một bước dễ tạo. Có thể lấy prompt mẫu của R045, R058 hoặc N2 làm chuẩn |
| Metric (O) đo được tự động? | Có: compile bằng javac/Maven, chạy JUnit, đếm lỗi. Đây là dạng rẻ |
| Chi phí LLM | ChatGPT/Claude qua API tốn tiền. Phải ước tính: số bài × 2 cách prompt × số lần chạy (các bài trong bảng chạy 3–5 lần) |

## 4. Bài tìm thêm ở việc 4 (12 tháng gần nhất)

| ID | Paper | Lý do chọn |
|---|---|---|
| N1 | Diop, Touré, Badri — *From Scenario to Code: Structured Prompting for LLM-Based Unit Test Generation*, WSSE 2025 (ACM, tr. 1–8; xuất bản 04/2026), DOI 10.1145/3779657.3779658 | Cùng kỹ thuật I (Two-Step Zero-Shot Prompting) |
| N2 | *Evaluating and Mitigating the Misguidance Effect of Buggy Code in LLM-Generated Unit Tests*, Proc. ACM Softw. Eng. (ISSTA 2026), DOI 10.1145/3832204 | Cùng bài toán và metric; venue lớn; 11 LLM; Defects4J v3 |
| N3 | *Code Health in LLM-Based Test Generation: Effectiveness and Token Efficiency*, arXiv 2608.18645 (preprint 2026) | JUnit 5 trên bài lập trình độc lập (CodeContests), gần P/CodeNet nhất |

Truy vấn và ngày tìm đã ghi vào `search-log.md` (mục 6).