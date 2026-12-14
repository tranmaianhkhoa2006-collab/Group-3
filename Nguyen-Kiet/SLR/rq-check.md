# Xác Định Research Gap 

> **RQ ban đầu của nhóm:** *"Trên 100 bài toán Java thuộc IBM CodeNet, test JUnit 5 do ChatGPT và Claude sinh bằng prompt hai bước (kịch bản rồi mã) có tỷ lệ biên dịch và chạy được cao hơn prompt một bước trực tiếp không?"*

---

## 1. Bảng Gap (Tổng Hợp Trên $N = 38$ Paper `INCLUDE`)

| Hạn chế  | PaperID nêu | Paper đã giải quyết | Còn lại | Kết luận |
| :--- | :--- | :--- | :---: | :--- |
| **Chưa đối chứng trực tiếp prompt 2 bước (kịch bản $\rightarrow$ mã JUnit 5, không sửa lỗi lặp) với prompt 1 bước trên cùng LLM** | `R295` (Mục 6: mới so với EvoSuite); `R001` (Mục 6.1–6.2: tách `ChatTester-Ite` nhưng gắn vòng sửa lỗi 10 vòng); `R157` (Mục 6 & 8: single-pass mới thử ZSL/OSL/FSL/PoT/CoC) | Không có | **3** | **Gap mạnh, `GAP-T`** |
| **Chưa đánh giá trên bài toán Java đọc `stdin` và ghi `stdout` (IBM CodeNet)** | `R295` (Abstract & Mục 6: OOP SBST 2020); `R157` (Mục 8: 16 lớp OOP *low coupling*); `R094` (Mục V: hệ thống 25 lớp OOP); `R179` (Mục 4–5: hàm độc lập HumanEvalJava/LeetCode) | Không có | **4** *(0/38 bài dùng CodeNet)* | **Gap mạnh, `GAP-D`** |
| **Đo tỷ lệ biên dịch & chạy được khi tách khỏi vòng sửa lỗi lặp** | `R001`, `R007`, `R128`, `R234` | `R064`, `R112`, `R157` (TSER), `R205` | **0** | **Đã giải quyết, gạch** |
| **Thử nghiệm song song đa mô hình (cả ChatGPT & Claude)** | `R295` (Mistral 7B), `R248` (Mục 5.4), `R276` (Codestral-2501) | `R064`, `R121`, `R156`, `R264` | **0** | **Đã giải quyết, gạch** |
| **Lặp nhiều lần để kiểm soát tính bất định ở `temperature = 0`** | `R128` (chạy 1 lần) | `R157` (5 lần), `R210` (10 lần), `R276` (10 lần), `R323` (10 lần) | **0** | **Đã giải quyết, gạch** |
---

## 2. Ghi Gap Cho Hợp Lệ & Viết RQ Cho Từng Gap

| Gap | Phát biểu gap (đủ 5 điều kiện) | RQ lấp gap (đủ P/I/C/O, 1 RQ = 1 gap) | Khác RQ ban đầu |
| :--- | :--- | :--- | :--- |
| **`A (GAP-T)`**<br>*(Gap khớp RQ ban đầu)* | *"Trong 38 paper đã xem xét, 3 paper (`R295`, `R001`, `R157`) cùng nêu hạn chế về việc chưa tách bạch và đối chứng trực tiếp prompt hai bước (kịch bản $\rightarrow$ mã JUnit 5, không dùng vòng sửa lỗi lặp) với prompt một bước trực tiếp trên cùng mô hình ngôn ngữ lớn; không paper nào trong bảng giải quyết điều đó (trong phạm vi tài liệu đã tìm)."*<br>• **Trích nguyên văn:** `R295` (Mục 6): *"challenges remain, notably the rate of non-compilable tests and sensitivity to prompt design"*; `R157` (Mục 8): *"single-pass generation scenario without iterative refinement"*. | *"Trên 100 bài toán Java thuộc IBM CodeNet, test JUnit 5 do ChatGPT và Claude sinh bằng prompt hai bước (kịch bản rồi mã) có tỷ lệ biên dịch và chạy được cao hơn prompt một bước trực tiếp không?"* | Không khác *(đây là RQ ban đầu)* |
| **`B (GAP-D)`**<br>*(RQ nháp để chấm khả thi ở Bước 3)* | *"Trong 38 paper đã xem xét, 4 paper tiêu biểu (`R295`, `R157`, `R094`, `R179`) cùng nêu phạm vi dữ liệu chỉ dừng ở các lớp OOP hoặc hàm Java độc lập (SBST 2020, Defects4J, HumanEvalJava), chưa đánh giá trên bài toán Java dạng lớp `Main` đọc `stdin` và ghi `stdout` như IBM CodeNet; không paper nào trong bảng giải quyết điều đó (trong phạm vi tài liệu đã tìm)."*<br>• **Trích nguyên văn:** `R157` (Mục 8): *"16 Java classes with low method-level coupling"*; `R094` (Mục V): *"a 25-class Java system"*. | *"Trên 100 bài toán Java dạng lớp `Main` đọc `stdin`/ghi `stdout` từ IBM CodeNet, test JUnit 5 do ChatGPT và Claude sinh bằng prompt hai bước (kịch bản rồi mã) đạt tỷ lệ biên dịch và chạy được khác mức nền ~36% của `R295` (trên OOP SBST 2020) bao nhiêu?"* | Khác ở **C** (lấy mức nền biên dịch ~36% của `R295` trên SBST 2020 làm đối chứng thay vì prompt 1 bước trực tiếp); **P**, **I** và **O** giữ nguyên. |

---

## 3. Lợi Ích Nếu Lấp Gap (Đủ 4 Điều Kiện Theo Mẫu)

* **Gap A (`GAP-T`):**
  > *"Nhóm muốn biết trên 100 bài toán Java thuộc IBM CodeNet, test JUnit 5 do ChatGPT và Claude sinh bằng prompt hai bước (kịch bản rồi mã) có tỷ lệ biên dịch và chạy được cao hơn prompt một bước trực tiếp không, để giúp các kỹ sư kiểm thử và người thiết kế prompt sinh unit test Java (không dùng vòng lặp sửa lỗi) quyết định có cần bước trung gian lập kịch bản cho bài toán xử lý `stdin`/`stdout` hay không — điều hiện nay họ chưa có căn cứ vì 3 paper (`R295`, `R001`, `R157`) chưa đối chứng trực tiếp hai cấu trúc prompt này trên cùng LLM. Nếu kiểm định McNemar cho thấy prompt hai bước đạt tỷ lệ biên dịch và chạy được cao hơn vượt ngưỡng chốt sau pilot, họ có cơ sở áp dụng quy trình sinh kịch bản trước khi sinh mã để giảm test lỗi ngay từ lượt đầu; nếu prompt một bước cao hơn hoặc tương đương, họ có thể bỏ bước trung gian để tiết kiệm một lượt gọi API; và nếu chưa thấy khác biệt có ý nghĩa thống kê, khoảng tin cậy Wilson sẽ cho biết biên độ bất định để quyết định giữ nguyên prompt một bước hay tăng cỡ mẫu trước khi thay đổi quy trình."*

* **Gap B (`GAP-D`):**
  > *"Nhóm muốn biết khi chuyển sang 100 bài toán Java dạng lớp `Main` đọc `stdin`/ghi `stdout` từ IBM CodeNet, test JUnit 5 sinh bằng prompt hai bước đạt tỷ lệ biên dịch và chạy được khác mức nền ~36% của `R295` (trên OOP SBST 2020) bao nhiêu, để giúp nhóm phát triển bộ kiểm thử cho bài toán thuật toán/CLI Java ước lượng độ tin cậy biên dịch thực tế khi loại bỏ nhiễu phụ thuộc liên lớp — điều hiện nay họ chưa có căn cứ vì 4 paper (`R295`, `R157`, `R094`, `R179`) chỉ thử trên lớp OOP hoặc hàm độc lập không xử lý I/O chuẩn. Nếu tỷ lệ biên dịch và chạy được cao hơn rõ so với mức nền OOP, họ có cơ sở dùng trực tiếp prompt hai bước cho bài toán độc lập; nếu thấp hơn hoặc tương đương do lỗi thiết lập `System.setIn`/`System.setOut`, họ biết cần bổ sung mẫu harness I/O vào prompt; và nếu chưa thấy khác biệt rõ, khoảng tin cậy Wilson sẽ cho biết có cần mở rộng cỡ mẫu bài toán `stdin`/`stdout` trước khi kết luận hay không."*

---

## 4. Paper Gần Nhất & Bảng Căn Hàng PICO

* **Paper gần nhất:** **`R295`** (Diop et al., 2025 — *From Scenario to Code: Structured Prompting for LLM-Based Unit Test Generation*) vì trùng trực tiếp cơ chế **I** 

| Thành phần PICO | Paper gần nhất (`R295`, 2025) | RQ của nhóm (Gap A) | Khác ở đâu & Căn cứ |
| :--- | :--- | :--- | :--- |
| **P** | Các lớp OOP Java thuộc bộ **SBST 2020**, sinh test JUnit 5 | 100 lời giải Java dạng lớp `Main` (`stdin`/`stdout`) từ IBM CodeNet, sinh test JUnit 5 | Đổi (`GAP-D`): Cô lập biến nhiễu phụ thuộc liên lớp; **4/38 paper** (`R295`, `R157`, `R094`, `R179`) chưa thử trên bài toán `stdin/stdout` (0/38 bài dùng CodeNet). |
| **I** | Prompt 2 bước zero-shot (kịch bản $\rightarrow$ mã JUnit 5, không sửa lỗi lặp) | = *(Prompt 2 bước: kịch bản $\rightarrow$ mã JUnit 5, `temperature=0`, không sửa lỗi lặp)* | Giữ nguyên (`=`). |
| **C** | EvoSuite** (trên Mistral 7B; không có đối chứng 1 bước cùng LLM) | Prompt một bước trực tiếp trên cùng ChatGPT và Claude | Đổi kéo theo (`GAP-T`): Cần đối chứng cùng LLM để tách riêng tác động của bước trung gian kịch bản (3/38 paper: `R295`, `R001`, `R157`). |
| **O** | Line Coverage, Branch Coverage, Mutation Score *(Mục 5.2 có ghi nhận ~64% test không biên dịch được)* | Tỷ lệ biên dịch và chạy được (*compile-and-run rate*) | Đổi trực tiếp từ hạn chế của `R295`: Mục 5.2 & Mục 6 của `R295` nêu *"approximately 64% of the generated tests failed to compile"* nhưng chưa lấy đây làm thước đo đối chứng chính. |

> Đọc bảng & Nhãn tính mới: So với `R295`, RQ giữ nguyên **`I` (`=`)** và đổi **`P`**, **`C`** (kéo theo), **`O`** (3 yếu tố khác $\rightarrow$ nhãn Mới / New theo quy tắc đếm của bảng căn hàng; hoặc nếu tính `O` đã được `R295` báo cáo sẵn tỷ lệ không biên dịch tại Mục 5.2 nên chỉ đổi 2 yếu tố chính có lý do kéo theo $\rightarrow$ nhãn Mở rộng / Extension). Nhóm chốt 1 nhãn thống nhất với giảng viên trước khi khóa `proposal.md`.
