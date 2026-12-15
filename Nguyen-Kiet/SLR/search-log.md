# Search Log · Tự Động Tạo Kiểm Thử Đơn Vị Bằng LLM

## 1. Search String (OpenAlex)

* **Khối P (Bài toán):** `"JUnit 5" OR "unit test generation" OR "test case generation" OR "CodeNet"`
* **Khối I (Can thiệp):** `ChatGPT OR Claude OR "large language model" OR LLM OR "two-step prompting" OR "structured prompting"`
* **Khối O (Thước đo):** `"compilation rate" OR "compilable" OR "compile" OR "executable tests" OR "runtime errors"`

```text
("JUnit 5" OR "unit test generation" OR "test case generation" OR "CodeNet") AND (ChatGPT OR Claude OR "large language model" OR LLM OR "two-step prompting" OR "structured prompting") AND ("compilation rate" OR "compilable" OR "compile" OR "executable tests" OR "runtime errors")
```

## 2. Nhật ký tìm kiếm chính

| Nguồn | Phương thức | Tổng thu được (`XX`) | Loại trùng (`EC-D`) | Vào sàng lọc V1 |
| :--- | :--- | :---: | :---: | :---: |
| OpenAlex | Cào metadata theo Search String A | **164** | **7** | **157** *(155 bản ghi trong `02_after_screening_v1.csv`)* |

## 3. Bảng nhật ký Snowballing (1 lượt)

| Seed | Ngày | Forward | Backward | Tổng (`SS`) | Loại V1 (`S1`) | Đọc Full-text (`S2`) | Loại V2 (`S3`) | Included (`KK`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `R001` — *Evaluating and Improving ChatGPT for Unit Test Generation* (2024, `10.1145/3660783`) | `2026-12-11` | **161** | **66** | **227** | **191** | **36** | **20** | **16** |

* **Ghi nhận bài không tải được full-text (`EC-A`, 14 bài trong `S3`):** `R176, R177, R183, R223, R233, R235, R249, R251, R268, R275, R287, R294, R296, R318` *(cùng 3 bài `IC-I`, 2 bài `IC-P`, 1 bài `EC-S`)*.
