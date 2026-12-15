# Tiêu chí chọn và loại paper (IC/EC) — Nhóm 3

**Học phần:** SWT301 · **Nguồn:** `IC-EC/IC_EC_criteria.xlsx` (sheet `IC-EC` và `Decision-rule`)

Tài liệu quy định các tiêu chí đưa vào (Inclusion Criteria, IC) và tiêu chí loại (Exclusion Criteria, EC) dùng để sàng lọc paper trong quá trình tổng quan tài liệu có hệ thống (SLR).

## 1. Tiêu chí đưa vào (IC)

| Mã | Tiêu chí | Nội dung gốc (tiếng Anh) |
|---|---|---|
| IC-L | Ngôn ngữ | Paper is written in English |
| IC-T | Loại ấn phẩm | Published in a conference or journal (not a blog, thesis, or unpublished preprint) |
| IC-E | Có kết quả định lượng | Contains at least one numerical result in a Table or Figure |
| IC-Y | Năm xuất bản | Published in 2022 or later (year of the peer-reviewed version, not the arXiv date) |
| IC-P | Bài toán | Automatic generate executable unit tests (test methods or test classes) for Java source code |
| IC-I | Can thiệp (công cụ) | Uses a pre-trained generative LLM to generate the unit tests, and reports the prompt design |

**Diễn giải**

- **IC-L:** paper được viết bằng tiếng Anh.
- **IC-T:** paper được công bố tại hội nghị hoặc tạp chí; không chấp nhận blog, luận văn (thesis) hoặc preprint chưa công bố.
- **IC-E:** paper có ít nhất một kết quả bằng số trong bảng (Table) hoặc hình (Figure).
- **IC-Y:** paper được công bố từ năm 2022 trở đi. Năm được tính theo bản đã phản biện (peer-reviewed), không tính theo ngày đăng arXiv. Lý do: sinh test bằng LLM xuất hiện từ năm 2022 (ChatGPT tháng 11/2022, Claude năm 2023); các nghiên cứu LLM trước đó, ví dụ Codex năm 2021, nằm ngoài phạm vi.
- **IC-P:** paper sinh tự động các unit test có thể thực thi (test method hoặc test class) cho mã nguồn Java (chương trình, hàm hoặc lớp). Chấp nhận mọi dataset và mọi phiên bản JUnit.
- **IC-I:** paper sử dụng LLM sinh được huấn luyện trước (ví dụ GPT-3.5/4, Claude, Gemini, Llama/Code Llama, StarCoder, DeepSeek-Coder, Codex) để sinh unit test, đồng thời trình bày thiết kế prompt (mẫu hoặc ví dụ trong paper, phụ lục hoặc replication package). Thiết kế prompt cần được xác định là một bước, nhiều bước, hoặc dùng sản phẩm trung gian (test scenario, test plan, chain-of-thought, test description).

## 2. Tiêu chí loại (EC)

| Mã | Tiêu chí | Nội dung gốc (tiếng Anh) |
|---|---|---|
| EC-D | Trùng lặp | Duplicate of a paper already in the set |
| EC-A | Không truy cập được | Full text could not be obtained after trying all the methods (Unpaywall, Sci-Hub,...) |
| EC-S | Quá ngắn | Fewer than 4 pages (abstract, poster) |
| EC-N | Không có đánh giá thực nghiệm | No empirical evaluation (vision paper, tutorial) |
| EC-O | Unit test chỉ là phương tiện | Mention code generation, code completion, program repair, or debugging, and unit tests appear only as a means to validate generated code or patches (not as the generated artifact) |

**Diễn giải**

- **EC-D:** paper trùng với một paper đã có trong tập.
- **EC-A:** không lấy được toàn văn sau khi đã thử mọi cách (Unpaywall, Sci-Hub, …).
- **EC-S:** paper ngắn hơn 4 trang (abstract, poster).
- **EC-N:** paper không có đánh giá thực nghiệm (vision paper, tutorial).
- **EC-O:** paper đề cập sinh mã, hoàn thành mã, sửa chương trình hoặc gỡ lỗi, và unit test chỉ xuất hiện như phương tiện kiểm tra mã hoặc bản vá được sinh ra, không phải sản phẩm được sinh.

## 3. Quy tắc quyết định

Mỗi IC được đánh giá theo ba mức: **Y** (đáp ứng), **N** (rõ ràng không đáp ứng), **?** (chưa thể quyết định). Một EC chỉ được xem là kích hoạt khi đã chắc chắn; nếu còn nghi ngờ thì đánh giá là **?** và paper thuộc nhóm Maybe.

| Kết quả | Điều kiện |
|---|---|
| **Include (đọc)** | Mọi IC = Y và không có EC nào được kích hoạt. |
| **Maybe** | Không có EC nào được kích hoạt, không có IC = N, và có ít nhất một IC = ? (chưa quyết định được; "gần đáp ứng" được hiểu là chưa quyết định, không phải đã biết là thiếu). |
| **Exclude** | Có ít nhất một EC được kích hoạt, hoặc có ít nhất một IC = N (rõ ràng không đáp ứng). |
