# Research Gap (Cá nhân) — SP27-W5-03

- **Nhóm:** 3 (lớp BL3W) · **RQ:** SP27-W5-03 (extension)
- **Phạm vi nguồn cá nhân:** 28 paper `INCLUDE` trong `evidence-table.md` (25 paper từ phễu tìm kiếm chính trên Google Scholar và 3 paper từ snowballing trên Semantic Scholar)
- **RQ mục tiêu:** Trên 100 bài Java của IBM CodeNet, test JUnit 5 do ChatGPT và Claude sinh bằng prompt hai bước (kịch bản rồi mã) có tỷ lệ biên dịch và chạy được cao hơn prompt một bước trực tiếp không?

---

## 1. Tổng quan hiện trạng từ SLR cá nhân (28 paper `INCLUDE`)

Qua tổng hợp 28 nghiên cứu `INCLUDE` từ nguồn tìm kiếm cá nhân, hướng tiếp cận dựa trên **kỹ thuật prompting có cấu trúc hoặc phân rã theo bước** cho thấy tiềm năng rõ rệt trong sinh unit test Java bằng LLM, nhưng vẫn tồn tại nút thắt lớn ở khả năng biên dịch và thực thi:

- **Chia pha kịch bản → mã (Scenario-to-Code):** Nghiên cứu **R091** (Diop et al., 2025) đề xuất chiến lược *Two-Step Zero-Shot Prompting (2SZSP)* gồm bước 1 sinh kịch bản kiểm thử và bước 2 sinh mã test, đạt mutation score (41,3%) cao hơn EvoSuite (30,8%) trên 70 lớp Java từ SBST 2020.
- **Nút thắt về khả năng biên dịch và chạy được:** Dù có tiềm năng về độ phủ hoặc đột biến, tỷ lệ test sinh ra bị lỗi biên dịch hoặc không hợp lệ vẫn rất cao. **R175** (Ouédraogo et al., 2026) khảo sát 5 kỹ thuật prompt (ZSL, FSL, CoT, ToT, GToT) trên 4 LLM và ghi nhận tỷ lệ biên dịch thành công ở hầu hết cấu hình đều **dưới 10%** (cao nhất là GPT-3.5 + GToT đạt 9,67% trên SF110 và 6,76% trên Defects4J). Tương tự, **R091** ghi nhận khoảng **64%** test sinh ra từ prompt hai bước vẫn không biên dịch được hoặc không hợp lệ.

---

## 2. Các khoảng trống nghiên cứu (Research Gaps)

Đối chiếu trực tiếp với các paper nền trong SLR cá nhân, 3 khoảng trống cốt lõi sau đây chưa được giải quyết đầy đủ:

1. **Thiếu đối chứng trực tiếp giữa Prompt 2 bước (Kịch bản → Mã) và Prompt 1 bước:**  
   **R091** chỉ đối chiếu phương pháp 2 bước với công cụ SBST truyền thống (EvoSuite) mà **không có nhóm đối chứng prompt một bước** trên cùng mô hình. Do đó, chưa có bằng chứng thực nghiệm tách bạch được liệu bước trung gian sinh kịch bản có thực sự làm tăng tỷ lệ biên dịch và chạy được so với cách hỏi trực tiếp hay không.
2. **Thiếu so sánh chéo trên các LLM thương mại thế hệ mới:**  
   Phần lớn nghiên cứu trong SLR chỉ thử nghiệm chiến lược prompt trên **một LLM duy nhất** hoặc các mô hình cũ/cỡ nhỏ (ví dụ: **R091** chỉ dùng Mistral 7B; **R084** chỉ dùng GPT-3.5-Turbo; **R220** chỉ dùng DeepSeek-V2.5; **R304** chỉ dùng GPT-4 Turbo). Trong khi đó, **R175** chỉ ra hiệu quả của cùng một kỹ thuật prompt biến động đáng kể tùy theo mô hình. Chưa có nghiên cứu đối chiếu song song hai họ LLM thương mại phổ biến hiện nay là **ChatGPT** và **Claude** cho chiến lược prompt hai bước.
3. **Nhiễu từ phụ thuộc ngoài lớp ở các benchmark đa dự án:**  
   Nhiều nghiên cứu (như **R175, R185, R238**) sử dụng Defects4J hoặc các dự án công nghiệp có đồ thị phụ thuộc phức tạp, khiến lỗi thiếu ngữ cảnh (như `cannot find symbol` chiếm 84,21% trên Defects4J và 86,47% trên CMD ở **R175**) dễ hòa lẫn với lỗi do bản thân cấu trúc prompt. Việc sử dụng tập bài toán thuật toán độc lập (`stdin/stdout`) từ **IBM CodeNet** giúp cô lập tác động thuần túy của chiến lược prompt lên khả năng sinh test JUnit 5 hợp lệ.

---

## 3. Ánh xạ PICO sơ bộ (đầu vào cho bước gộp nhóm)

| Yếu tố PICO | Thiết kế trong `SP27-W5-03` | Căn cứ từ SLR cá nhân | Khoảng trống cần kiểm chứng |
|---|---|---|---|
| **P** (Population) | 100 bài toán Java độc lập từ **IBM CodeNet** | Các bài dùng benchmark độc lập như HumanEvalJava, LeetCodeJava (**R058, R177, R324**) | Chưa có thực nghiệm chuẩn hóa JUnit 5 trên tập bài toán `stdin/stdout` của IBM CodeNet |
| **I** (Intervention) | **Prompt hai bước** (kịch bản → mã) trên **ChatGPT** và **Claude** (`temperature = 0`) | **R091** (2SZSP trên Mistral 7B); **R175** (5 kỹ thuật prompt trên 4 LLM) | Chưa kiểm chứng hiệu quả tách pha kịch bản → mã trên cặp **ChatGPT & Claude** |
| **C** (Comparison) | **Prompt một bước trực tiếp** trên cùng 2 LLM và 100 bài | **R084, R175** (đánh giá biến thể prompt 1 bước); **R091** thiếu đối chứng 1 bước | Chưa có so sánh ghép cặp trực tiếp **1 bước vs. 2 bước** cho kỹ thuật sinh kịch bản |
| **O** (Outcome) | **Tỷ lệ unit test biên dịch và chạy được** | **R175, R177, R179, R201, R220, R238** đều lấy tỷ lệ biên dịch/thực thi làm thước đo nền | Tỷ lệ biên dịch ở **R091** (~36%) và **R175** (<10%) còn thấp; cần chốt ngưỡng $\theta$ qua **mini-pilot 5–10 mẫu** |

---

## 4. Tuyên bố lấp đầy khoảng trống (Gap Statement)

> Để kiểm chứng khoảng trống trên, nghiên cứu tiến hành thử nghiệm trên cùng **100 bài toán Java của IBM CodeNet**. Mỗi bài sẽ được sinh unit test JUnit 5 theo hai cách: **prompt một bước** (viết thẳng mã test) và **prompt hai bước** (lên kịch bản test trước rồi mới viết mã), thực hiện song song trên cả **ChatGPT** và **Claude**. Thử nghiệm được chạy lặp **3 lần** với cấu hình ổn định (`temperature = 0`), sau đó đo **tỷ lệ test biên dịch và chạy được** rồi kiểm tra độ tin cậy bằng thống kê để kết luận xem cách chia 2 bước có thực sự hiệu quả hơn cách làm trực tiếp hay không.

---

## 5. Phạm vi & Lưu ý cho bước gộp nhóm / *Threats to Validity*

- **Giới hạn nguồn cá nhân:** Các khoảng trống trên được rút ra từ **1 nguồn tìm kiếm cá nhân** (Google Scholar, kèm snowballing trên Semantic Scholar — không đếm vào PRISMA nhóm) và sẽ được đối chiếu, bổ sung khi gộp đủ **ít nhất 3 cơ sở dữ liệu** cùng các thành viên khác trong nhóm (`evidence-table-merged.md`, `rq-evidence-map.md`).
- **Chất lượng phát hiện lỗi:** Như **R305** và **R324** đã chỉ ra, việc test biên dịch và chạy pass chưa đảm bảo năng lực phát hiện lỗi (mutation score). Do `pom.xml` của dự án đã cấu hình sẵn PITest, việc đo bổ sung *mutation score* trên các test chạy thành công được đề xuất là bước mở rộng tiếp theo sau khi hoàn thành RQ chính.
