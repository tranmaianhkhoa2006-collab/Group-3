# search-log.md (bỏ trùng + sàng lọc vòng 1)

## Bỏ trùng (EC-D)

- File gốc: 117 record. Nhập thêm export-data.csv (Zotero, 50 record): 46 record trùng (14 trùng DOI, 32 trùng tiêu đề chuẩn hóa) nên không thêm lại; 4 record mới được thêm (R118–R121).
- Tổng sau nhập: 121 record. Bỏ trùng EC-D: 7 (không tính vào số loại vòng 1/2). Vào vòng 1: 114.
- Quy tắc: cùng DOI, hoặc cùng tên + tác giả + năm; bản hội nghị/arXiv và bản tạp chí mở rộng của cùng nghiên cứu = một paper, giữ bản đầy đủ hơn (Wohlin et al. 2024, mục 4.3, tr. 56).
- Các abstract trong export-data.csv đều trùng với record đã có abstract, nên không cần bổ sung vào cột cũ.

| record_id bị loại | giữ lại | lý do |
|---|---|---|
| R025 | R085 | Tiêu đề bị cắt cụt của "Improving the Quality of GitHub Copilot Generated Unit Tests" (cùng tác giả/năm) -> giữ bản đủ tiêu đề + DOI |
| R035 | R045 | Cùng bài TestART: bản arXiv 2025 và bản tạp chí TOSEM 2026 (cùng tên, cùng tác giả) -> giữ bản tạp chí |
| R053 | R107 | arXiv 2305.00418 (Siddiq et al.) là bản tiền thân của bài EASE 2024 "Using LLMs to Generate JUnit Tests" -> giữ bản hội nghị |
| R061 | R092 | Bản hội nghị ASE 2024 của cùng nghiên cứu (Ouedraogo et al.) mở rộng thành bản tạp chí EMSE 2026 -> giữ bản tạp chí |
| R077 | R044 | CasModaTest (arXiv 2024) và "A Cascaded Pipeline..." (ISSRE 2025) cùng nhóm Chao Ni, nội dung nối tiếp -> giữ bản đã công bố |
| R095 | R092 | Bản arXiv 2407.00225 (cùng nhóm tác giả, nội dung nối tiếp) của cùng nghiên cứu với bản EMSE 2026 -> giữ bản tạp chí |
| R118 | R096 | Preprint arXiv 2305.04207 "No More Manual Tests?..." (Yuan et al.) là bản tiền thân của bài PACMSE/FSE 2024 "Evaluating and Improving ChatGPT for Unit Test Generation" (cùng nhóm tác giả, nội dung nối tiếp) -> giữ bản đã công bố |

## Vòng 1 (title + abstract + metadata), thứ tự IC-Y > IC-L > IC-T > EC-O > IC-P > IC-I

- Vào vòng 1: 114. INCLUDE: 14. EXCLUDE: 37. Unsure: 63 (14 + 37 + 63 = 114).
- EXCLUDE theo mã chính: IC-T = 10, EC-O = 6, IC-P = 21.
- Unsure theo mã chưa rõ: IC-T? = 17, IC-P? = 42, IC-I? = 4.
- Đối soát IC-T qua URL: R029, R105 (Research Square, preprint), R039, R059, R102, R115, R120 (luận văn/dự án sinh viên) chuyển từ Unsure sang EXCLUDE IC-T.
- Record thiếu abstract đánh Unsure, không EXCLUDE chỉ vì thiếu (Wohlin et al. 2024, mục 4.3, tr. 55).
- IC-Y = từ 2022 theo file IC_EC_criteria_en_v2.
- Cập nhật sau khi bổ sung abstract (16 record): R003, R004, R013, R015, R016, R020, R087 chuyển Unsure sang INCLUDE; R011, R026 chuyển Unsure sang EXCLUDE IC-P; R099 giữ EXCLUDE IC-P (abstract xác nhận). R017: ô abstract bị dán nhầm (là nửa sau của R016), đã ghép vào R016 và để trống R017.
- Đợt abstract thứ hai (7 record): R044, R047, R049, R051 chuyển Unsure sang INCLUDE; R038, R042 chuyển sang EXCLUDE IC-P (Python); R050 vẫn Unsure IC-P?.
