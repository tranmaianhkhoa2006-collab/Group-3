# Research Gap (Cá nhân) — SP27-W5-03

- **Nhóm:** 3 (lớp BL3W) · **RQ:** SP27-W5-03 (extension)
- **Phạm vi nguồn cá nhân:** 30 paper `INCLUDE` trong `evidence-table.md`.
  - 19 paper từ phễu tìm kiếm chính trên Semantic Scholar.
  - 11 paper từ snowballing một lượt, tiến và lùi, với seed R045.
  - Thêm 3 paper tìm bổ sung ở bước kiểm chứng RQ (N1–N3, trong `rq-check.md`).
- **RQ mục tiêu:** Trên 100 bài Java của IBM CodeNet, test JUnit 5 do ChatGPT và Claude sinh bằng prompt hai bước (kịch bản rồi mã) có tỷ lệ biên dịch và chạy được cao hơn prompt một bước trực tiếp không?

---

## 1. Tổng quan hiện trạng từ SLR cá nhân (30 paper `INCLUDE`)

Trong 30 nghiên cứu `INCLUDE` từ nguồn cá nhân, nhiều bài đã thử **prompt có cấu trúc hoặc chia nhiều bước** để sinh unit test Java. Kết quả về khả năng biên dịch và chạy được còn **lẫn lộn**, và tỷ lệ test dùng được nhìn chung vẫn thấp:

- **Đã có so sánh prompt nhiều bước với prompt một bước, nhưng kết quả không thống nhất:**
  - **R037** (Cabral et al., SBES 2026) so 5 chiến lược prompt trên 16 lớp Java (Defects4J 3.0.1 và TestBench), 3 LLM, 5 lần chạy.
    - PoT, tức LLM lập **kế hoạch test dạng JSON** trước khi sinh test, đạt tỷ lệ suite compile và chạy được (TSER) 60.85%. Zero-Shot đạt 58.33%.
    - Khác biệt **không có ý nghĩa thống kê**: Kruskal–Wallis p = 0.346 (Table 2).
  - **R068** (IntelliUnitGen, IEEE Access 2025) dùng GPT-4o trên 3 dự án Java. Khi bỏ bước CoT (tức chỉ còn prompt một bước), tỷ lệ compile ở lần sinh đầu giảm mạnh (Table 3):
    - CLI: 60.7% → 30.4%.
    - CSV: 55.6% → 11.1%.
    - Binance: 56.2% → 10.4%.
  - **R058** (Ouédraogo et al., EMSE 2026) dùng 4 LLM. GToT chỉ hơn ZSL khoảng 3–4 điểm %. Ví dụ với GPT-3.5: SF110 9.67% so với 5.94%, Defects4J 6.76% so với 2.95% (Table 7).
  - **S05** (AITest 2026) dùng 5 LLM, trong đó có GPT-5 và Claude Sonnet 4.5, trên 298 method. Prompt có cấu trúc tăng execution success thêm 1.1 đến 21.1 điểm %.
- **Nút thắt ở khả năng biên dịch và chạy được:**
  - R058: chỉ **7.2%** test suite compile được.
  - R035 (AgoneTest, ASE 2025): build success cao nhất chỉ **36.0%** (Table V).
  - S20 (Test Wars, ICST 2025): TestSpark với GPT-4o compile được **57.97%**, trong khi EvoSuite đạt 97.30% (Fig. 4).
  - R037: trong 1.200 suite, **lỗi runtime (36.25%) nhiều gấp khoảng 5 lần lỗi compile (7.17%)**. Vì vậy O phải đo riêng cả hai loại lỗi.
- **Chia pha kịch bản → mã:** N1 (Diop et al., WSSE 2025) đề xuất Two-Step Zero-Shot Prompting (2SZSP). Bài này **chỉ so với EvoSuite**, không có nhóm đối chứng prompt một bước.

---

## 2. Các khoảng trống nghiên cứu (Research Gaps)

Đối chiếu với các paper trong SLR cá nhân, có 3 khoảng trống chưa được giải quyết đầy đủ:

1. **Chưa có đối chứng trực tiếp giữa prompt "kịch bản → mã" và prompt một bước, và các so sánh gần nhất lại cho kết quả mâu thuẫn:**
   - N1 không có nhóm đối chứng một bước.
   - Các bài có so I với C dùng loại artifact trung gian khác: kế hoạch JSON (R037), đặc tả docstring (N2, ISSTA 2026), CoT (R068), cây suy luận (R058).
   - Kết quả của các bài này trải từ "không khác biệt" (R037: p = 0.346; N2: tỷ lệ compile thất bại 20.10% so với 21.30%, Table 12) đến "chênh 30–46 điểm %" (R068).
   - Vì vậy **chưa biết** bước kịch bản trung gian có thật sự tăng tỷ lệ biên dịch và chạy được hay không. Đây là khoảng trống về **bằng chứng mâu thuẫn**.
2. **Mọi phép so I với C đều làm trên dự án có phụ thuộc phức tạp; chưa bài nào dùng IBM CodeNet** (GAP-D):
   - Các bài có so I với C (R037, R058, R068, N2, S05) đều dùng Defects4J, TestBench, SF110 hoặc các dự án Commons-*.
   - Các bài dùng chương trình độc lập (HumanEval-Java, LeetCode-Java: R045, S12, S13, R067) lại **không so** prompt hai bước với một bước.
   - Tổng cộng **17/33 paper** cùng nêu hạn chế: kết quả có thể không khái quát ra ngoài benchmark đã dùng. Danh sách: R023, R058, S20, R035, R037, R013, R059, R032, R068, S12, S13, S19, S10, R067, S07, R039, N2.
   - Bài CodeNet là chương trình `stdin/stdout` độc lập, có nhiều lời giải thật của người dùng. Dùng tập này giúp **tách ảnh hưởng của cấu trúc prompt khỏi lỗi do thiếu ngữ cảnh phụ thuộc** giữa các lớp. Ví dụ, R039 ghi nhận nhiều test không compile vì không dựng được mock cho các phụ thuộc.
3. **Rò rỉ dữ liệu huấn luyện chưa được kiểm soát cho phép so prompt** (GAP-D):
   - **10/33 paper** nêu rằng benchmark có thể đã nằm trong dữ liệu huấn luyện của LLM: R019, R023, R032, R035, R055, R059, S07, S12, S13, S20.
   - R019, R055, R068 đã giảm thiểu một phần bằng dữ liệu ra sau mốc huấn luyện, nhưng chỉ cho coverage, FDR hoặc một dự án.
   - Bản thân CodeNet (2021) cũng có nguy cơ này, nên nhóm phải ghi rõ đây là threat (mục 5).

> **Khoảng trống không dùng được (từ nguồn cá nhân):** "chưa có so sánh ChatGPT với Claude". Trong nguồn của tôi đã có nhiều bài dùng cả hai họ model:
> - R032: GPT-5, GPT-5 mini, Claude Sonnet 4.5.
> - S05: GPT-4o, GPT-5, Claude Sonnet 4.5.
> - R067: gpt-5.1-codex-max, claude-sonnet-4-5.
> - S19: GPT-4-Turbo, Claude-3.5-Sonnet và 9 model khác.
> - N2: 11 LLM, có Claude 4 Sonnet.
>
> Vì vậy dùng ChatGPT và Claude là để **kiểm tra kết quả có giữ được qua hai họ model hay không**, chứ không phải là điểm mới của RQ.

---

## 3. Ánh xạ PICO sơ bộ (đầu vào cho bước gộp nhóm)

| Yếu tố PICO | Thiết kế trong `SP27-W5-03` | Căn cứ từ SLR cá nhân | Khoảng trống cần kiểm chứng |
|---|---|---|---|
| **P** (Population) | 100 bài toán Java độc lập từ **IBM CodeNet** | Chương trình độc lập: HumanEval-Java, LeetCode-Java (**R045, S12, S13, R067**). Dự án có phụ thuộc: Defects4J, SF110, TestBench (**R037, R058, R068, N2**) | Chưa có bài nào dùng CodeNet; chưa có phép so I với C trên chương trình `stdin/stdout` |
| **I** (Intervention) | **Prompt hai bước** (kịch bản → mã) trên **ChatGPT** và **Claude** (`temperature = 0`) | **N1** (2SZSP); **R037** (PoT: kế hoạch JSON rồi sinh test); **N2** (đặc tả rồi sinh test); **R068** (CoT có cấu trúc) | Chưa kiểm chứng riêng artifact "kịch bản test" so với prompt một bước |
| **C** (Comparison) | **Prompt một bước trực tiếp** trên cùng 2 LLM và 100 bài | **R037** (Zero-Shot), **N2** ("Only Code"), **R068** (ablation bỏ CoT), **R058** (ZSL); **N1** không có đối chứng một bước | Kết quả trước đây mâu thuẫn: từ p = 0.346 (R037) đến chênh 30–46 điểm % (R068) |
| **O** (Outcome) | **Tỷ lệ unit test biên dịch và chạy được** | Có ≥ 3 paper cùng đo compile rate: **R023, R035, R045, R058, R037, R068, S20** (Case 2); R037 tách lỗi compile 7.17% và runtime 36.25% | Chốt ngưỡng chênh lệch đáng quan tâm **10 điểm %**; dùng pilot 8 bài (tách khỏi tập chính) để ước độ lệch chuẩn của hiệu và kiểm lại N |

---

## 4. Tuyên bố lấp đầy khoảng trống (Gap Statement)

> Trong 33 paper về sinh unit test Java bằng LLM từ nguồn cá nhân, **5 paper** (R037, R058, R068, S05, N2) đã so prompt nhiều bước với prompt một bước trên tỷ lệ compile hoặc chạy được, nhưng cho kết quả mâu thuẫn. **17 paper** cùng nêu hạn chế là kết quả có thể không khái quát ra ngoài benchmark đã dùng. Không paper nào trong bảng so prompt "kịch bản → mã" với prompt một bước trên chương trình độc lập của IBM CodeNet (trong phạm vi tài liệu đã tìm).

> Để kiểm chứng khoảng trống trên:
> - **Dữ liệu:** cùng **100 bài toán Java của IBM CodeNet**.
> - **Hai cách prompt:** mỗi bài được sinh unit test JUnit 5 bằng **prompt một bước** (viết thẳng mã test) và bằng **prompt hai bước** (lên kịch bản test trước, rồi mới viết mã).
> - **Model:** cả hai cách đều chạy trên **ChatGPT** và **Claude**.
> - **Lặp:** mỗi tổ hợp chạy **3 lần** với `temperature = 0`.
> - **Đo:** **tỷ lệ test biên dịch được** (metric chính) và **tỷ lệ test chạy không lỗi runtime** (metric phụ, hiệu chỉnh Holm).
> - **Kiểm định:** Wilcoxon ghép cặp theo từng bài, một phía, α = 0.05. H0: trung vị hiệu (hai bước − một bước) ≤ 0.
> - **Kết luận:** chia 2 bước có hiệu quả hơn cách làm trực tiếp hay không.

---

## 5. Phạm vi & Lưu ý cho bước gộp nhóm / *Threats to Validity*

- **Giới hạn nguồn cá nhân:**
  - Các khoảng trống trên rút ra từ **1 nguồn tìm kiếm** (Semantic Scholar), cộng snowballing một lượt và 3 paper tìm bổ sung.
  - Khi gộp với ít nhất 3 cơ sở dữ liệu của cả nhóm (`evidence-table-merged.md`, `rq-evidence-map.md`), số đếm 17 và 10 ở mục 2 sẽ thay đổi.
  - Bài mạnh nhất cần đối chiếu chéo với các thành viên khác là **R037 (= paper gần nhất)** và **N1 (2SZSP)**.
- **Khác biệt cần thống nhất khi gộp:** "thiếu so sánh ChatGPT với Claude" không được nguồn của tôi ủng hộ (xem cuối mục 2). Nếu thành viên khác giữ gap này thì nhóm cần đối chiếu lại các bài R032, S05, R067, S19, N2.
- **Rò rỉ dữ liệu:** CodeNet (2021) nhiều khả năng đã nằm trong dữ liệu huấn luyện của ChatGPT và Claude. Đây là threat chính về external/internal validity.
  - Cách giảm thiểu: tách một tập con bài ra sau mốc dữ liệu của model để phân tích độ nhạy, như R019, R055, R068 đã làm.
- **Lỗi runtime quan trọng hơn lỗi compile:** R037 cho thấy phần lớn suite hỏng ở bước chạy (36.25%), không phải ở bước compile (7.17%). Vì vậy O phải báo riêng hai tỷ lệ, không gộp làm một.
- **Đặc thù CodeNet:** chương trình đọc `stdin`, ghi `stdout`. Unit test phải chuyển hướng `System.in`/`System.out`, nên cần chốt harness bằng pilot trước khi chạy tập chính.
- **Chất lượng phát hiện lỗi:** test compile và chạy pass chưa đảm bảo phát hiện được lỗi. R037 và R039 đo mutation score bằng PIT; S20 và R055 đo phát hiện lỗi thật. Đo thêm mutation score trên các test chạy thành công là bước mở rộng sau khi xong RQ chính.
