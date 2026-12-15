PHỄU CHÍNH (chốt trước, số không đổi)
[Paper từ ACM DL (N = 337)]
        ↓
[Sau dedup (N = 298)]  ← = số dòng trong 01_all_records.csv
        ↓
[Loại V1 (N = 259): EC-O=a, EC-S=b, ...]
        ↓
[Full-text đọc (N = 40)]
        ↓
[Loại V2 (N = 21): EC-A=x, IC-E=y, ...]
        ↓
[Final phễu chính (N = 19)]  ← = dòng Include, source = search

NHÁNH SNOWBALLING (làm sau V2, từ seed INCLUDE)
[Snowballing (N = 132)]  ← = tổng “Số thêm vào 01”
        ↓
[Loại V1 (N = 68)] → [Full-text đọc (N = 62)] → [Loại V2 (N = 22)]
        ↓
[Included từ snowballing (N = 26)]  ← = dòng Include, source = snowball-*
        ↓
TỔNg ACM và snoballing = 19 + 26 = 43
        ↓
Lọc trùng từ TỔNG 9
        ↓
TỔNG: Final included = 34  ← = số dòng Include trong 03📋 Copy



