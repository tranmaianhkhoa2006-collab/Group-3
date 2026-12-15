# research-gap.md — Research gap của nhóm 3 (SP27-W5-03)

- **RQ đăng ký:** Trên 100 bài Java của IBM CodeNet, test JUnit 5 do ChatGPT và Claude sinh bằng prompt hai bước (kịch bản rồi mã) có tỷ lệ biên dịch và chạy được cao hơn prompt một bước trực tiếp không?
- **Tập tài liệu:** `evidence-table-merged.md`, N = 70 paper INCLUDE duy nhất (gộp từ 152 dòng của 5 bảng cá nhân). Số `#` là số thứ tự trong bảng hợp nhất; mã `Rxxx`, `Sxx`, `Nx` là mã riêng của từng thành viên (hai thành viên có thể dùng cùng mã cho hai paper khác nhau).
- **Nguồn:** `research-gap.md` của 5 thành viên (Tran-Mai-Anh-Khoa, Tu-Lam-Gia-Huy, Ngo-Duc-Toan, Nguyen-Kiet, Vu-Ha-Ngoc-Huyen) và `rq-check.md` của Huyền.
- **Ngày soạn:** 15/12/2026

**Phân loại gap theo hướng dẫn của môn.** Mỗi loại gap ứng với một yếu tố PICO:

| Loại | Yếu tố | Nghĩa |
|---|---|---|
| GAP-T | I | Công cụ, kỹ thuật hoặc model chưa được thử |
| GAP-M | O | Khía cạnh chưa được đo |
| GAP-D | P | Domain hoặc quy mô dữ liệu còn thiếu |
| GAP-C | C | Đối chứng chưa được so sánh (ví dụ chỉ so với công cụ cũ) |

Mỗi gap một ý một loại. Loại chỉ để phân loại, không xếp hạng. Một gap chỉ được kết luận "trong phạm vi tài liệu đã tìm", không phải "chưa ai làm".

---

## Phần 1. Tất cả gap của các thành viên

### 1.1. Bảng gộp (21 dòng)

"Nhãn của người đó" là loại gap thành viên tự ghi; "Loại theo hướng dẫn" là loại mình xếp lại theo bảng trên. Hai chỗ khác nhau được giải thích ở mục 1.2.

| # | Người | Gap (rút gọn) | Loại | Paper nêu hoặc minh chứng | Trạng thái ở cấp nhóm |
|---|---|---|---|---|---|
| K1 | Khoa | Thiếu đối chứng trực tiếp prompt hai bước với prompt một bước; paper đề xuất hai bước chỉ so với EvoSuite | **GAP-C** | #25 (Khoa R091) | Gộp vào **G-A** |
| K2 | Khoa | Chưa đối chiếu ChatGPT và Claude cho prompt hai bước; paper chỉ dùng một LLM nhỏ hoặc cũ | **GAP-T** | #25 (Mistral 7B), #6 (GPT-3.5), #54 (DeepSeek-V2.5), #40 (GPT-4) | Gộp vào **G-B** (thu hẹp, xem H4) |
| K3 | Khoa | Nhiễu từ phụ thuộc ngoài lớp ở benchmark đa dự án; CodeNet cô lập tác động của prompt |**GAP-D** | #53, #43, #65 (Khoa R175, R185, R238) | Gộp vào **G-C** |
| H1 | Huyền | Chưa có đối chứng trực tiếp "kịch bản rồi mã" với một bước; các so sánh gần nhất cho kết quả mâu thuẫn | **GAP-C** | #25, #21, #22, #36 | Gộp vào **G-A** |
| H2 | Huyền | Mọi phép so I với C đều trên dự án có phụ thuộc; chưa bài nào dùng CodeNet; 17/33 paper nêu hạn chế khái quát | **GAP-D** | #21, #22, #36 (Huyền R037, N2, R068) và 17 paper | Gộp vào **G-C** |
| H3 | Huyền | Rò rỉ dữ liệu huấn luyện chưa được kiểm soát khi so prompt (10/33 paper) | GAP-D (thực chất là threat) | Huyền: R019, R023, R032, R035, R055, R059, S07, S12, S13, S20 | Ghi vào Threats, không làm gap chính |
| H4 | Huyền | "Thiếu so sánh ChatGPT với Claude": **không dùng được** vì R032, S05, R067, S19, N2 đã dùng cả hai |GAP-T | #27, #56, #69, #22 | Thu hẹp thành G-B |
| Ki1 | Kiệt | Chưa đối chứng trực tiếp prompt hai bước (kịch bản rồi JUnit 5, không sửa lỗi lặp) với một bước trên cùng LLM | GAP-T (mạnh, 3 paper) | **GAP-C** | #25, #48, #21 (Kiệt R295, R001, R157) | Gộp vào **G-A** |
| Ki2 | Kiệt | Chưa đánh giá trên bài toán Java đọc `stdin` ghi `stdout` (IBM CodeNet); 0/38 paper của Kiệt dùng CodeNet | GAP-D (mạnh, 4 paper) | **GAP-D** | #25, #21, #66, #30 (Kiệt R295, R157, R094, R179) | Gộp vào **G-C** |
| Ki3 | Kiệt | Đo biên dịch và chạy tách khỏi vòng sửa lỗi | gạch (đã giải quyết) | GAP-M | Kiệt R064, R112, R157, R205 | Loại |
| Ki4 | Kiệt | Thử song song nhiều model gồm ChatGPT và Claude | gạch (đã giải quyết) | GAP-T | Kiệt R064, R121, R156, R264 | Loại ở dạng tổng quát |
| Ki5 | Kiệt | Lặp nhiều lần ở `temperature = 0` | gạch (đã giải quyết) | GAP-D (thiết kế) | Kiệt R157, R210, R276, R323 | Loại, đưa vào thiết kế (K = 3) |
| G1 | Gia Huy | Chưa đánh giá model thương mại (ChatGPT, Claude) trên IBM CodeNet | GAP-T (mạnh, 4 paper) | **GAP-T** | #61, #32, #62, #25 (Gia Huy R088, R013, R111, R086) | Gộp vào **G-B** |
| G2 | Gia Huy | Thiếu kiểm chứng prompt hai bước "kịch bản rồi mã" và đối chứng với một bước | GAP-T (mạnh, 3 paper) | **GAP-C** | #25, #5, #42 (Gia Huy R086, R063, R079) | Gộp vào **G-A** |
| G3 | Gia Huy | Chưa tách tỷ lệ biên dịch và chạy khỏi vòng sửa lỗi hậu kỳ | GAP-M (mạnh, 3 paper) | GAP-M | #9, #42, #67 (Gia Huy R047, R079, R107) | Hạ xuống điều kiện thiết kế (xem 1.2) |
| G4 | Gia Huy | Thiếu lặp nhiều lần và cỡ mẫu hẹp (5 paper nêu, 4 paper đã giải quyết trên dataset khác) | GAP-D (phụ) | GAP-D (thiết kế) | #61, #66, #5 | Đưa vào thiết kế |
| G5 | Gia Huy | Chỉ đo coverage, chưa đo mutation score | gạch (11 paper đã đo PIT) | Gia Huy R003, R016, R046, … | Loại |
| T1 | Toán | Thiếu tầng ràng buộc đặc tả trong vòng đồng tiến hóa đối kháng test–mutant | GAP-T | AdverTest, UAgent, Misguidance Effect (#22) | Ngoài RQ đăng ký |
| T2 | Toán | Chưa đo tác động của vòng đối kháng lên test smell |GAP-M | #49 và các bài về coverage, mutation | Ngoài RQ đăng ký |
| T3 | Toán | Rò rỉ dữ liệu Defects4J; thiếu dữ liệu hậu-cutoff đa ngôn ngữ | GAP-D | TestART, HITS, Bug Whisperer, Panta | Ngoài RQ đăng ký (liên quan H3) |
| T4 | Toán | Thiếu đối chứng chéo giữa các kiến trúc đồng tiến hóa trên cùng backbone | GAP-C | AdverTest, TestART, LegaTest, CANDOR, TestAgent | Ngoài RQ đăng ký |


### 1.2. Các gap đã gộp ở cấp nhóm

| Mã nhóm | Loại | Ý chính | Gồm gap của |
|---|---|---|---|
| **G-A** | **GAP-C** | Chưa có so sánh trực tiếp, không gộp vòng sửa lỗi, giữa prompt hai bước "kịch bản rồi mã" và prompt một bước | K1, H1, Ki1, G2 |
| **G-B** | GAP-T | Kỹ thuật hai bước chưa thử trên ChatGPT và Claude (Claude chưa là đối tượng chính của paper nào) | K2, H4, G1 |
| **G-C** | GAP-D | Chương trình độc lập kiểu CodeNet chưa được dùng để so prompt | K3, H2, Ki2 |
| (threat) | GAP-D | Rò rỉ dữ liệu huấn luyện | H3, T3 |
| (thiết kế) | | Lặp nhiều lần, tách khỏi vòng sửa lỗi | Ki3, Ki5, G3, G4 |
| (loại) | | Chỉ đo coverage | G5 |
| (ngoài RQ) | | T1, T2, T4 | Toán |

---

## Phần 2. Gap statement

### 2.1. Giả định ngầm của RQ ban đầu (viết trước khi đếm)

> Chưa có paper nào so prompt hai bước "kịch bản rồi mã" với prompt một bước, trên ChatGPT và Claude, trên các chương trình Java độc lập của IBM CodeNet.

**Tình trạng sau khi đối chiếu:** một phần có bằng chứng, một phần đã bị bác. Không paper nào trong 70 paper khớp cả bốn yếu tố. Nhưng từng thành phần đã có người làm riêng: hai bước với Claude và GPT (#22), CodeNet với model mở (#61), hai bước "kịch bản rồi mã" với một model nhỏ (#25).

### 2.2. Gap chính (G-A, GAP-C)

> Trong 70 paper đã xem xét, 8 paper (#4, #21, #22, #25, #29, #48, #57, #62) có bước trung gian (kịch bản, kế hoạch, đặc tả hoặc ý định) trước khi sinh mã test. Chỉ 2 trong 8 paper (#21, #22) so trực tiếp với prompt một bước về tỷ lệ biên dịch hoặc chạy được mà không gộp vòng sửa lỗi, đều trên dự án Java có phụ thuộc, và cho chênh lệch nhỏ (#21: 60,85% so với 58,33%, Kruskal–Wallis p = 0,346). Paper duy nhất dùng đúng bước "kịch bản rồi mã" (#25) chỉ so với EvoSuite và chỉ dùng Mistral 7B. Trong phạm vi tài liệu đã tìm, chưa thấy paper nào cho biết bước kịch bản có làm tăng tỷ lệ biên dịch và chạy được so với prompt một bước trên cùng LLM hay không.

- **Loại:** GAP-C (yếu tố C). **Yếu tố RQ cần giữ:** P, I, O như RQ đăng ký.
- **Căn cứ nguyên văn** (trích theo `research-gap.md` của Gia Huy, Kiệt;): #25: *"approximately 64% of the generated tests failed to compile"* (Mục 5.2); #21: *"single-pass generation scenario without iterative refinement"* (Mục 8).
- **Khác RQ ban đầu:** không khác. RQ đăng ký chính là RQ lấp gap này.

### 2.3. Hai gap hỗ trợ (giải thích vì sao RQ chọn ChatGPT, Claude và CodeNet)

**G-B (GAP-T):**

> Trong 70 paper, 10 paper (#10, #24, #31, #32, #33, #40, #54, #60, #61, #62) nêu hạn chế chỉ dùng một LLM hoặc một họ model, trong đó #61 nêu rõ chưa thử ChatGPT hoặc Claude. Claude xuất hiện ở 11 paper (#2, #9, #13, #14, #22, #27, #35, #38, #43, #56, #69), đều là một trong nhiều model trong thiết kế so sánh rộng; không paper nào lấy Claude làm model chính. Trong 8 paper có bước trung gian, chỉ #22 có Claude (cùng GPT-4.1 và 11 model khác). Trong phạm vi tài liệu đã tìm, chưa thấy paper nào đánh giá riêng prompt "kịch bản rồi mã" trên cặp ChatGPT và Claude.

Căn cứ nguyên văn: #61 (Gia Huy R088, Mục VII-B2): *"particularly closed or proprietary models not included in this evaluation"*.

**G-C (GAP-D):**

> Trong 70 paper, chỉ #61 dùng IBM CodeNet, với model mã nguồn mở và chiến lược Zero-Shot, Few-Shot, CoT; 0 trong 8 paper có bước trung gian dùng CodeNet. Trong phạm vi tài liệu đã tìm, chưa thấy so sánh prompt hai bước với một bước trên chương trình độc lập đọc `stdin` ghi `stdout`.

Căn cứ nguyên văn: #22 (Huyền, Mục 6): *"Defects4J may not fully capture two real-world scenarios."*

### 2.4. RQ lấp gap

| Gap | RQ | Khác RQ ban đầu |
|---|---|---|
| G-A (GAP-C) + điều kiện G-B, G-C | *On 100 Java problems from IBM CodeNet, do JUnit 5 tests generated by ChatGPT and Claude with a two-step prompt (scenario, then code) achieve a higher compile-and-run rate than with a direct one-step prompt?* | Không khác |

### 2.5. Câu lợi ích

Nhóm nghiên cứu sinh test JUnit 5 bằng LLM vì muốn biết bước lập kịch bản trước khi viết mã có làm tăng tỷ lệ test biên dịch và chạy được so với prompt một bước hay không, để giúp sinh viên và kỹ sư kiểm thử đang dựng quy trình sinh test không có vòng sửa lỗi quyết định nên gọi LLM một lượt hay hai lượt. Hiện họ chưa có căn cứ vì paper duy nhất làm đúng hai bước (#25) không có đối chứng một bước, còn hai paper có đối chứng (#21, #22) cho chênh lệch nhỏ trên dự án có phụ thuộc. Câu này đúng với mọi kết quả: nếu hai bước cao hơn có ý nghĩa thì họ có căn cứ dùng hai lượt; nếu không khác biệt hoặc thấp hơn thì họ có căn cứ dùng một lượt, tiết kiệm một nửa số lần gọi API.

### 2.6. Paper gần nhất và nhãn tính mới

RQ nằm giữa hai paper, mỗi paper khớp 3/4 yếu tố:

| Yếu tố | TestForge (#61) | Misguidance Effect (#22, Huyền N2) | RQ |
|---|---|---|---|
| P | CodeNet, JUnit 5 (khớp) | Defects4J (khác) | CodeNet |
| I | Zero/Few-Shot, CoT, 4 model mã nguồn mở (khác) | Hai bước đặc tả rồi test, 13 LLM có Claude 4 Sonnet (gần khớp) | Hai bước kịch bản rồi mã, ChatGPT và Claude |
| C | Zero-Shot một bước (khớp) | "Only Code" một bước (khớp) | Một bước |
| O | O4: biên dịch, chạy, hợp lệ (khớp) | Biên dịch thất bại 20,10% so với 21,30% (theo Huyền, Table 12) (khớp) | Biên dịch và chạy được |

Nhãn: **extension**, đúng nhãn đã đăng ký. Cảnh báo (Huyền): nếu P chỉ ghi "unit test Java nói chung" thì #22 khớp 4/4 và RQ thành replication; vì vậy P phải ghi rõ là 100 bài CodeNet. Hai thành viên chọn hai paper gần nhất khác nhau (Gia Huy chọn #61, Huyền chọn R037/#21 và N2/#22); nhóm cần thống nhất khi chốt `rq-validation.md`.

---

## Phần 3. Suy luận ra gap

### 3.1. Quy trình (theo hướng dẫn: lấy từ cột Hạn chế, gạch cái đã giải quyết, đếm, gắn loại)

| Bước | Việc làm | Kết quả |
|---|---|---|
| 1 | Lấy 70 paper của bảng hợp nhất; lọc paper có bước trung gian trước khi sinh mã test (kịch bản, kế hoạch, đặc tả, ý định) bằng cột Tool/LLM và Đối chứng | 8 paper: #4, #21, #22, #25, #29, #48, #57, #62 |
| 2 | Đọc cột Đối chứng và Hạn chế của 8 paper: có đối chứng một bước không, có gộp vòng sửa lỗi không, đo cái gì | Bảng 3.2 |
| 3 | Gạch paper đã làm đủ tin; làm sơ sài thì gap còn | #21 và #22 có đối chứng nhưng mẫu nhỏ và dự án có phụ thuộc: gap còn |
| 4 | Đếm hạn chế lặp lại ở 70 paper theo từng yếu tố PICO; bỏ câu chung chung | Bảng 3.3 |
| 5 | Đối chiếu bất đồng giữa các thành viên bằng bảng hợp nhất | Mục 1.2 |
| 6 | Gắn loại theo yếu tố PICO | Mục 1.3 |

### 3.2. Bằng chứng cho G-A: 8 paper có bước trung gian

| # | Paper (mã thành viên) | Bước trung gian | Đối chứng một bước? | Gộp vòng sửa lỗi? | Chỉ số | Model |
|---|---|---|---|---|---|---|
| 25 | From Scenario to Code (Khoa R091, Gia Huy R086, Kiệt R295, Huyền N1) | Kịch bản rồi mã | **Không**, chỉ so EvoSuite | Không | Coverage, mutation score; khoảng 64% không biên dịch | Mistral 7B |
| 21 | Does Prompt Engineering Really Impact… (Huyền R037, Kiệt R157) | Kế hoạch JSON (PoT) | Có (Zero-Shot) | Không | Suite biên dịch và chạy: PoT 60,85% so với Zero-Shot 58,33%, p = 0,346 | Llama 4, Qwen3 Coder, Grok Code Fast |
| 22 | Misguidance Effect (Huyền N2) | Đặc tả (docstring) rồi test | Có ("Only Code") | Không | Test sai hướng, bug phát hiện; biên dịch thất bại 20,10% so với 21,30% | 13 LLM, có Claude 4 Sonnet |
| 4 | Logic-Guided (Gia Huy R054) | Bảng quyết định, mã AAA, tự sửa | Có (Zero-shot) | **Có** (lớp self-healing) | Biên dịch 91,22% so với 49,20% | Qwen-plus, GPT-4o |
| 48 | ChatTester (Khoa R179, Kiệt R001, Huyền R023) | Ý định kiểm thử | Có (ChatGPT mặc định) | **Có** (tối đa 10 vòng) | Biên dịch 42,1% (mặc định) | ChatGPT, CodeLlama, CodeFuse |
| 29 | IntentionTest (Kiệt R205) | Ý định kiểm chứng yêu cầu | **Không** (so EvoSuite, ChatTester, DA, TELPA) | Có | Compile failure 3,55% và 4,38% | DeepSeek-V3.2, o1-mini |
| 62 | IntUT (Gia Huy R111, Huyền S16) | Ý định kiểm thử | Có (bản không có ý định) | Không | Coverage, không đo biên dịch | CodeLlama, LLaMA 3.1 |
| 57 | SCOUT (Khoa R318) | Kịch bản | Không đo tỷ lệ biên dịch và chạy | Có | Hình, không báo tỷ lệ | 6 LLM mã nguồn mở nhỏ |

**Suy luận:**
- Có đối chứng một bước, không gộp vòng sửa lỗi, đo biên dịch hoặc chạy: chỉ #21 và #22 (2/8).
- #4 và #48 có đối chứng nhưng gộp vòng sửa lỗi, nên không tách được tác động của bước trung gian.
- #25, #29 không có đối chứng một bước; #57 không báo chỉ số biên dịch hoặc chạy; #62 đo coverage.
- Kết quả của hai paper hợp lệ (#21, #22) đều nhỏ, và trên dự án có phụ thuộc. Các số liệu khác trải rộng: #36 (IntelliUnitGen, bỏ nhiều thành phần cùng lúc) giảm từ 60,7% xuống 30,4% khi bỏ bước CoT, #4 chênh khoảng 42 điểm %. Vì chênh lệch dao động từ khoảng 1 đến 42 điểm % tùy thiết kế, chưa biết bước kịch bản tự nó đóng góp bao nhiêu.
- Bằng chứng phụ: 5 trên 70 paper (#3, #23, #40, #42, #44) nêu hạn chế chỉ thử một hoặc vài kiểu prompt đơn giản (ví dụ #3: chỉ zero-shot; #42: chỉ 2 kiểu prompt). Đây là mức ≥ 3 paper theo quy ước của môn.

**Kết luận:** G-A còn trống trong phạm vi 70 paper. Không bị gạch vì hai paper có đối chứng làm trên dự án có phụ thuộc và mẫu nhỏ (#21: 16 lớp, mỗi lớp 1 method).

### 3.3. Bằng chứng cho G-B và G-C, đếm trên 70 paper

| Gap | Phép đếm | Paper | Số |
|---|---|---|---|
| G-B | Nêu hạn chế chỉ dùng một LLM hoặc một họ model | #10, #24, #31, #32, #33, #40, #54, #60, #61, #62 | 10/70 |
| G-B | Có Claude trong danh sách model | #2, #9, #13, #14, #22, #27, #35, #38, #43, #56, #69 | 11/70 |
| G-B | Có GPT/ChatGPT trong danh sách model | (cột Tool/LLM) | 53/70 |
| G-B | Claude là model chính của paper | không có | 0/70 |
| G-B | Bước trung gian và có Claude | #22 | 1/8 |
| G-C | Dùng IBM CodeNet | #61 | 1/70 |
| G-C | Paper có bước trung gian dùng CodeNet | không có | 0/8 |

**Cách suy luận cho Claude** (quan sát bạn nêu: paper included không đề cập chủ đích tới Claude): đọc cột Tool/LLM của 11 paper có Claude cho thấy Claude luôn đứng cùng GPT và các họ khác (3 đến 13 model mỗi paper), không paper nào so ChatGPT với Claude như đối tượng chính. Huyền và Kiệt đúng khi nói "thiếu so sánh ChatGPT với Claude" tự nó không phải gap (11 paper đã dùng cả hai). Điều còn thiếu hẹp hơn: thiết kế hai bước chỉ có 1/8 paper chạy trên Claude. Vì vậy mình đặt Claude vào G-B làm gap hỗ trợ.

**Gap không dùng làm gap chính:** rò rỉ dữ liệu huấn luyện (17/70 paper nêu: #1, #3, #10, #13, #14, #16, #22, #30, #34, #43, #47, #48, #49, #53, #54, #60, #64). Đây là mối đe dọa của chính RQ vì CodeNet (2021) nhiều khả năng nằm trong dữ liệu huấn luyện; không phải điều RQ lấp được.

### 3.4. Căn cứ nguyên văn đã dùng

Trích theo `research-gap.md` và `rq-check.md` của các thành viên; cần đối chiếu PDF trước khi nộp.

| # | Mục | Câu trích | Người trích |
|---|---|---|---|
| 25 | 5.2 | *"approximately 64% of the generated tests failed to compile"* | Gia Huy, Kiệt |
| 61 | VII-B2 | *"particularly closed or proprietary models not included in this evaluation"* | Gia Huy |
| 21 | 8 | *"single-pass generation scenario without iterative refinement"* | Kiệt |
| 22 | 6 | *"Defects4J may not fully capture two real-world scenarios."* | Huyền |
| 42 | VII-a | *"low compilation success rates observed represent a limitation"* | Huyền |
| 9 | VI | *"isolate the effect of model and prompting choices"* | Gia Huy |

### 3.5. Giới hạn của phép đếm

- Chỉ đếm trong 70 paper của bảng hợp nhất, không phải toàn bộ tài liệu; đếm paper chỉ để khoanh vùng, nội dung từng hạn chế đã được đọc lại ở mức bảng hợp nhất và `rq-check.md`.
- Chưa kiểm trùng nhóm tác giả (quy ước môn: cùng nhóm tác giả đếm là 1).
- Các số `x/33`, `x/38` của Huyền và Kiệt là mẫu số theo nguồn cá nhân, khác mẫu số 70 ở đây.

---

## Phần 4. Vì sao chọn gap này

### 4.1. So sánh các gap theo hai cổng

Cổng 1: đáng làm (kết quả giúp ai, giúp họ làm gì). Cổng 2: làm được trong thời gian thực nghiệm (dữ liệu, đối chứng, tiền, máy, cỡ mẫu).

| Gap | Loại | Số paper nêu | Còn trống? | Cổng 1 | Cổng 2 | Kết luận |
|---|---|---|---|---|---|---|
| **G-A** | GAP-C | 8 paper có bước trung gian; 2 có đối chứng hợp lệ; 5 nêu hạn chế prompt | Còn | Có, đúng với mọi kết quả | Làm được: dữ liệu công khai, đối chứng là prompt một bước (không cần người thiết kế), chỉ số tự động, không gán nhãn tay | **Chọn** |
| G-B | GAP-T | 10 paper nêu một model; 1/8 paper hai bước có Claude | Còn một phần (#22) | Có, hỗ trợ G-A | Rẻ: gọi API | Giữ làm điều kiện của RQ |
| G-C | GAP-D | 1/70 dùng CodeNet | Còn (chỉ #61, model mở) | Có, hỗ trợ G-A | Rẻ: dataset công khai | Giữ làm điều kiện của RQ |
| Rò rỉ dữ liệu | GAP-D | 17/70 | Còn | Có | RQ không lấp được | Ghi vào Threats |
| Tách khỏi vòng sửa lỗi | GAP-M | 3 (Gia Huy) | Đã có nhiều paper báo tỷ lệ thô | Thấp | Rẻ | Điều kiện thiết kế |
| Lặp nhiều lần | GAP-D | 5 nêu, 4 giải quyết | Đã giải quyết | Thấp | Rẻ | Thiết kế K = 3 |
| T1 (đồng tiến hóa đối kháng) | GAP-T | 3 | Còn | Có | **Đắt**: phải tự dựng hệ thống hai tác tử; cần dữ liệu lỗi thật hậu-cutoff (GrowingBugs) | Không chọn |
| T2 (test smell) | GAP-M | 3 | Còn | Có | Cần công cụ đo smell (TsDetect, JNose) và tiền đề T1 | Không chọn |
| T4 (đối chứng chéo kiến trúc) | GAP-C | 5 hệ thống | Còn | Có | **Đắt**: phải cài lại 4 hệ thống, chạy cùng backbone | Không chọn |

### 4.2. Lý do chọn G-A

1. **Được nhiều thành viên độc lập tìm ra:** 4/5 người (Khoa, Huyền, Kiệt, Gia Huy) cùng nêu; Toán nêu gap khác vì RQ khác.
2. **Đúng RQ đăng ký, không bị đẩy:** không paper nào làm đủ 4/4 với P là CodeNet (paper gần nhất #61 và #22 mỗi cái khớp 3/4). RQ vẫn đứng vững và gap này mạnh nhất cho RQ, nên theo hướng dẫn giữ nguyên là lựa chọn hợp lệ.
3. **Không bị kéo:** trong các gap còn lại, không gap nào vừa mạnh vừa làm được hơn. Rò rỉ dữ liệu nhiều paper nêu nhưng RQ không lấp được; T1 và T4 đắt và ngoài RQ.
4. **Dạng rẻ của ba loại gap:** đối chứng là prompt một bước (không do người thiết kế), dữ liệu là tập công khai, model dùng qua API, chỉ số tính tự động (biên dịch và chạy), không cần gán nhãn tay.
5. **Khối lượng đo được bằng số:** 100 bài × 2 LLM × 2 điều kiện × 3 lần = 1.200 lượt sinh test; điều kiện hai bước tốn thêm một lượt gọi mỗi lần, tổng khoảng 1.800 lần gọi API. Giờ công và chi phí tiền sẽ ước sau mini-pilot (chưa có số).
6. **Đúng với mọi kết quả (cổng 1):** kết quả hai bước cao hơn, thấp hơn hay không khác biệt đều cho người dùng một quyết định (câu lợi ích ở 2.5).

### 4.3. Điểm yếu phải nói trước

- **Power thấp:** theo tính toán ở `proposal.md` (McNemar chính xác, N = 100), chỉ phát hiện đáng tin được chênh lệch từ khoảng 15 điểm %; paper hợp lệ trong tài liệu (#21, #22) chỉ thấy khoảng 1 đến 3 điểm %. Kết quả "chưa thấy khác biệt" nhiều khả năng xảy ra và chỉ được viết là "chưa thấy khác biệt ở cỡ mẫu này".
- **Rò rỉ dữ liệu:** CodeNet (2021) nhiều khả năng đã nằm trong dữ liệu huấn luyện của cả hai LLM.
- **Gần replication nếu P chung chung:** xem 2.6; phải ghi P là 100 bài CodeNet.
- **Bất đồng về paper gần nhất và về TestForge** (mục 1.2, 2.6) chưa được nhóm chốt.
- **Chưa đối chiếu PDF:** các câu trích và số liệu lấy từ bảng hợp nhất và file thành viên.

### 4.4. Việc cần làm trước khi chốt

1. Cả nhóm đọc lại full-text TestForge (#61), Misguidance Effect (#22), 2SZSP (#25), Does Prompt Engineering Really Impact… (#21) để xác nhận bảng ở 3.2.
2. Kiểm trùng nhóm tác giả cho các paper được đếm ở 3.3.
3. Chốt paper gần nhất và nhãn tính mới trong `rq-validation.md`.
4. Chạy mini-pilot để ước giờ công, chi phí API và độ lệch cặp d.
