# Tổng hợp Đánh giá và Lựa chọn Research Gap: Sinh Unit Test Tự động với LLM

---

## 1. Sàng lọc 5 tập hợp Gap theo bộ tiêu chí chuẩn

Để chọn ra **1 Gap dễ làm và khả thi nhất**, cả 5 phương án được đánh giá qua 4 bộ lọc:
1. Hạn chế chưa được giải quyết với >= 3 paper cùng nêu.
2. Phân loại `GAP-T/M/D/C` & Chi phí thực thi (**Rẻ** vs. **Đắt**).
3. Kiểm tra phản chứng.
4. Khả năng cô lập biến số.

| Phương án | Phân loại & Dạng chi phí (Ước tính giờ) | Kết quả kiểm tra phản chứng & Khả thi | Quyết định |
| :--- | :--- | :--- | :--- |
| **Gap 1** *(Đồng tiến hóa đối kháng Test vs. Mutant)* | `GAP-T/M/D/C` — **Dạng ĐẮT (~160–250 giờ)** | Lập luận học thuật rất sâu nhưng phải tự dựng kiến trúc đa tác tử nhiều vòng, sinh mutant và chạy benchmark lớn (*AdverTest* tốn ~485s/method). Không thỏa tiêu chí "dễ làm nhất". | **LOẠI** |
| **Gap 2** *(Prompt 2 bước vs. 1 bước & so với nền ~36% của R295)* | `GAP-T/D` — **Dạng RẺ (~30–40 giờ)** | Nhánh `GAP-D` mắc lỗi phương pháp luận khi lấy tỷ lệ biên dịch ~36% trên lớp OOP đa phụ thuộc (SBST 2020) để so chéo với bài toán độc lập (`stdin/stdout`). | **LOẠI** |
| **Gap 3** *(Prompt 2 bước vs. 1 bước, ChatGPT vs. Claude trên CodeNet)* | `GAP-T/C/D` — **Dạng RẺ (~30–40 giờ)** | Luận điểm *"thiếu so sánh chéo ChatGPT vs. Claude"* bị **phản chứng trực tiếp** bởi các bài 2025–2026 trong SLR đã chạy song song cả hai họ model. | **LOẠI** |
| **Gap 4** *(Prompt 2 bước vs. 1 bước trên CodeNet + đo tỷ lệ nguyên bản)* | `GAP-T/M` — **Dạng RẺ (~35–45 giờ)** | Thước đo **tỷ lệ compile-and-run nguyên bản (0 vòng sửa lỗi hậu kỳ)** rất sắc bén, nhưng phát biểu Gap A vẫn gộp "thiếu đánh giá ChatGPT/Claude" vào điểm mới chính. | **LẤY THƯỚC ĐO** |
| **Gap 5** *(Bằng chứng mâu thuẫn về bước trung gian + cô lập phụ thuộc trên CodeNet)* | `GAP-C` + `GAP-D/M` — **Dạng RẺ (~35–45 giờ)** | Vượt qua mọi bước **kiểm tra phản chứng** (tự loại ngộ nhận so sánh GPT vs. Claude, thừa nhận thẳng nguy cơ *data leakage* của CodeNet ở mục *Threats to Validity*). | **CHỐT CHỌN** |

---

## 2. Giải thích bản chất: Gap được chọn thực sự đang nói về cái gì?

Hãy hình dung một kỹ sư muốn nhờ AI viết **Unit Test JUnit 5** cho một đoạn code Java bằng 2 cách ra lệnh (prompt):
1. **Prompt 1 bước (Trực tiếp):** Đưa code và yêu cầu *"Hãy viết các test case JUnit 5 cho đoạn code này."*
2. **Prompt 2 bước tách tư duy (`Kịch bản → Mã`):** Lượt 1 yêu cầu AI chỉ liệt kê các kịch bản cần kiểm thử (biên, ngoại lệ, luồng chính) bằng ngôn ngữ tự nhiên; lượt 2 mới dựa vào danh sách kịch bản đó để viết code JUnit 5.

**Gap này chỉ ra 3 nút thắt đang khiến giới nghiên cứu chưa thể kết luận cách nào tốt hơn:**

* **Nút thắt 1 — Bằng chứng về "bước trung gian" đang mâu thuẫn (`GAP-C`):**
  * Bài báo gốc đề xuất kỹ thuật 2 bước (`Kịch bản → Mã`) chỉ đối chứng với công cụ truyền thống (*EvoSuite*) mà **không tự đối chứng với chính nó khi dùng Prompt 1 bước** trên cùng một mô hình LLM.
  * Khi đối chiếu với các nghiên cứu dùng bước trung gian có cấu trúc khác (kế hoạch JSON, đặc tả *docstring*, CoT, cây suy luận), kết quả đối chứng với prompt 1 bước lại **trái ngược nhau**: có bài gần như không chênh lệch (tỷ lệ lỗi biên dịch 20,10% so với 21,30% hoặc $p = 0,346$), có bài lại chênh 30–46 điểm %. Vì vậy, chưa có bằng chứng dứt khoát xem việc tốn gấp đôi lượt gọi API để tách `Kịch bản → Mã` có thực sự làm tăng tỷ lệ code test **biên dịch và chạy được ngay (compile-and-run)** hay không.
* **Nút thắt 2 — Nhiễu từ đồ thị phụ thuộc ngoài lớp trên các dự án OOP lớn (`GAP-D`):**
  * Toàn bộ các phép đối chứng prompt 2 bước vs. 1 bước hiện có đều chạy trên các dự án OOP đa lớp phức tạp (*Defects4J*, *SF110*, *Commons-\**), và **17/33 paper** trong SLR cùng nêu hạn chế về khả năng khái quát hóa ngoài benchmark đã dùng.
  * Trên các dự án đa lớp, lỗi biên dịch chủ yếu do AI thiếu ngữ cảnh về class/thư viện phụ thuộc ngoài file (không biết cách khởi tạo object hoặc dựng mock), khiến lỗi do bản thân cấu trúc prompt bị hòa lẫn hoàn toàn. Chuyển sang tập bài toán thuật toán độc lập (`stdin/stdout`) của **IBM CodeNet** giúp triệt tiêu 100% phụ thuộc ngoài lớp, biến thí nghiệm thành "phòng thí nghiệm sạch" để đo tác động thuần túy của cấu trúc prompt.
* **Nút thắt 3 — Vòng lặp tự sửa lỗi hậu kỳ (*Repair Loop*) che lấp chất lượng sinh thô (`GAP-M`):**
  * Các framework có vòng lặp *Sinh → Chạy thử → Gửi lỗi cho AI sửa lại* tốn gần một nửa tổng thời gian chạy và cứu vãn nhiều test bị lỗi cú pháp ban đầu, làm che mất năng lực sinh nguyên bản của prompt lượt đầu tiên. Do đó, thí nghiệm này đo trực tiếp **tỷ lệ compile-and-run nguyên bản (0 vòng sửa lỗi)**.

---

## 3. Nguồn gốc bài báo (Papers) tạo nên Gap

* **Nhóm tạo nên khoảng trống đối chứng bước trung gian (`GAP-C`):**
  * Bài đề xuất quy trình 2 bước `Scenario → Code` (`N1` / `R086` / `R091`) — chỉ đối chứng với *EvoSuite* mà thiếu nhóm đối chứng prompt 1 bước trên cùng LLM.
  * *Evaluating and Mitigating the Misguidance Effect of Buggy Code in LLM-Generated Unit Tests* (ISSTA 2026, `N2`) — dùng đặc tả *docstring* trung gian, báo cáo tỷ lệ lỗi biên dịch tương đương giữa các cấu hình (20,10% vs. 21,30%).
  * *SCOUT: A Scenario-Guided Unit Test Generation Tool for Compact Open-Source LLMs* (R322, SPLASH 2026), *Reference-Based Retrieval-Augmented Unit Test Generation* (`RefTest`, R048 — tách quy trình theo *Given–When–Then*), *ConUT* (ISSTA 2026 — dùng mẫu cấu hình trung gian), *CATGen* (ISSTA 2026 — dùng khung lớp trung gian), cùng các bài dùng bước trung gian khác (`R037` kế hoạch JSON, `R058` cây suy luận, `R068` CoT, `S05`).
* **Nhóm chứng minh nhiễu phụ thuộc ngoài lớp & vòng lặp sửa lỗi (`GAP-D` & `GAP-M`):**
  * **17/33 paper** nêu hạn chế khái quát hóa benchmark (`R023`, `R058`, `S20`, `R035`, `R037`, `R013`, `R059`, `R032`, `R068`, `S12`, `S13`, `S19`, `S10`, `R067`, `S07`, `R039`, `N2`), trong đó `R039` chỉ rõ lỗi biên dịch do không dựng được mock phụ thuộc ngoài lớp.
  * Nhóm paper phân tích ảnh hưởng của vòng lặp sửa lỗi hậu kỳ và thiếu ngữ cảnh phụ thuộc ngoài lớp lên tỷ lệ biên dịch và chi phí (`R047`, `R079`, `R107`, *DEHALL* FSE 2026, *LSPRAG* R055 ICSE 2026, *Context Matters* R206).
* **Nhóm phản chứng biến mô hình (để định vị ChatGPT & Claude là biến kiểm chứng tính nhất quán):**
  * `R032` (GPT-5, GPT-5 mini, Claude Sonnet 4.5), `S05` (GPT-4o, GPT-5, Claude Sonnet 4.5), `R067` (gpt-5.1-codex-max, claude-sonnet-4-5), `S19` (GPT-4-Turbo, Claude-3.5-Sonnet), `N2` (11 LLM có Claude 4 Sonnet).

---

## 4. Lợi ích nếu lấp Gap ("Vì sao làm gap này?")

* **Người dùng hưởng lợi cụ thể:** Sinh viên Kỹ thuật phần mềm và các kỹ sư kiểm thử đang thiết kế quy trình (*pipeline*) sinh unit test JUnit 5 tự động ở giai đoạn sinh thô (không tích hợp vòng lặp sửa lỗi hậu kỳ tốn kém).
* **Hậu quả nếu không lấp Gap:** Người thiết kế quy trình không có căn cứ thực nghiệm đáng tin cậy để quyết định nên tách quy trình nhắc thành 2 lượt gọi API (`Kịch bản → Mã`) hay chỉ dùng prompt 1 lượt trực tiếp, vì bằng chứng hiện tại vừa mâu thuẫn nhau vừa bị nhiễu bởi lỗi phụ thuộc ngoài lớp trên các dự án OOP lớn.
* **Giá trị hành động đúng với mọi kịch bản kết quả:**
  * *Nếu prompt 2 bước đạt tỷ lệ compile-and-run nguyên bản cao hơn có ý nghĩa thống kê:* Kỹ sư có cơ sở triển khai luồng `Kịch bản → Mã` để giảm lỗi biên dịch/thực thi ngay từ lượt sinh đầu tiên, tiết kiệm chi phí token và độ trễ cho khâu sửa lỗi về sau.
  * *Nếu prompt 2 bước thấp hơn hoặc không tạo khác biệt rõ rệt:* Kỹ sư có căn cứ giữ nguyên prompt 1 bước trực tiếp nhằm cắt giảm một nửa số lượt gọi API và thời gian phản hồi mà không làm giảm hiệu quả sinh test.

---
