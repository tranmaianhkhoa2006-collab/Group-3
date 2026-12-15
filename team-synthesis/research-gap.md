## Phần 1: Đánh giá đủ 5 Gap bạn đã đưa ra & Lý do chọn/loại

### 1. Gap 1 — Hệ thống đồng tiến hóa đối kháng sinh Test vs. Mutant (`AdverTest`, `UAgent`)
- **Gồm 4 tiểu mục:** Tích hợp tầng ràng buộc đặc tả chống *Misguidance Effect* (`GAP-T`); đo *Test Smells* qua nhiều vòng lặp đối kháng (`GAP-M`); đánh giá đa ngôn ngữ/Java 17+ hậu-cutoff (`GAP-D`); đối chứng chéo các mô hình đồng tiến hóa trên cùng ngân sách (`GAP-C`).
- **Lý do đánh giá:** Đây là nhóm gap thuộc **dạng đắt (160–250 giờ)**. Bạn phải tự xây dựng hoặc cài đặt lại toàn bộ kiến trúc đa tác tử đối kháng nhiều vòng (*Test Agent* vs. *Mutant Agent*), sinh mutant trên từng dòng mã và chạy hàng loạt vòng lặp tốn kém tài nguyên/API (như `AdverTest` mất ~485s/method). Không phù hợp tiêu chí "dễ làm nhất".

### 2. Gap 2 — Đối chứng Prompt 2 bước (A: `GAP-T`) & Dữ liệu bài toán độc lập IBM CodeNet (B: `GAP-D`)
- **Nội dung:** So sánh trực tiếp prompt 2 bước (Kịch bản $\rightarrow$ Mã, không vòng lặp sửa lỗi) với prompt 1 bước trực tiếp trên 100 bài toán Java dạng `stdin`/`stdout` của IBM CodeNet; đồng thời đối chiếu với mức nền biên dịch ~36% của R295 trên SBST 2020.
- **Lý do đánh giá:** Thuộc **dạng rẻ (~30–40 giờ)** vì dùng dataset công khai (IBM CodeNet) và đối chứng có sẵn (prompt 1 bước). Tuy nhiên, tiểu mục B (`GAP-D`) có điểm yếu phương pháp luận: đem tỷ lệ biên dịch ~36% của R295 (chạy trên lớp OOP đa phụ thuộc của SBST 2020) để so sánh chéo với bài toán thuật toán độc lập (`stdin`/`stdout`) là khập khiễng về môi trường thực nghiệm.

### 3. Gap 3 — Đối chứng Prompt 2 bước vs. 1 bước, so sánh ChatGPT vs. Claude, và cô lập nhiễu phụ thuộc trên IBM CodeNet
- **Nội dung:** Tách bạch tác động của bước trung gian kịch bản (`GAP-C`), so sánh song song hai họ LLM thương mại ChatGPT và Claude, và dùng IBM CodeNet để loại bỏ nhiễu từ lỗi thiếu ngữ cảnh phụ thuộc ngoài lớp (`cannot find symbol`).
- **Lý do đánh giá:** Ý cô lập nhiễu phụ thuộc trên IBM CodeNet rất sắc bén và rẻ, nhưng **ý "thiếu so sánh chéo giữa ChatGPT và Claude" đã bị phản chứng** bởi chính dữ liệu trong Gap 5 (nhiều nghiên cứu gần đây đã đánh giá song song cả GPT và Claude Sonnet trên cùng bộ benchmark). Nếu giữ luận điểm này sẽ bị bắt bẻ về tính mới.

### 4. Gap 4 — Đối chứng ChatGPT & Claude dùng Prompt 2 bước vs. 1 bước trên IBM CodeNet (Gap A: `GAP-T`) & Đo tỷ lệ biên dịch nguyên bản không sửa lỗi hậu kỳ (Gap B: `GAP-M`)
- **Nội dung:** Tập trung vào hai mảnh ghép rẻ và đo được tự động:
  - **(A)** So sánh prompt 2 bước (*Scenario* $\rightarrow$ *Code*) với prompt 1 bước trên tập IBM CodeNet.
  - **(B)** Đo tỷ lệ *compile-and-run* nguyên bản **trước mọi bước sửa lỗi hậu kỳ** để tách bạch hiệu quả thuần túy của prompt.
- **Lý do đánh giá:** Cực kỳ khả thi và chặt chẽ về mặt đo lường (Gap B giải quyết đúng nhược điểm các bài trước bị vòng lặp sửa lỗi che lấp hiệu quả của prompt). Điểm duy nhất cần tinh chỉnh là hạ vai trò của việc so sánh "ChatGPT vs. Claude" từ *điểm mới chính* xuống thành *biến kiểm tra tính nhất quán qua hai họ mô hình* (như Gap 5 đã lưu ý).

### 5. Gap 5 — Bằng chứng mâu thuẫn về Prompt có bước trung gian (`GAP-C` / `GAP-T`) & Thiếu kiểm chứng trên bài toán độc lập IBM CodeNet (`GAP-D`)
- **Nội dung:** Chỉ ra 3 điểm:
  1. Chưa có đối chứng trực tiếp giữa *Kịch bản* $\rightarrow$ *Mã* và *1 bước*, trong khi các dạng trung gian gần nhất (kế hoạch JSON, docstring, CoT) cho kết quả mâu thuẫn từ "không khác biệt" ($p=0.346$) đến "chênh 30–46 điểm %".
  2. 17/33 paper đều đánh giá trên dự án phụ thuộc phức tạp, chưa bài nào dùng bài toán độc lập `stdin`/`stdout` của IBM CodeNet để tách lỗi cấu trúc prompt khỏi lỗi thiếu ngữ cảnh/mock.
  3. Chủ động loại bỏ luận điểm giả "chưa so ChatGPT với Claude" và thừa nhận thẳng nguy cơ rò rỉ dữ liệu của CodeNet (2021) ở mục *Threats to Validity*.
- **Lý do đánh giá:** Đây là bản phát biểu **chín muồi nhất về mặt phản chứng khoa học**, đã tự loại bỏ các lỗ hổng của Gap 2, 3, 4 và giữ trọn vẹn chi phí ở mức **dạng rẻ**.

---

## Phần 2: Chọn ra 1 Gap duy nhất & Dẫn chứng thuyết phục nhất

Từ 5 Gap trên, lựa chọn tối ưu và dễ làm nhất là **Gap 5** (kết hợp với thước đo *compile-and-run nguyên bản không sửa lỗi hậu kỳ* từ **Gap 4 — Gap B**).

### 4 dẫn chứng thuyết phục nhất vì sao chọn Gap 5 (tích hợp thước đo Gap 4)

1. **Vượt qua trọn vẹn bài kiểm tra phản chứng (Falsification Gate):**
   - **Chống phản chứng về "tính mới của cặp mô hình":** Trong sổ tay, các nghiên cứu thực nghiệm mới nhất đã đối chiếu song song tới 11–13 cấu hình mô hình gồm cả họ GPT (`GPT-4.1`, `GPT-o4-mini`) và Claude (`Claude 4 Sonnet`). Gap 5 là phương án duy nhất **chủ động nhận diện và loại bỏ** cái bẫy "chưa ai so ChatGPT với Claude", đưa 2 mô hình này về đúng vai trò kiểm chứng độ ổn định kết quả (*robustness across model families*).
   - **Chống phản chứng về "kết quả đã rõ ràng":** Các nghiên cứu dùng bước trung gian gần nhất cho kết quả trái ngược hoàn toàn (từ chênh lệch không có ý nghĩa thống kê đến cải thiện mạnh), chứng minh câu hỏi *"bước kịch bản trung gian có thực sự tăng tỷ lệ biên dịch/chạy được hay không"* vẫn là một khoảng trống thực chứng chưa ngã ngũ.

2. **Cô lập hoàn toàn biến gây nhiễu "Ảo giác ngoại sinh" (*Extrinsic Hallucination*):**
   - Các nghiên cứu thực nghiệm trên dự án Java đa lớp (như `DEHALL`, `CATGen`, `ChatUniTest + ECR`) chứng minh rằng **49,03% đến >80% lỗi biên dịch** của LLM bắt nguồn từ *Undefined Symbols* và thiếu ngữ cảnh phụ thuộc chéo file/dependency bên ngoài.
   - Tập bài toán thuật toán độc lập (`stdin`/`stdout`) của **IBM CodeNet** triệt tiêu hoàn toàn đồ thị phụ thuộc ngoài lớp, giúp cô lập 100% tác động thuần túy của cấu trúc prompt (*2 bước* vs. *1 bước*) lên năng lực sinh mã JUnit 5 hợp lệ.

3. **Tách bạch hiệu quả sinh thô khỏi hiệu ứng che lấp của vòng lặp sửa lỗi (*Repair Loop*):**
   - Dữ liệu thực nghiệm trong sổ tay từ `LSPRAG` cho thấy giai đoạn sửa lỗi hậu kỳ (`LLM FIX`) tiêu tốn thời gian gần tương đương giai đoạn sinh ban đầu (`9.351 ms` so với `11.433 ms` trên Java), và các vòng lặp sửa lỗi thường che lấp chất lượng thực sự của lượt sinh đầu tiên.
   - Việc đo trực tiếp tỷ lệ **compile-and-run nguyên bản (không sửa lỗi hậu kỳ)** giúp trả lời dứt khoát bài toán kinh tế kỹ thuật: liệu bỏ ra gấp đôi lượt gọi API cho prompt 2 bước có xứng đáng để giảm lỗi ngay từ đầu hay không.

4. **Chi phí thực thi thấp nhất & Khả năng tự động hóa 100% (Dạng rẻ):**
   - **Không tốn giờ tạo dữ liệu:** 100 bài toán Java từ IBM CodeNet là dữ liệu công khai, cấu trúc đồng nhất (`Main.java` đọc `stdin`, xuất `stdout`).
   - **Không tốn giờ cài công cụ nặng:** Không cần cấu hình `EvoSuite` (vốn bị kẹt ở Java 8/JUnit 4 và thất bại trên nhiều dự án hiện đại). Nhóm đối chứng chính là **prompt 1 bước** trên cùng LLM.
   - **Xác minh tự động hoàn toàn:** Toàn bộ quá trình gọi API, biên dịch bằng `javac` và chạy JUnit 5 thực hiện bằng script tự động, không tốn công gán nhãn thủ công, đảm bảo hoàn thành gọn trong khoảng **25–40 giờ** với độ lặp lại (*reproducibility*) tuyệt đối.