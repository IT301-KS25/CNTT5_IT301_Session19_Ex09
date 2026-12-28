# Phân tích và thiết kế: tra cứu hàng loạt mã vận đơn

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `is_strictly_sorted` | codes: list[str] | True | Sai thứ tự hoặc trùng: False. Rỗng hoặc 1 mã: True |
| `find_code` | codes: list[str] tăng ngặt, code: str | (vị trí, số bước) | Không có: (None, số bước). List rỗng: (None, 0). Mã đầu, mã cuối: trả đúng vị trí |
| `lookup_report` | codes: list[str], queries: list[str] | list[str]: mỗi lượt một dòng và dòng tổng | List sai: 1 dòng thông báo. Mã trống: "(trống): bỏ qua", không tính lượt. queries rỗng: chỉ dòng tổng 0 lượt. Mã viết khác kiểu: chuẩn hóa trước khi tra |

## 2. Giải thuật find_code và lưu đồ

- B1: lo = 0, hi = len(codes) - 1, steps = 0.
- B2: Nếu lo > hi thì trả (None, steps).
- B3: mid = (lo + hi) // 2, tăng steps thêm 1.
- B4: Nếu codes[mid] == code thì trả (mid, steps).
- B5: Nếu codes[mid] < code thì lo = mid + 1, ngược lại hi = mid - 1. Quay lại B2.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["lo = 0, hi = len - 1, steps = 0"]
    B --> C{"lo <= hi?"}
    C -- Sai --> D([Trả None, steps])
    C -- Đúng --> E["mid = (lo + hi) // 2<br>steps += 1"]
    E --> F{"codes[mid] == code?"}
    F -- Đúng --> G([Trả mid, steps])
    F -- Sai --> H{"codes[mid] < code?"}
    H -- Đúng --> I["lo = mid + 1"]
    H -- Sai --> J["hi = mid - 1"]
    I --> C
    J --> C
```

## 3. Chạy tay tra GH10230

| Bước | lo | hi | mid | codes[mid] | Quyết định |
|---|---|---|---|---|---|
| 1 | 0 | 7 | 3 | GH10088 | nhỏ hơn, lo = 4 |
| 2 | 4 | 7 | 5 | GH10160 | nhỏ hơn, lo = 6 |
| 3 | 6 | 7 | 6 | GH10194 | nhỏ hơn, lo = 7 |
| 4 | 7 | 7 | 7 | GH10230 | tìm thấy |

Kết quả: (7, 4).

## 4. Kiểm tra thứ tự một lần hay từng lượt

List mã không đổi trong lúc đối soát, nên kiểm tra một lần là đủ.

| Cách | Chi phí | n = 100.000, q = 10.000 |
|---|---|---|
| Kiểm tra một lần khi nạp | O(n + q log n) | khoảng 100.000 + 170.000 = 270.000 |
| Kiểm tra trong từng lượt | O(q × (n + log n)) | khoảng 1 tỷ |

Nếu kiểm tra trong từng lượt thì mỗi lượt tốn O(n), còn chậm hơn tìm tuần tự, mất hết lợi ích của tìm nhị phân.

## 5. Bộ dữ liệu thử

`codes` là list 8 mã trong kịch bản chạy thử.

| Bẫy | Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|---|
| 1 | codes, [" gh10021 "] | GH10021: vị trí 0, 3 bước | Đúng như mong đợi |
| 2 | ["GH10047", "GH10021", "GH10088"], ["GH10021"] | Dòng thông báo | Đúng như mong đợi |
| 2 | ["GH10021", "GH10021"], ["GH10021"] | Dòng thông báo | Đúng như mong đợi |
| 3 | [], ["GH10021"] | không có, 0 bước | Đúng như mong đợi |
| 3 | codes, [] | Tổng: 0 lượt, 0, 0 | Đúng như mong đợi |
| 4 | codes, ["GH10230"] (mã cuối) | vị trí 7, 4 bước | Đúng như mong đợi |
| 4 | codes, ["GH10000"] (nhỏ hơn mọi mã) | không có, 3 bước | Đúng như mong đợi |
| 4 | codes, ["GH10999"] (lớn hơn mọi mã) | không có, 4 bước | Đúng như mong đợi |
| 5 | 100.000 mã, 10.000 lượt | dưới 2 giây, tối đa 17 bước | khoảng 0,02 giây, tối đa 17 bước |

## 6. Độ phức tạp

`lookup_report`: thời gian O(n + q log n), gồm O(n) kiểm tra thứ tự và q lượt tìm nhị phân (coi độ dài mỗi mã là hằng số). Bộ nhớ O(q) cho list báo cáo.

Với n = 100.000, q = 10.000:

- Nhị phân: mỗi lượt tối đa 17 bước, tổng tối đa 170.000 bước.
- Tuần tự: trung bình khoảng n / 2 = 50.000 bước nếu mã có trong list, tổng khoảng 500.000.000 bước. Nếu mã nào cũng không có thì 1.000.000.000 bước.
- Nhị phân ít bước hơn khoảng 3.000 lần.

Chạy thật (tra mỗi mã thứ 10 trong list): 156.965 bước nhị phân, 499.960.000 bước tuần tự.