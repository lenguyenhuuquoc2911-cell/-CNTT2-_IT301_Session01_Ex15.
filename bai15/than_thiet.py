"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Duyệt từng đơn, bỏ qua nếu đã thêm vào kết quả, ngược lại đếm số đơn của khách đó.
    # Độ phức tạp: O(n^2), bộ nhớ phụ O(n).
    result = []
    for b in buyers:
        if b not in result and buyers.count(b) >= min_orders:
            result.append(b)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    counts = {}
    for b in buyers:
        counts[b] = counts.get(b, 0) + 1

    result = []
    for b, total in counts.items():
        if total >= min_orders:
            result.append(b)

    result.sort()
    return result


if __name__ == "__main__":
    # Đoạn chạy thử: đổi dãy mã khách và ngưỡng dưới đây để thử các bộ dữ liệu của bạn
    buyers = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    min_orders = 2
    print("Danh sách đơn:", buyers)
    print(f"Khách có từ {min_orders} đơn:", loyal_customers(buyers, min_orders))