# Kiểm chứng RQ — phần của Vũ Hà Ngọc Huyền
**Nguồn phụ trách:** Semantic Scholar   **Lớp bổ sung:** không (N = 30 bài INCLUDE ≥ 12; có tìm thêm 3 bài mạnh trong 12 tháng gần đây, xem mục 2)   **Ngày:** 2026-12-15


## 1. Bảng đối chiếu paper (ứng viên từ nguồn của tôi)

30 bài INCLUDE trong `03_final_included` + 3 bài tìm thêm ở mục 2 (N1–N3). Xếp theo số yếu tố giống, giảm dần.

| Paper | P | I | C | O | Hạn chế paper nêu | Chi tiết |
|---|---|---|---|---|---|---|
| **N2** Misguidance Effect of Buggy Code in LLM-Generated Unit Tests | ✓ Java, Defects4J v3, 318 focal method | ✓ hai bước: sinh đặc tả (docstring) → sinh test | ✓ "Only Code" (1 bước) | ✓ compilation failure rate (Table 12) | "Defects4J may not fully capture two real-world scenarios." (§6) | PACMSE/ISSTA 2026, DOI 10.1145/3832204 · 11 LLM có Claude 4 Sonnet · **4/4** (CodeNet: 3/4) |
| **R058** Ouédraogo et al. | ✓ Defects4J, SF110, CMD | ✓ CoT, ToT, GToT | ✓ ZSL (1 prompt) | ✓ compilability (Table 9) | "Our study does not assess fault detection." (§5.2.1); dataset có thể không đại diện, CMD chỉ 2 dự án (§5.1) | EMSE 2026, DOI 10.1007/s10664-026-10840-4 · **4/4** (3/4) |
| **R023** ChatTester | ✓ 1.000 focal method Java | ✓ hiểu ý định → sinh → refine | ✓ ChatGPT mặc định | ✓ % compile được | "Our findings might not generalize to other datasets." (§7); ChatGPT không tất định (§7) | FSE 2024, DOI 10.1145/3660783 · **4/4** (3/4) |
| **R037** Does Prompt Engineering Really Impact… | ✓ 16 lớp Java | ✓ PoT, CoC | ✓ zero-shot | ✓ eligibility = compile + chạy | ⏳ cần trích (Threats to Validity) | SBES 2026, DOI 10.5753/sbes.2026.25453 · không khác biệt có ý nghĩa thống kê · **4/4** (3/4) |
| **R068** IntelliUnitGen | ✓ | ✓ CoT + prompt có cấu trúc | ✓ chỉ prompt LLM | ✓ compilability, executability | ⏳ cần trích | IEEE Access 2025 · **4/4** (3/4) |
| **S05** Root-cause prompt design | ✓ | ✓ prompt có cấu trúc theo 3 chiến lược | ✓ baseline prompt | ✓ execution success rate | ⏳ cần trích | AITest 2026 (snowball) · **4/4** (3/4) |
| **R013** LegaTest | ✓ | ✓ dual-prompt | ✗ công cụ khác | ✓ generation success | ⏳ cần trích | TOSEM 2026, DOI 10.1145/3819237 · 3/4 (2/4) |
| **R019** Konstantinou et al. | ✓ 3.657 method | ✓ HITS, SymPrompt… (nhiều bước) | ✓ plain LLM | ✗ coverage, mutation | "A potential threat to the validity of this study is data leakage" (§VIII.C); LLM không tất định (§VIII.B) | ICST 2026 · 3/4 (2/4) |
| **R020** TestART | ✓ Defects4J 8.192 focal method | ✗ vòng sinh–sửa | ✓ ChatGPT-3.5 trực tiếp | ✓ lỗi compile/runtime | Chỉ dùng ChatGPT-3.5 (§7, ⏳ cần câu nguyên văn) | TOSEM 2024 · 3/4 (2/4) |
| **R034** AutoTestGen | ✓ | ✗ vòng compile–run–repair | ✓ lần sinh đầu | ✓ compile success | ⏳ cần trích | IJRASET 2025 · 3/4 (2/4) |
| **R035** AgoneTest | ✓ CLASSES2TEST | ✗ zero-/few-shot | ✓ so giữa các prompt | ✓ compilation rate | "low compilation success rates observed represent a limitation" (§VII-a); chỉ 2 chiến lược prompt (§VII-e); chỉ Java (§VII-b); rò rỉ dữ liệu (§VII-d); chạy 1 lần (§VII-f) | ASE 2025 · 3/4 (2/4) |
| **R039** CANDOR vs one-shot | ✓ 25 lớp | ✓ multi-agent | ✓ one-shot | ✗ mutation score | ⏳ cần trích | BDAI 2026 · 3/4 (2/4) |
| **R050** CATGen | ✓ | ✓ nhiều giai đoạn | ✗ LLM khác | ✓ compile success | ⏳ cần trích | PACMSE 2026 · 3/4 (2/4) |
| **R059** CasModaTest | ✓ | ✓ prefix → oracle | ✗ 4 SOTA | ✓ compile/execute | ⏳ cần trích | ISSRE 2025 · 3/4 (2/4) |
| **R064** HieraTest | ✓ | ✓ prompt cấu trúc từ phụ thuộc | ✗ SOTA | ✓ compilation success | ⏳ cần trích | SANER 2026 · 3/4 (2/4) |
| **S12** CANDOR | ✓ | ✓ multi-agent | ✓ LLM-Empirical (1 prompt) | ✗ oracle correctness, coverage | "One threat is that our evaluation is conducted on method-level datasets" (§6.2); rò rỉ dữ liệu (§6.2) | TOSEM 2025 · 3/4 (2/4) |
| **S16** IntUT | ✓ | ✓ test intention | ✓ sinh trực tiếp | ✗ coverage | ⏳ cần trích | ICSE 2025 · 3/4 (2/4) |
| **S19** MultiFileTest | ✓ phần Java | ✗ vanilla + tự sửa | ✓ vanilla | ✓ executability rate | "scale of projects in our benchmark is limited to approximately 1600 lines of code" (Limitations) | Findings ACL 2026 · 3/4 (2/4) |
| **R045** Siddiq et al. (seed) | ✓ HumanEval-Java 160 lớp; SF110 411 method | ✗ 1 prompt, đổi ngữ cảnh | ✗ ngữ cảnh khác, EvoSuite | ✓ compilation rate (Table 1) | Lời giải HumanEval-Java do tác giả tự viết "introduced an internal validity threat" (§6.1) | EASE 2024, DOI 10.1145/3661167.3661216 · 2/4 (1/4) |
| **S07** TestCTRL | ✓ | ✓ CoT + RL | ✗ SOTA | ? validity | ⏳ cần trích | TOSEM 2026 · 2/4 (1/4) |
| **S10** LLMs as Test Generators | ✓ | ✓ ý định → sinh | ✗ model khác, EvoSuite | ? | ⏳ cần trích | SBES 2025 · 2/4 (1/4) |
| **S13** MutGen | ✓ | ✓ tóm tắt → sinh → sửa | ? | ✗ mutation score | ⏳ cần trích | TSE 2026 · 2/4 (1/4) |
| **S20** Test Wars | ✓ GitBug Java | ✗ TestSpark mặc định | ✗ EvoSuite, Kex | ✓ compilation rate | "the projects used in GitBug Java were still available for LLMs for (pre)training." (§VII) | ICST 2025 · 2/4 (1/4) |
| **S21** JsonATG | ✓ | ✓ agent tóm tắt | ✗ 2 LLM khác | ✗ coverage, bug | ⏳ cần trích | APSEC 2025 · 2/4 (1/4) |
| **R067** GEM | ✓ phần Java | ✗ sinh–sửa–mutation | ✗ Pynguin | ✓ executability | ⏳ cần trích | CIbSE 2026 · 2/4 (1/4) |
| **N1** From Scenario to Code (2SZSP) | ✓ Java | ✓ hai bước: kịch bản → code | ✗ EvoSuite | ✗ coverage, phát hiện lỗi | ⏳ chưa đọc được full text (ACM chặn) | WSSE 2025, DOI 10.1145/3779657.3779658 · 2/4 (1/4) |
| **R030** ChatUniTest | ✓ | ✗ sinh–kiểm–sửa | ✗ EvoSuite, AthenaTest, A3Test | ✗ coverage | ⏳ cần trích | FSE Comp. 2024 · 1/4 (0/4) |
| **R032** MOCKMILL | ✓ | ✗ mock + sửa | ? | ✗ coverage, mutant | ⏳ cần trích | ICSTW 2026 · 1/4 (0/4) |
| **R055** AdverTest | ✓ | ✗ vòng đối kháng | ✗ LLM khác, EvoSuite | ✗ fault detection | ⏳ cần trích | PACMSE 2026 · 1/4 (0/4) |
| **R066** ASTER | ✓ | ✗ phân tích tĩnh + sửa | ✗ EvoSuite, CodaMosa | ✗ coverage, naturalness | Chỉ 3 lần chạy mỗi model vì chi phí (Threats, ⏳ cần câu nguyên văn) | ICSE-SEIP 2025 · 1/4 (0/4) |
| **S17** Panta | ✓ | ✗ phân tích lặp CFG | ✗ SOTA | ✗ coverage | ⏳ cần trích | ICSE 2026 · 1/4 (0/4) |
| **S18** CubeTesterAI | ✓ | ✗ sinh + sửa lặp | ✗ ChatUniTest, TestSpark, EvoSuite | ✗ coverage | ⏳ cần trích | ICST 2025 · 1/4 (0/4) |
| **N3** Code Health in LLM-Based Test Generation | ✓ JUnit 5, CodeContests (9.795 file Java) | ✗ 1 prompt | ✗ không so | ✗ coverage, mutation | "we use a single LLM, Qwen3-Coder-30B" (§V) | arXiv 2608.18645 (preprint) · 1/4 (0/4) |

**Kết luận phần của tôi:** **có phản chứng.**
- Giống 4/4 (nếu P = unit test Java nói chung): **N2**, **R058**, **R023**, **R037**, **R068**, **S05**. Mạnh nhất là N2 (ISSTA 2026): cùng so prompt hai bước với prompt một bước và đo tỷ lệ compile thất bại.
- Giống 3/4 (nếu thẻ RQ chốt P = CodeNet/chương trình độc lập): 6 bài trên, chỉ khác ở **P**. Không bài nào dùng CodeNet; gần nhất là N3 (CodeContests), nhưng N3 không so prompt và không đo compile.
- → Nếu thẻ để P chung chung: **replication**, báo PL ngay. Nếu thẻ ghi rõ CodeNet: **extension** (khác ở P).

## 2. Lớp tìm kiếm bổ sung (nếu được phân công)

Không được phân công L1–L3 (N = 30 ≥ 12). Phần dưới đây là việc tìm **2–3 bài mạnh nhất trong 12 tháng gần đây** (mục checklist). Tool: Claude web search, ngày 2026-12-15, xem 10 kết quả đầu mỗi truy vấn.

| Query (nguyên văn) | Kết quả | Phản chứng? |
|---|---|---|
| `CodeNet Java unit test generation LLM JUnit compilation rate` | 0 bài dùng CodeNet; giữ **N3** (CodeContests + JUnit 5) | Không (N3 giống 1/4) |
| `two-step prompting test plan then unit test generation LLM Java compile errors 2026` | Giữ **N1** (2SZSP) và **N2** | **Có: N2 giống 4/4** (P = Java) |
| `large-scale study LLM unit test generation Java prompting strategies 2026 compilation runtime errors benchmark` | Không thêm bài mới; xác nhận R058 (EMSE 2026) là nghiên cứu lớn nhất | R058 đã có trong bảng (4/4) |
| `"Two-Step Zero-Shot Prompting" 2SZSP unit test generation scenarios`; `"From Scenario to Code" structured prompting…` | Xác định venue và tác giả N1 (dblp: WSSE 2025, tr. 1–8) | Không (N1 giống 2/4) |

Thứ tự chọn: cùng bài toán/metric → venue hoặc benchmark lớn → mới nhất. Đã ghi vào `search-log.md`, mục 6.

## 3. Ghi chú khả thi từ các paper tôi đọc

| Khía cạnh | Paper báo gì | Ý nghĩa cho nhóm |
|---|---|---|
| **Code có sẵn** | R045: replication package trên Zenodo (10.5281/zenodo.10530787), có prompt và heuristic sửa lỗi compile. R020 TestART: GitHub `sikygu/TestART`. R066 ASTER: GitHub `aster-test-generation/aster`. Các bài khác: ⏳ kiểm khi trích PDF | Lấy mẫu prompt một bước của R045 làm C; tham khảo cách R045 chạy javac/JUnit để dựng harness |
| **Cỡ mẫu họ dùng** | R037: 16 lớp × 5 lần chạy = 1.200 test suite. R039: 25 lớp. R045: 160 lớp (HumanEval-Java), 411 method (SF110). N2: 318 focal method. R023: 1.000 focal method. R019: 3.657 method. R020: 8.192 focal method. R058: 216.300 test. N3: 9.795 file Java | Các bài so prompt nhỏ nhất (R037, R039) dùng 16–25 lớp và **không** thấy khác biệt có ý nghĩa thống kê ở R037 → cỡ mẫu nhỏ có thể không đủ. Nhóm cần ≥ 36 chương trình (dz = 0,5) hoặc ≥ 95 (dz = 0,3), xem Bước 3 |
| **Số lần chạy** | R045: 1 lần (temperature 0). R020, R066: 3 lần. R037: 5 lần | Chạy ≥ 3 lần mỗi cặp chương trình × prompt |
| **Chi phí** | R066 chỉ chạy 3 lần mỗi model vì chi phí. R020 giới hạn 4 vòng sửa | Prompt hai bước tốn gấp đôi số lần gọi API so với một bước |
| **Khó khăn họ báo** | Tỷ lệ compile thấp: R045 SF110 trước sửa chỉ 2,7–12,7% (Table 1); R058 lỗi compile do hallucination tới 86%; R035 tự nêu compile thấp là hạn chế. Rò rỉ dữ liệu: R019, R035, S20, S12 | Compile rate có biên độ lớn → metric nhạy, đo được. **CodeNet (2021) nhiều khả năng nằm trong dữ liệu huấn luyện** → phải ghi threat |
| **Đặc thù CodeNet** (không từ paper trong bảng) | Bài CodeNet là chương trình `Main` đọc stdin, ghi stdout, kèm input/output mẫu | Unit test phải chuyển hướng `System.in`/`System.out`, hoặc nhóm tách logic ra method trước. Cần chốt cách làm này trong pilot |