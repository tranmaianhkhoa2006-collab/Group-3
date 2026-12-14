# prisma-flow.md — Phễu PRISMA và nhánh snowballing

- **Nguồn phễu chính:** Google Scholar (metadata lấy qua Zotero, nên cột `database` ban đầu có thêm Crossref/arXiv/DataCite)
- **Nguồn nhánh snowballing:** Semantic Scholar (References và Citations của seed R154), lấy ngày 12/12/2026
- **Ngày lấy dữ liệu phễu chính:** 7–8/12/2026 · **Ngày cập nhật:** 13/12/2026
- **Đếm trên file:** `01_all_record.xlsx` (2 sheet), `02_after_screening_v1.xlsx`, `03_final_included.xlsx`
- **Trạng thái:** phễu chính đã chốt. Nhánh snowballing đã chạy 1 lượt (lùi + tiến) từ seed R154: **KK = 3**, **Final tổng = 28**.
- **Sơ đồ:** mermaid ở mục 1.3 và `prisma-flow.drawio`, cùng bố cục với sơ đồ mẫu của môn (Tuần 6, Bước 8), cùng số liệu

## 1. Phễu chính (số đã chốt, không đổi về sau)

| Ô trong PRISMA | N | Cách đếm trên file |
|---|---|---|
| Paper từ nguồn (XX) | **320** | Sheet `01_all_records_without_fillled`, số dòng |
| Loại trước screening: không lấy được abstract | **68** | 320 − 252 (cả 68 dòng đều không có abstract) |
| Sau bỏ trùng / còn lại trong `01` (YY) | **252** | Sheet `01_all_records_filled`, `source = search` |
| Loại vòng 1 (ZZ) | **205** | `02`, `source = search`: số dòng `v1_decision = Exclude` |
| Đọc full-text (WW) | **47** | `02`, `source = search`: Include 12 + Unsure 35 = số dòng `source = search` của `03` |
| Loại vòng 2 (VV) | **22** | `03`, `source = search`: số dòng `v2_decision = EXCLUDE` |
| **Final phễu chính (UU)** | **25** | `03`: `v2_decision = INCLUDE`, `source = search` |

**Kiểm:** 320 − 68 = 252 · 252 − 205 = 47 · 47 − 22 = 25 ✓

### 1.1. Cơ cấu 205 bài ở "Loại vòng 1"

| Nhóm | N | Ghi chú |
|---|---|---|
| Bản trùng (EC-D) | 17 | `EC-D = Y` trong `02` (R266 cũng là bản trùng nhưng nằm ở vòng 2, tính ở mục 1.2) |
| Không lấy được full-text (EC-A) | 57 | 22 bài từng là Include và 35 bài từng là Unsure ở bản v1 gốc. Hiện ghi `Exclude`, `EC-A = Y` |
| Loại theo IC/EC ở title + abstract | 131 | IC-P 113, IC-T 10, EC-O 6, IC-E 2 (xét theo thứ tự IC-Y, IC-L, IC-T, EC-O, IC-P, IC-I, rồi IC-E) |
| **Tổng** | **205** | 17 + 57 + 131 |

### 1.2. Cơ cấu 22 bài ở "Loại vòng 2" (đã đọc full-text)

| Lý do (`v2_reason`) | N | Bài |
|---|---|---|
| IC-T (chỉ có bản preprint, chưa xuất bản chính thức) | 18 | R016, R022, R044, R052, R073, R104, R114, R135, R143, R160, R163, R181, R191, R196, R215, R224, R225, R266 |
| IC-P (tập trung Python, không phải Java/JUnit) | 3 | R072, R102, R192 |
| IC-I (không dùng chiến lược prompt LLM) | 1 | R046 |
| **Tổng** | **22** | |

### 1.3. Sơ đồ

```mermaid
flowchart TD
  A["Paper từ Google Scholar (qua Zotero)<br/>N = 320"] -->|"bỏ 68 bài không có abstract"| B["Còn lại trong 01<br/>N = 252 (= số dòng source = search)"]
  A -.-> X0["Loại trước screening<br/>N = 68 (không lấy được abstract)"]
  B -->|"Vòng 1 · title + abstract"| C["Đọc full-text<br/>N = 47 (12 Include + 35 Unsure = số dòng 03)"]
  B -.-> X1["Loại ở vòng 1: N = 205<br/>EXCLUDE trong 02: EC-D 17 · EC-A 57<br/>IC-P 113 · IC-T 10 · EC-O 6 · IC-E 2"]
  C -->|"Vòng 2 · full-text"| D["Final phễu chính<br/>N = 25 (Include, source = search)"]
  C -.-> X2["Loại ở vòng 2: N = 22<br/>EXCLUDE trong 03: IC-T 18 · IC-P 3 · IC-I 1"]
  D -.- SN["Nhánh snowballing riêng: seed R154 (10.1145/3844945)"]
  SN --> S["Snowballing: N = 66<br/>thêm vào 01 (đã bỏ trùng EC-D) · lùi 36 · tiến 30"]
  S -->|"V1 loại 47: IC-P 29 · IC-Y 12 · EC-A 4 · IC-I 1 · EC-D 1"| S2["Đọc full-text: N = 19<br/>chỉ dòng snowball · lùi 5 · tiến 14"]
  S2 -->|"V2 loại 16: IC-P 7 · EC-A 4 · IC-T 3 · IC-E 1 · IC-I 1"| K["Included snowball: 3<br/>source = snowball-* · lùi 1 · tiến 2"]
  D --> F["Final included tổng: 25 + 3 = 28<br/>= số dòng Include trong 03 (cả hai nhánh)"]
  K --> F
```

**Kiểm:** 320 − 68 = 252 · 252 − 205 = 47 · 47 − 22 = 25 | 66 − 47 = 19 · 19 − 16 = 3 | 25 + 3 = 28 ✓

## 2. Nhánh snowballing (làm sau vòng 2, cùng IC/EC, cùng 2 vòng lọc)

**Seed duy nhất: R154** (mỗi người chỉ 1 seed, 1 lượt). R179 không dùng làm seed vì có 292 citation trên Semantic Scholar, vượt khoảng 10–200.

| Seed | DOI | Năm | Citation | Citation/năm | near_rq |
|---|---|---|---|---|---|
| R154 | 10.1145/3844945 | 2026 | 70 | 70,00 | P I C O |

**Lý do chọn seed (ghi vào `search-log.md`):** INCLUDE ở vòng 2; `near_rq` khớp 4/4; citation 70 nằm trong 10–200; phá hòa theo citation/năm: R154 70,0 > R027 59,0 > R185 43,0.

| Seed (DOI) | Hướng | Số đã lướt | Thêm vào 01 | Loại V1 | Đọc full-text | Loại V2 | Include cuối |
|---|---|---|---|---|---|---|---|
| 10.1145/3844945 | lùi | 68 | 36 | 31 | 5 | 4 | 1 |
| 10.1145/3844945 | tiến | 70 | 30 | 16 | 14 | 12 | 2 |
| **Tổng** | | | **SS = 66** | **S1 = 47** | **S2 = 19** | **S3 = 16** | **KK = 3** |

**Kiểm:** 66 − 47 = 19 · 19 − 16 = 3 ✓ (lùi 36 − 31 = 5, 5 − 4 = 1; tiến 30 − 16 = 14, 14 − 12 = 2)

| Ô | Cách đếm |
|---|---|
| Snowballing (SS) | Dòng `01` có `source = snowball-back` hoặc `snowball-fwd`, `seed` = DOI của seed, ID R321–R386 (đã bỏ trùng EC-D) |
| Loại V1 (S1) | Dòng snowball có `v1_decision = Exclude` trong `02` |
| Đọc full-text (S2) | Dòng snowball Include + Unsure = SS − S1 = số dòng `source = snowball-*` của `03` |
| Loại V2 (S3) | Dòng snowball có `v2_decision = EXCLUDE` trong `03` |
| Included snowballing (KK) | Dòng `INCLUDE`, `source = snowball-*` = S2 − S3 |

### 2.1. Cơ cấu

| Nhóm | N | Chi tiết |
|---|---|---|
| Loại V1 (S1) | 47 | IC-P 29, IC-Y 12 (toàn bộ ở hướng lùi), EC-A 4 (dòng không dính IC/EC khác), IC-I 1, EC-D 1 (R365, bản arXiv trùng R177) |
| Loại V2 (S3) | 16 | IC-P 7, EC-A 4, IC-T 3, IC-E 1, IC-I 1 |
| Included (KK) | 3 | R324, R350 (tiến); R366 (lùi) |

| Bài included từ snowballing | Hướng | Venue, năm |
|---|---|---|
| R324 Beyond Coverage: Automatic Test Suite Augmentation for Enhanced Effectiveness using LLMs | tiến | Proc. ACM Program. Lang., 2026 |
| R350 A Large-Scale Empirical Study on Fine-Tuning LLMs for Unit Testing | tiến | Proc. ACM Softw. Eng., 2024 |
| R366 Automatic Generation of Test Cases Based on Bug Reports: a Feasibility Study with LLMs | lùi | ICSE-Companion, 2024 |

Quy tắc: chỉ 1 lượt; bài mới INCLUDE không làm seed tiếp; cập nhật thẳng vào `01`, `02`, `03` (không tạo bộ file riêng); 25 bài của phễu chính không sửa.

## 3. Final included tổng

**25 + KK = 25 + 3 = 28** = số dòng `INCLUDE` trong `03` (cả hai nhánh) ✓

## 4. Ghi chú trung thực cho báo cáo (hạn chế)

1. **68 bài bị loại vì không lấy được abstract** (không phải bản trùng). Quy ước môn học là thiếu abstract thì đánh Unsure. Nêu rõ trong phần hạn chế; khoảng 47/68 tiêu đề có vẻ đúng chủ đề (LLM sinh unit test).
2. **57 bài không lấy được full-text (EC-A)** đang nằm trong "Loại vòng 1" của phễu chính, còn ở nhánh snowballing 4 bài EC-A nằm ở "Loại vòng 2". Theo PRISMA 2020 cả hai thuộc nhóm "report not retrieved".

3. **Bản trùng ở nhánh snowballing:** R365 (bản arXiv 2305.00418, tiêu đề v1 "Exploring the Effectiveness of LLMs in Generating Unit Tests") là cùng nghiên cứu với R177 (EASE 2024, DOI 10.1145/3661167.3661216) đã Include ở phễu chính. Không dò ra lúc lướt tiêu đề vì tiêu đề và DOI khác nhau. Ghi `EC-D = Y` trong `02`, giữ bản đã xuất bản R177, và bỏ R365 khỏi `03`; phễu chính không đổi.


## 5. Mẫu kiểm số PRISMA cá nhân

| Ô | Giá trị |
|---|---|
| Paper từ nguồn (XX) | 320 |
| Sau dedup (YY) | 252 |
| Loại V1 (ZZ) | 205 |
| Full-text đọc (WW) | 47 |
| Loại V2 (VV) | 22 |
| Final phễu chính (UU) | 25 |
| Snowballing thêm vào 01 (SS) | 66 |
| Snowball: loại V1 (S1) | 47 |
| Snowball: full-text (S2) | 19 |
| Snowball: loại V2 (S3) | 16 |
| Included từ snowballing (KK) | 3 |
