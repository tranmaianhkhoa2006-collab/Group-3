# search-log.md (bỏ trùng + sàng lọc vòng 1)

## Bỏ trùng (EC-D)

- File gốc: 117 record. Nhập thêm export-data.csv (Zotero, 50 record): 46 record trùng (14 trùng DOI, 32 trùng tiêu đề chuẩn hóa) nên không thêm lại; 4 record mới được thêm (R118–R121).
- Tổng sau nhập: 121 record. Bỏ trùng EC-D: 8 (không tính vào số loại vòng 1/2). Vào vòng 1: 113.
- Quy tắc: cùng DOI, hoặc cùng tên + tác giả + năm; bản hội nghị/arXiv và bản tạp chí mở rộng của cùng nghiên cứu = một paper, giữ bản đầy đủ hơn (Wohlin et al. 2024, mục 4.3, tr. 56).
- Các abstract trong export-data.csv đều trùng với record đã có abstract, nên không cần bổ sung vào cột cũ.

| record_id bị loại | giữ lại | lý do |
|---|---|---|
| R025 | R085 | Tiêu đề bị cắt cụt của "Improving the Quality of GitHub Copilot Generated Unit Tests" (cùng tác giả/năm) -> giữ bản đủ tiêu đề + DOI |
| R035 | R045 | Cùng bài TestART: bản arXiv 2025 và bản tạp chí TOSEM 2026 (cùng tên, cùng tác giả) -> giữ bản tạp chí |
| R053 | R107 | arXiv 2305.00418 (Siddiq et al.) là bản tiền thân của bài EASE 2024 "Using LLMs to Generate JUnit Tests" -> giữ bản hội nghị |
| R061 | R092 | Bản hội nghị ASE 2024 của cùng nghiên cứu (Ouedraogo et al.) mở rộng thành bản tạp chí EMSE 2026 -> giữ bản tạp chí |
| R062 | R079 | Cùng khung AgoneTest (Lops et al.): bản ICSTW 2025 "A system for automated unit test generation..." và bản ASE 2025 "LLMs for automated unit test generation and assessment in Java: The AgoneTest framework" cùng nhóm tác giả, cùng framework/dataset, nội dung nối tiếp -> giữ bản ASE 2025 |
| R077 | R044 | CasModaTest (arXiv 2024) và "A Cascaded Pipeline..." (ISSRE 2025) cùng nhóm Chao Ni, nội dung nối tiếp -> giữ bản đã công bố |
| R095 | R092 | Bản arXiv 2407.00225 (cùng nhóm tác giả, nội dung nối tiếp) của cùng nghiên cứu với bản EMSE 2026 -> giữ bản tạp chí |
| R118 | R096 | Preprint arXiv 2305.04207 "No More Manual Tests?..." (Yuan et al.) là bản tiền thân của bài PACMSE/FSE 2024 "Evaluating and Improving ChatGPT for Unit Test Generation" (cùng nhóm tác giả, nội dung nối tiếp) -> giữ bản đã công bố |

## Vòng 1 (title + abstract + metadata), thứ tự IC-Y > IC-L > IC-T > EC-O > IC-P > IC-I

- Vào vòng 1: 113 (121 − 8 EC-D). Số liệu lần chạy đầu (INCLUDE 14, EXCLUDE 37, Unsure 63, tổng 114) tính trước khi tách R062 ra EC-D và trước các đợt bổ sung abstract bên dưới; số hiện tại xem mục "Kết thúc vòng 1".
- EXCLUDE theo mã chính: IC-T = 10, EC-O = 6, IC-P = 21.
- Unsure theo mã chưa rõ: IC-T? = 17, IC-P? = 42, IC-I? = 4.
- Đối soát IC-T qua URL: R029, R105 (Research Square, preprint), R039, R059, R102, R115, R120 (luận văn/dự án sinh viên) chuyển từ Unsure sang EXCLUDE IC-T.
- Record thiếu abstract đánh Unsure, không EXCLUDE chỉ vì thiếu (Wohlin et al. 2024, mục 4.3, tr. 55).
- IC-Y = từ 2022 theo file IC_EC_criteria_en_v2.
- Cập nhật sau khi bổ sung abstract (16 record): R003, R004, R013, R015, R016, R020, R087 chuyển Unsure sang INCLUDE; R011, R026 chuyển Unsure sang EXCLUDE IC-P; R099 giữ EXCLUDE IC-P (abstract xác nhận). R017: ô abstract bị dán nhầm (là nửa sau của R016), đã ghép vào R016 và để trống R017.
- Đợt abstract thứ hai (7 record): R044, R047, R049, R051 chuyển Unsure sang INCLUDE; R038, R042 chuyển sang EXCLUDE IC-P (Python); R050 vẫn Unsure IC-P?.

## Kết thúc vòng 1

- v1_reason giữ mã nghi ngờ gốc (IC-T? = 15, IC-P? = 26, IC-I? = 1) để truy vết; cột "Lý do giữ/bỏ" ghi lý do thật.
- Số liệu sau chuyển (theo sheet Summary): vào vòng 1 = 113, INCLUDE = 29, EXCLUDE = 84, Unsure = 0 (29 + 84 + 0 = 113).
- Danh sách 42 record: R001 R006 R008 R014 R017 R022 R023 R027 R028 R030 R032 R037 R041 R045 R050 R054 R058 R066 R068 R069 R070 R072 R075 R081 R082 R084 R085 R090 R091 R093 R094 R096 R098 R101 R103 R104 R108 R110 R112 R113 R117 R119

## Chọn seed (bước 7)

- Ngày chọn: 2026-12-10. Nguồn: sheet "Chọn Seed lại" trong seed_and_snowballing_pico.xlsx; citation lấy từ Google Scholar (năm tính citation/năm = 2026).
- Tập xét: 13 bài INCLUDE vòng 2 (R083, R044, R047, R015, R079, R078, R107, R036, R046, R086, R016, R114, R051).
- ĐK 2 (near_rq khớp ≥ 3/4 yếu tố P/I/C/O): 8 bài đạt (R083, R044, R047, R015, R079, R078, R107, R036); 5 bài loại (R046, R086, R016, R114: 2/4; R051: 1/4).
- Nhóm 4/4 P I C O và khớp cả I + O: R083, R044, R047. ĐK 4 (citation 10–200): R083 = 12 (đạt), R044 = 4 (thiếu), R047 = 0 (thiếu).
- **Seed = R083** (DOI 10.1109/ACCESS.2025.3637221, IEEE Access 2025, 38 TLTK, 12 citation, 6,0 citation/năm).
- Phá hòa theo thứ tự đã định: R083, R044, R047 hòa ở yếu tố PICO và I + O, R083 thắng ở bước 3 (đạt ngưỡng 10–200); citation/năm (6,0 > 2,0 > 0,0) chỉ củng cố kết quả.
- Dự phòng: R015 (3/4, 185 citation), R078 (3/4, 106), R079 (3/4, 23). R107 (264) và R051 (554) vượt 200 nên không dùng làm seed. Seed được chọn không vượt 200 citation nên không cần bộ lọc khóa P/I.

## Snowballing một lượt từ seed R083

| DOI seed | Vòng | Hướng | Số đã lướt | Số thêm vào 01 | Số include cuối |
|---|---|---|---|---|---|
| 10.1109/ACCESS.2025.3637221 | 1 | lùi (snowball-back) | 38 | 6 | 1 (đề xuất sau vòng 2, còn R124 chưa xác định) |
| 10.1109/ACCESS.2025.3637221 | 1 | tiến (snowball-fwd) | 12 | 0 | 0 |
| Tổng | | | 50 | 6 | 1 (đề xuất, chờ xác nhận bằng full-text) |

- Hướng lùi: lướt 38/38 TLTK của R083 (đối chiếu danh sách TLTK trong bản PDF mở của bài, mục REFERENCES [1]-[38]). 31 bài bỏ khi lướt (trước 2022 hoặc ngoài chủ đề), 1 bài EC-D ([14] Lops et al. 2025 trùng R062, bản được giữ là R079), 6 bài thêm vào 01.
- 6 bài thêm vào 01 (source = snowball-back, seed = DOI trên): [7] A3Test (Alagarsamy 2024), [9] Yang 2024 (ASE), [33] Zhang 2025 (TOSEM) đều INCLUDE ở vòng 1; [16] Godage 2025 Maybe, chờ full-text để xác minh IC-P và IC-E; [17] Fraser & Arcuri 2025 (hồi cứu) và [24] Wang 2024 (survey) EXCLUDE EC-N.
- 6 TLTK được lướt bổ sung ngày 2026-12-11 (trước đó thiếu), đều bỏ khi lướt, không thêm vào 01: [10] Schäfer et al., TSE 2024 (TestPilot, JavaScript: IC-P); [11] Wang et al., TOSEM 2025 "A roadmap for software testing in open-collaborative and AI-powered era" (tầm nhìn/lộ trình, không phải sinh unit test); [12] Lyu et al., TOSEM 2025 "Automatic programming: LLMs and beyond" (sinh code tổng quát: EC-O); [18] Genç 2024 (sinh unit test không dùng LLM: IC-I); [19] Vogl et al. 2021 EvoSuite tool competition (trước 2022 và không dùng LLM: IC-Y); [20] Vogel-Heuser et al. 2015 (trước 2022, ngoài chủ đề: IC-Y).
- Đối chiếu danh sách TLTK cho thấy [7] A3Test, [9] Yang 2024, [16] Godage 2025 và [33] Zhang 2025 khớp thông tin đã ghi (tên bài, năm, nơi đăng); R083 xác nhận P I C O (Java, chuỗi Gemini rồi GPT-4o, đối chứng LLM đơn lẻ, đo coverage và mutation).
- Hướng tiến: lướt đủ 12/12 citation của R083, lấy từ danh sách citation người dùng xuất từ Zotero (export-data.csv: 14 dòng, gồm 1 dòng là trang Google Scholar và 1 bài trùng, còn 12 bài khác nhau, tất cả từ 2026 nên đạt IC-Y). 1 bài trùng tập gốc (F1 = R047, EC-D), 11 bài bỏ khi lướt tiêu đề. Không thêm bài nào vào 01. Chi tiết ở mục "Rà hướng tiến".
- Mỗi người chỉ làm một lượt backward + forward; các bài INCLUDE mới không dùng làm seed vòng sau.
- Còn mở: 6 TLTK chưa liệt kê ([10]–[12], [18]–[20]) và 4/12 citation hướng tiến chưa xem cần ghi lý do hoặc bổ sung; [7], [9], [33], [16] phải qua vòng 2 trước khi tính vào "Số include cuối"; F3, F5, F6, F8 chưa có DOI cần xác minh; phần ghi log dùng AI tool chưa có.

## Vòng 2 cho các bài snowball-back (đề xuất ngày 2026-12-11, cần đối chiếu PDF bản đã xuất bản)

Căn cứ: abstract và bản arXiv/preprint mở của từng bài, chưa đọc PDF bản đã xuất bản. Định nghĩa near_rq theo các ghi chú trong sheet seed: P = unit test Java, I = prompt/chuỗi LLM nhiều bước, C = có đối chứng một bước, O = coverage/mutation.

| record | Bài | v2_decision (đề xuất) | v2_reason | near_rq | Căn cứ |
|---|---|---|---|---|---|
| R122 | A3Test (Alagarsamy 2024, IST) | EXCLUDE | IC-I | P, O (2/4) | Là PLBART tinh chỉnh với kiến thức assertion (mô hình pre-trained cỡ nhỏ, không dùng LLM bằng prompt); đánh giá trên Defects4J. Cần xác nhận nhóm có coi PLBART là LLM không. |
| R123 | Yang et al. 2024 (ASE 2024, DOI 10.1145/3691620.3695529) | INCLUDE | - | P, C, O (3/4) | Hội nghị ASE 2024, 17 dự án Java Defects4J, 5 LLM mã nguồn mở + GPT-4 + EvoSuite, so sánh nhiều kiểu prompt (CoT, RAG, ICL), đo tính hợp lệ cú pháp, coverage, phát hiện lỗi. Thiếu I (không có chuỗi nhiều bước). |
| R124 | Godage et al. 2025 (ICARC) | Chưa quyết định | - | - | Không tìm thấy bản mở (abstract hay PDF) để đọc; cần PDF từ người dùng. Giữ Maybe. |
| R127 | Zhang et al. 2025 (TOSEM, DOI 10.1145/3699598) | EXCLUDE | EC-O | P, O (2/4) | Tác vụ chính là sinh assertion cho test có sẵn (assertion generation), không phải sinh cả unit test. |

R125 (Fraser & Arcuri) và R126 (Wang survey) giữ EXCLUDE EC-N ở vòng 1. Sau vòng này: R123 là INCLUDE duy nhất, R124 chờ PDF, nên "Số include cuối" của hướng lùi = 1 (hoặc 2 nếu R124 đạt).

## Rà hướng tiến (near_rq theo tiêu đề, ngày 2026-12-13)

Nguồn: danh sách citation của R083 (export-data.csv do người dùng cung cấp, đối chiếu với tab Citations trên ResearchGate cho thấy 12 citation). Export không có abstract, nên near_rq chỉ ước lượng theo tiêu đề và nơi đăng; bài nào cần xác nhận được ghi chú.

| Mã | Bài (năm, nơi đăng) | near_rq | Kết luận |
|---|---|---|---|
| F1 | Automated Test Case Generation For AI-Intensive Systems (Devi et al., 2026, IJAIML) | (trùng R047) | EC-D, đã có trong tập gốc |
| F6 | Reasoning, Tools, and Risk in LLM-Based AI Agents (Srivalli, 2026, sagescholar.in) | 0/4 | Bỏ (không phải sinh unit test); không có DOI, chỉ có PDF trên sagescholar.in |
| F7 | Generative AI for Software Engineering: A Review... (Lu, 2026, JETIA) | 0/4 (review rộng) | Bỏ |
| F8 | From LLMs to AI agents: SAO structure extraction in patent analytics (Zheng et al., 2026, Scientific Reports) | 0/4 | Bỏ |
| F9 | An empirical comparison of AI assisted software refactoring tools (Saba et al., 2026, Scientific Reports) | 0-1/4 | Bỏ (xuất hiện 2 lần trong export, tính là 1 bài) |
| F10 | LLM-Based AI Agents: A Review of Architectures, Tool Use, Memory... (Kiranmayee, 2026, sagescholar.in) | 0/4 | Bỏ |
| F11 | Agentic Generative AI Framework for Multi-Modal Website Analysis and Optimization (Tangudu et al., 2026, hội nghị IEEE) | 0/4 | Bỏ |
| F12 | Leveraging LLMs for Automated Discriminatory Test Generation (Mim et al., 2026, ACM, DOI 10.1145/3843782.3844658) | 0-1/4 (nhiều khả năng là kiểm thử công bằng cho LLM/ML, không phải unit test Java) | Bỏ theo tiêu đề; chưa có abstract để khẳng định, nên mở trang ACM xác nhận |
| F13 | A Text-Based Refactoring Dataset for Multi-Type Prediction... (Alazba et al., 2026, IEEE Access) | 0/4 | Bỏ |
| F14 | LLM-Driven Heterogeneous Multi-Agent for Automatic Generation of Railway CTC Test Cases (Jiao et al., 2026, IEEE Access) | 1/4 (có I: nhiều agent LLM; không phải unit test Java) | Bỏ |
| F15 | Poultry Disease Knowledge Extraction: Small and Large Language Models (Li et al., 2026, IEEE Access) | 0/4 | Bỏ |
| F16 | DeepDefectNet: Estimating software defects with SMOTE and mRMR (Kumar et al., 2026, Array) | 0/4 (dự đoán lỗi, cùng tác giả với R083) | Bỏ |

Không bài nào khớp từ 3 yếu tố nên không có ứng viên phản chứng từ hướng tiến.

Thay đổi so với bản trước: các mục F2 (Chu et al., R093), F3 (JSTestCraft), F4 (REST API), F5 (LLaMA2 benchmarking) không nằm trong danh sách 12 citation của R083 nên được loại khỏi hướng tiến (chưa có bằng chứng chúng trích dẫn R083). Con số "đã lướt" hướng tiến vì thế là 12 chứ không phải 9.

## Đối chiếu tab Citations trên ResearchGate

- Trang ResearchGate của R083 (PDF người dùng cung cấp, cập nhật 10/11/2026) ghi 12 citation và 39 TLTK (bản IEEE Access có 38 TLTK). Số 12 khớp với số bài khác nhau trong export-data.csv. Trong PDF chỉ hiện 6 đoạn trích dẫn, nên danh sách đầy đủ lấy từ export.
- Mục "Recommended publications" của ResearchGate là gợi ý, không dùng để tính số bài đã lướt.

## Vòng 2 nhánh chính (full-text, theo paper_selection_pico_v3.xlsx, 2026-12-13)

Chuẩn chấm: "bản cũ" (P = Java nói chung, không giới hạn IBM CodeNet). RQ: JUnit 5 do ChatGPT/Claude sinh bằng prompt 2 bước (scenario rồi code) so với prompt 1 bước, đo tỷ lệ biên dịch và chạy. Bảng chi tiết từng bài: round2_reconciliation.csv; kết quả đã ghi vào cột v2_decision, v2_reason, near_rq của 01_all_records.csv.

- Vào vòng 2: 29 bài INCLUDE vòng 1. Không tải được full-text (trả phí): R004, R049, R080, R092 (theo người dùng); R087 và R096 cũng ghi EC-A trong v3. Đã có full-text: R013, R040, R057, R063, R088, R100, R111 và các bài đã chấm trước đó.
- Kết quả: 22 INCLUDE, 7 EXCLUDE (EC-A: R004, R049, R080, R087 = 4; IC-T: R092 = 1; IC-I: R040 = 1; IC-E: R121 = 1). Khi tính R004 (thiếu trong v3) thay cho R096, số vẫn là 22 + 7 = 29.
- Mức khớp PICO của 22 bài INCLUDE: 14 bài khớp từ 3/4 (3 bài 4/4: R083, R044, R047; 10 bài P C O; R036 P I O); 8 bài dưới 3/4. R083 vẫn là seed duy nhất đạt cả 4 điều kiện bước 7 (4/4 và 12 citation).
- Ứng viên phản chứng (bước 6/12): R092 (3/4: P C O), bị loại ở vòng 2 vì IC-T.
- Đã giải quyết so với bản trước: R003 và R116 vẫn INCLUDE; R121 EXCLUDE IC-E; P thống nhất là "Java nói chung" nên near_rq của R044/R047 là P I C O.

Điểm cần chốt trước khi nộp (chưa tự quyết):
1. R004 không có trong v3 còn R096 thì có. R096 đã là EXCLUDE ở vòng 1 (IC-P?), nên không được vào vòng 2; cần xóa R096 khỏi bảng và thêm R004 (EC-A).
2. R092: dedup giữ R092 là bản tạp chí EMSE 2026 (đã công bố) nhưng v3 loại theo IC-T vì coi là preprint, trong khi người dùng báo bản tạp chí trả phí không tải được. Cần chọn một cách nhất quán: IC-T = Y rồi EC-A (như R004, R049, R080), hoặc IC-T = Y và INCLUDE nếu chấm trên bản arXiv của cùng nghiên cứu.
3. R016: v3 INCLUDE, nhưng bản chấm trước ghi EXCLUDE IC-I (LLM chỉ refactor test do EvoSuite sinh). R020: v3 INCLUDE tạm với IC-I (?) (fine-tune Llama-2, chưa thấy mẫu prompt); bản trước ghi EXCLUDE (IC-P/IC-I). Nếu cả hai đổi về EXCLUDE thì INCLUDE còn 20.
4. R087: bản chấm trước INCLUDE (IC đều Y, near_rq I C O), v3 ghi EC-A; cần giải thích vì sao đổi.

## Bổ sung abstract đợt 3 cho 10 bài (2026-12-14)

- 10 bài trước thiếu abstract (R027, R032, R041, R054, R073, R075, R082, R085, R102, R108), nay đã bổ sung abstract (R032 có thêm DOI 10.1109/ICST69053.2026.00042). Tất cả đang EXCLUDE ở vòng 1 (9 bài là Unsure chuyển EXCLUDE, R102 là EXCLUDE IC-T).
- Đánh giá theo abstract: tiềm năng INCLUDE cao: R075 (Java, sửa lỗi lặp, so với ChatUniTest), R085 (Java, so sánh kiểu prompt và LLM, đo compilation rate), R054 (Logic-CoT, so với ChatUniTest, đo compilation/runtime pass; cần kiểm ngôn ngữ). Trung bình: R108 (cần kiểm ngôn ngữ các dự án). Thấp: R032 (khuếch đại test, nhiều khả năng EC-O), R027 (kho luận văn, cần tìm bản đã công bố), R082 (luận văn, ứng viên phản chứng). Giữ EXCLUDE: R041 (Python, luận văn), R073 (PLC Structured Text, luận văn), R102 (luận văn).
- Danh sách tìm full-text và điểm cần kiểm tra: fulltext_shortlist.csv. Chưa đổi v1_decision cho đến khi đọc full-text.
- Lưu ý quy định: requirements.pdf (bước 6.1) ghi vòng 2 lấy "INCLUDE + Unsure" của vòng 1; việc chuyển 42 bài Unsure sang EXCLUDE là quyết định của nhóm, khác với quy định này. Nếu R075, R085, R054, R108 đạt ở vòng 2 thì phải đưa về vòng 2 và cập nhật lại số phễu.

## Log dùng AI tool

| Tool | Ngày | Việc | Số paper đã mở | Số giữ lại |
|---|---|---|---|---|
| Claude (Anthropic) | 2026-12-11 | Tra cứu bài R083 và các bài snowball để sàng vòng 2, xác minh F3, F5 | 6 (trang repository R083; arXiv của F5, Yang 2024, A3Test; trang TOSEM và abstract của Zhang 2025) | 1 (R123) |
| Claude (Anthropic) | 2026-12-13 | Lấy danh sách TLTK của R083 (PDF mở trên kho UTS), tìm citation hướng tiến, tìm abstract của F12 | 3 (PDF R083; trang Scientific Reports của F9; trang review của F7 để đối chiếu TLTK); tìm abstract F12 không thấy | 0 |

Câu hỏi nguyên văn đã dùng: "AI-Powered Unit Test Generation via Multi-LLM Chaining GPT-4o Gemini IEEE Access 2025"; "JSTestCraft Addressing Context Deficits in JavaScript Unit Test Generation via Agentic Multi-LLM"; "LLM Benchmarking with LLaMA2: Evaluating Code Development Performance Across Multiple Programming Languages"; "On the Evaluation of Large Language Models in Unit Test Generation Yang ASE 2024 Defects4J open-source LLMs prompt"; "Exploring Automated Assertion Generation via Large Language Models Zhang TOSEM 2025 abstract Java evaluation"; "A3Test assertion-augmented automated test case generation Alagarsamy PLBART pre-trained model fine-tuned Defects4J"; "Godage Evaluating the effectiveness of large language models in automated unit test generation ICARC 2025"; "10.1109/ACCESS.2025.3637221 references Kumar Ponaka Naidu Bhuvaneswari LLM chaining unit test ieeexplore" (2026-12-13). Các bài mở được qua DOI/arXiv: R123 (10.1145/3691620.3695529), R127 (10.1145/3699598), R083 (10.1109/ACCESS.2025.3637221). Không tìm thấy: JSTestCraft, Godage 2025.
(Người dùng bổ sung nếu đã dùng tool AI khác để tra cứu web hoặc tách TLTK trước đó.)

## Việc còn mở (cập nhật 2026-12-13)

- Hướng hai chiều của seed R083 đã đủ: lùi 38/38 TLTK, tiến 12/12 citation.
- F12 (Mim et al.): mở trang ACM để xác nhận abstract; nếu là sinh unit test Java thì phải sàng lại.
- R124 (Godage 2025) cần PDF để quyết định vòng 2; R122, R123, R127 cần đối chiếu PDF bản đã xuất bản.
- R122-R127 đã có trong 01_all_records.csv (cột source_type, seed). Citation của R122 (154), R123 (241), R127 (50) lấy bằng fetch_citations.py (OpenAlex/Crossref/Semantic Scholar, 2026-12-14), khác nguồn Google Scholar dùng cho các bài còn lại nên không dùng để so ngưỡng 10-200 của seed.
- Bước enrich_abstract_doi.py chưa có hiệu lực: file kết quả vẫn thiếu 16 abstract và 22 DOI, và sheet Enrich Log trống. Cần chạy lại và kiểm tra kết nối mạng/terminal.
- Vòng 2 nhánh chính đã có kết quả (22 INCLUDE / 7 EXCLUDE) nhưng còn 4 điểm cần chốt (R004/R096, R092, R016/R020, R087); prisma-flow.md mới là bản nháp.
