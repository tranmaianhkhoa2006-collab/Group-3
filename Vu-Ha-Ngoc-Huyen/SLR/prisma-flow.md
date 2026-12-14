# PRISMA flow — Semantic Scholar (cá nhân)

Mỗi số dưới đây là một phép đếm trên file, không phải số ước lượng. Cột "Đếm ở đâu" cho biết mở file nào, lọc cột nào để ra đúng số đó.

Ngày cập nhật: 2026-12-10 (đã chốt hết Unsure)

## PHỄU CHÍNH (đã chốt, số không đổi)

```
[Paper từ Semantic Scholar (N = 69)]
        ↓  bỏ 8 bản trùng (EC-D)
[Sau dedup (N = 61)]
        ↓  Vòng 1 · title + abstract
[Loại V1 (N = 33)]: IC-P = 29, EC-O = 4
        ↓
[Full-text đọc (N = 28)]
        ↓  Vòng 2 · full-text
[Loại V2 (N = 9)]: IC-T = 6, EC-A = 2, IC-P = 1
        ↓
[Final phễu chính (N = 19)]
```

| Ô | N | Đếm ở đâu |
|---|---|---|
| Paper từ nguồn | 69 | Số kết quả Semantic Scholar trong search-log.md (= số dòng file 01 gốc, chưa bỏ trùng) |
| Bỏ trùng (EC-D) | 8 | `02_after_screening_v1`: `dedup_status` = DUPLICATE (EC-D), `Source` ≠ snowball-* |
| Sau dedup | 61 | = số dòng `source = search` trong `01_all_records.csv` (69 − 8) |
| Loại V1 | 33 | `02`: `v1_decision` = EXCLUDE, `Source` ≠ snowball-* |
| Full-text đọc | 28 | `03_final_included`: số dòng `source = search` |
| Loại V2 | 9 | `03`: `v2_decision` = EXCLUDE, `source = search` |
| Final phễu chính (UU) | 19 | `03`: `v2_decision` = INCLUDE, `source = search` |

Kiểm: 69 − 8 = 61 · 61 − 33 = 28 · 28 − 9 = 19

## NHÁNH SNOWBALLING (làm sau V2, từ seed INCLUDE)

Seed: R045 — Siddiq et al., *Using Large Language Models to Generate JUnit Tests: An Empirical Study*, EASE 2024, DOI 10.1145/3661167.3661216. Một seed, một lượt.

```
[Snowballing (N = 25)]   lùi 3 + tiến 22 (đã bỏ trùng EC-D)
        ↓  Vòng 1 · title + abstract
[Loại V1 (N = 12)]: IC-P = 8, IC-T = 3, IC-Y = 1
        ↓
[Full-text đọc (N = 13)]
        ↓  Vòng 2 · full-text
[Loại V2 (N = 2)]: IC-L = 1, EC-A = 1
        ↓
[Included từ snowballing (N = 11)]
```

| Ô | N | Đếm ở đâu |
|---|---|---|
| Snowballing (SS) | 25 | Tổng cột "Số thêm vào 01" của bảng seed (3 + 22) = số dòng `source = snowball-*` trong 01_all_records.csv |
| Loại V1 (S1) | 12 | `02`: `v1_decision` = EXCLUDE, `Source` = snowball-* |
| Full-text đọc (S2) | 13 | `03`: số dòng `source = snowball-*` |
| Loại V2 (S3) | 2 | `03`: `v2_decision` = EXCLUDE, `source = snowball-*` |
| Included từ snowballing (KK) | 11 | `03`: `v2_decision` = INCLUDE, `source = snowball-*` (= tổng "Số include cuối": 0 + 11) |

Kiểm: 25 − 12 = 13 · 13 − 2 = 11

Bảng seed (chép vào search-log.md):

| Seed (DOI) | Vòng | Hướng | Số đã lướt | Số thêm vào 01 | Số include cuối |
|---|---|---|---|---|---|
| 10.1145/3661167.3661216 | 1 | lùi | 71 | 3 | 0 |
| 10.1145/3661167.3661216 | 1 | tiến | 156 | 22 | 11 |

Không tính vào SS: 13 bài gặp khi lướt nhưng đã có trong tập (EC-D), xem sheet `snowball_EC-D` của file 03.

## TỔNG

```
Final included = UU + KK = 19 + 11 = 30   ← số dòng INCLUDE trong 03
```

Kiểm toàn bộ: 69 − 8 = 61 | 61 − 33 = 28 | 28 − 9 = 19 | 25 − 12 = 13 | 13 − 2 = 11 | 19 + 11 = 30 ✓

Danh sách 30 bài INCLUDE:
- Phễu chính (19): R013, R019, R020, R023, R030, R032, R034, R035, R037, R039, R045, R050, R055, R058, R059, R064, R066, R067, R068
- Snowballing (11): S05 Root-cause-driven prompt design · S07 TestCTRL · S10 LLMs as Test Generators (SBES) · S12 CANDOR · S13 MutGen · S16 IntUT · S17 Panta · S18 CubeTesterAI · S19 MultiFileTest · S20 Test Wars · S21 JsonATG

Bài loại bằng EC-A (không lấy được full-text): R015, R069, S22 — các lần thử phải ghi trong search-log.md.

## Cho PRISMA nhóm

- n (nguồn Semantic Scholar) = Final phễu chính = 19.
- Đóng góp vào n5 (included từ snowballing) = 11.
- Khi gộp nhóm, bài trùng với bài của thành viên khác bị loại ở dòng bỏ trùng nhóm; không sửa số trong file cá nhân này.