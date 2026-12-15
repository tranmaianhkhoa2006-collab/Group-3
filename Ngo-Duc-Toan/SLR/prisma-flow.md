PHỄU CHÍNH (chốt trước, số không đổi)
[Paper từ [tên nguồn] (N = XX)]
        ↓
[Sau dedup (N = YY)]  ← = số dòng trong 01_all_records.csv
        ↓
[Loại V1 (N = ZZ): EC-O=a, EC-S=b, ...]
        ↓
[Full-text đọc (N = WW)]
        ↓
[Loại V2 (N = VV): EC-A=x, IC-E=y, ...]
        ↓
[Final phễu chính (N = UU)]  ← = dòng Include, source = search

NHÁNH SNOWBALLING (làm sau V2, từ seed INCLUDE)
[Snowballing (N = SS)]  ← = tổng “Số thêm vào 01”
        ↓
[Loại V1 (N = S1)] → [Full-text đọc (N = S2)] → [Loại V2 (N = S3)]
        ↓
[Included từ snowballing (N = KK)]  ← = dòng Include, source = snowball-*

TỔNG: Final included = UU + KK  ← = số dòng Include trong 03📋 Copy