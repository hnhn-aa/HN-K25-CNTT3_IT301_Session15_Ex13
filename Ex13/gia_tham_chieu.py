"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices.

    Ý tưởng: Selection Sort từng phần — chỉ chạy k lượt đầu tiên trên bản sao
    của prices để đưa k giá nhỏ nhất về đầu danh sách, sau đó trả về arr[k - 1].
    Độ phức tạp thời gian: O(k * n)
    Độ phức tạp bộ nhớ phụ: O(n)
    """
    arr = prices[:]
    n = len(arr)
    for i in range(k):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr[k - 1]


def kth_cheapest_v2(prices, k):
    """Giải pháp 2: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices.

    Ý tưởng: Insertion Sort toàn bộ — sắp xếp tăng dần toàn bộ bản sao
    của prices rồi trả về phần tử tại vị trí k - 1.
    Độ phức tạp thời gian: O(n^2) trung bình/xấu nhất, O(n) khi đã có thứ tự
    Độ phức tạp bộ nhớ phụ: O(n)
    """
    arr = prices[:]
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr[k - 1]


def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp đã chọn; kiểm tra dữ liệu trước.

    Thứ tự kiểm tra: danh mục rỗng -> k ngoài khoảng [1, n] -> tính bằng kth_cheapest_v1.
    Độ phức tạp thời gian: O(k * n)
    Độ phức tạp bộ nhớ phụ: O(n)
    """
    n = len(prices)
    if n == 0:
        return "Không có sản phẩm"
    if k < 1 or k > n:
        return f"k phải từ 1 đến {n}"
    price = kth_cheapest_v1(prices, k)
    return f"Giá thấp thứ {k}: {price} nghìn"


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)