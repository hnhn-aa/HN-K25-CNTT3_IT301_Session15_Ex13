
# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm            | Đầu vào (kiểu dữ liệu)                   | Trả về khi hợp lệ                                                              | Trả về trong các bẫy                                                                                                                                                                                                                                                        |
| --------------- | ---------------------------------------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| kth_cheapest_v1 | prices: list (int/float), k: int (1 <= k <= n) | int/float — giá thấp thứ k (giá trùng vẫn tính là các món riêng biệt) | Bẫy 4: không sửa list prices gốc. Việc kiểm tra rỗng và k ngoài khoảng thực hiện ở reference_line.                                                                                                                                                                 |
| kth_cheapest_v2 | prices: list (int/float), k: int (1 <= k <= n) | int/float — giá thấp thứ k, luôn khớp kết quả với v1                      | Bẫy 4: không sửa list prices gốc.                                                                                                                                                                                                                                           |
| reference_line  | prices: list (int/float), k: int               | Chuỗi: Giá thấp thứ <k></k>: <giá> nghìn                                     | Bẫy 1 (giá trùng): tính là các món riêng biệt. Bẫy 2 (k < 1 hoặc k > n): k phải từ 1 đến <số món>. Bẫy 3 (list rỗng): Không có sản phẩm (kiểm tra trước k). Bẫy 4: giữ nguyên list gốc. Bẫy 5 (5.000 món, 100 lần): xong trong dưới 2 giây. |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

- Ý tưởng: Selection Sort từng phần (Partial Selection Sort). Tạo một bản sao của list giá gốc để không làm thay đổi dữ liệu. Thay vì sắp xếp toàn bộ danh sách, chỉ chạy đúng k lượt đầu tiên của sắp xếp chọn: ở mỗi lượt i, tìm phần tử nhỏ nhất trong đoạn chưa xét arr[i:] rồi hoán đổi về vị trí i. Sau k lượt, phần tử tại arr[k - 1] chính là giá thấp thứ k.
- Minh họa trên [259, 99, 149, 389, 129, 99, 459, 75, 199] với k = 3:
  - Lượt 0: tìm được 75 nhỏ nhất -> đưa về vị trí 0: [75, 99, 149, 389, 129, 99, 459, 259, 199].
  - Lượt 1: tìm được 99 nhỏ nhất trong phần còn lại -> giữ ở vị trí 1.
  - Lượt 2: tìm được 99 tiếp theo -> đưa về vị trí 2: [75, 99, 99, 389, 129, 149, 459, 259, 199].
  - Kết quả: arr[2] = 99.
- Giải thuật từng bước:
  - B1: Sao chép danh sách arr = prices[:], đặt n = len(arr).
  - B2: Lặp i từ 0 đến k - 1:
    - B2.1: Đặt min_idx = i.
    - B2.2: Lặp j từ i + 1 đến n - 1: nếu arr[j] < arr[min_idx] thì gán min_idx = j.
    - B2.3: Hoán đổi arr[i] và arr[min_idx].
  - B3: Trả về arr[k - 1].

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

- Ý tưởng: Insertion Sort toàn bộ (Full Insertion Sort). Tạo một bản sao của list giá gốc, sau đó sắp xếp tăng dần toàn bộ danh sách bằng thuật toán sắp xếp chèn. Với mỗi phần tử key = arr[i], dịch các phần tử lớn hơn ở bên trái sang phải một vị trí rồi chèn key vào chỗ trống. Khi mảng đã có thứ tự tăng dần hoàn chỉnh, phần tử tại arr[k - 1] chính là giá thấp thứ k.
- Minh họa trên [259, 99, 149, 389, 129, 99, 459, 75, 199] với k = 3:
  - Sắp xếp toàn bộ mảng tăng dần thu được: [75, 99, 99, 129, 149, 199, 259, 389, 459].
  - Lấy phần tử thứ 3 tại chỉ số 3 - 1 = 2: arr[2] = 99.
- Giải thuật từng bước:
  - B1: Sao chép danh sách arr = prices[:], đặt n = len(arr).
  - B2: Lặp i từ 1 đến n - 1:
    - B2.1: Lưu key = arr[i], đặt j = i - 1.
    - B2.2: Trong khi j >= 0 và arr[j] > key, dịch arr[j] sang phải (arr[j + 1] = arr[j]) và giảm j = j - 1.
    - B2.3: Đặt arr[j + 1] = key.
  - B3: Trả về arr[k - 1].

## 4. Số phép so sánh và số đo

- Công thức lý thuyết:
  - Giải pháp 1: k * n - k * (k + 1) / 2. Với k = 3: 3n - 6 phép so sánh.
  - Giải pháp 2: tốt nhất n - 1 (đã tăng dần), trung bình xấp xỉ n^2 / 4, xấu nhất n * (n - 1) / 2 (giảm dần).

| n     | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----- | --------------------- | --------------------- | ------------------ | ------------------ |
| 1.000 | 2.994                 | 238.487               | 0.450              | 61.102             |
| 2.000 | 5.994                 | 990.755               | 0.820              | 233.046            |
| 4.000 | 11.994                | 4.019.969             | 1.630              | 966.916            |

- Kiểm chứng Bẫy 5 (n = 5.000, k = 3, gọi 100 lần liên tiếp): Giải pháp 1 hoàn thành trong 0.1631 giây (đạt yêu cầu dưới 2 giây).
- Phiên bản Python, máy đo: Python 3.10.16 (GCC 12.2.0), Linux x86_64, dữ liệu ngẫu nhiên random.Random(42) trong khoảng 1 đến 10.000, k = 3.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí               | Giải pháp 1                                                     | Giải pháp 2                                                 |
| ------------------------ | ----------------------------------------------------------------- | ------------------------------------------------------------- |
| Thời gian (Big-O)       | O(k * n) (khi k = 3 tương đương O(n))                        | O(n^2) trung bình/xấu nhất (O(n) nếu đã sắp xếp)      |
| Bộ nhớ phụ (Big-O)    | O(n) (do tạo bản sao prices[:])                                 | O(n) (do tạo bản sao prices[:])                             |
| Kết quả đo            | n = 4.000, k = 3: 11.994 so sánh (1.630 ms)                      | n = 4.000, k = 3: 4.019.969 so sánh (966.916 ms)             |
| Dễ đọc, dễ bảo trì | Rất dễ đọc, chỉ gồm 2 vòng lặp for đơn giản            | Dễ đọc, quen thuộc nhưng có vòng while dịch phần tử |
| Phù hợp bối cảnh     | Rất cao — k = 3 nhỏ, gọi nhiều lần vẫn nhanh, đạt Bẫy 5 | Thấp — sắp xếp cả mảng gây thừa việc, dễ treo trang |

## 6. Lựa chọn và lý do

- Lựa chọn: Chọn Giải pháp 1 (kth_cheapest_v1 — Selection Sort từng phần) cho reference_line.
- Lý do: Trong bối cảnh trang đăng bán Lazada, k = 3 cố định rất nhỏ so với số lượng sản phẩm n (vài nghìn món). Theo bảng đo, Giải pháp 1 nhanh hơn Giải pháp 2 gần 600 lần ở n = 4.000 (1.630 ms so với 966.916 ms) và hoàn thành 100 lần gọi ở n = 5.000 chỉ trong 0.1631 giây (đạt Bẫy 5).
- Khi nào lựa chọn này không còn tốt:
  - Khi k gần bằng n (ví dụ tìm giá trung vị k = n // 2): O(k * n) thoái hóa thành O(n^2), mất lợi thế.
  - Khi cần truy vấn nhiều giá trị k khác nhau trên cùng danh mục: gọi lặp Giải pháp 1 sẽ quét mảng nhiều lần; lúc đó nên sắp xếp 1 lần (O(n log n)) hoặc lưu bộ nhớ đệm (cache).

## 7. Chạy tay (k = 3)

Dữ liệu mẫu: [259, 99, 149, 389, 129, 99, 459, 75, 199]

Giải pháp 1 — Selection Sort từng phần (k = 3):

| Lượt | min_idx          | List làm việc sau lượt                 | Số so sánh | Tích lũy |
| ------ | ---------------- | ------------------------------------------ | ------------ | ---------- |
| i = 0  | 7 (giá trị 75) | [75, 99, 149, 389, 129, 99, 459, 259, 199] | 8            | 8          |
| i = 1  | 1 (giá trị 99) | [75, 99, 149, 389, 129, 99, 459, 259, 199] | 7            | 15         |
| i = 2  | 5 (giá trị 99) | [75, 99, 99, 389, 129, 149, 459, 259, 199] | 6            | 21         |

Kết quả: arr[2] = 99 | Tổng: 21 phép so sánh.

Giải pháp 2 — Insertion Sort toàn bộ:

| Lượt | key | List làm việc sau lượt                 | Số so sánh | Tích lũy |
| ------ | --- | ------------------------------------------ | ------------ | ---------- |
| i = 1  | 99  | [99, 259, 149, 389, 129, 99, 459, 75, 199] | 1            | 1          |
| i = 2  | 149 | [99, 149, 259, 389, 129, 99, 459, 75, 199] | 2            | 3          |
| i = 3  | 389 | [99, 149, 259, 389, 129, 99, 459, 75, 199] | 1            | 4          |
| i = 4  | 129 | [99, 129, 149, 259, 389, 99, 459, 75, 199] | 4            | 8          |
| i = 5  | 99  | [99, 99, 129, 149, 259, 389, 459, 75, 199] | 5            | 13         |
| i = 6  | 459 | [99, 99, 129, 149, 259, 389, 459, 75, 199] | 1            | 14         |
| i = 7  | 75  | [75, 99, 99, 129, 149, 259, 389, 459, 199] | 7            | 21         |
| i = 8  | 199 | [75, 99, 99, 129, 149, 199, 259, 389, 459] | 4            | 25         |

Kết quả: arr[2] = 99 | Tổng: 25 phép so sánh.
