# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | (["KH01", "KH02", "KH01", "KH03", "KH01"], 2) | ['KH01'] | ['KH01'] | Đúng | ['KH01'] / ['KH01'] |
| 2 | (["KH01", "KH02", "KH01"], 2) | ['KH01'] | [] | Sai | ['KH01'] / ['KH01'] |
| 3 | (["KH03", "KH01", "KH03", "KH01"], 2) | ['KH01', 'KH03'] | ['KH03', 'KH01'] | Sai | ['KH01', 'KH03'] / ['KH01', 'KH03'] |
| 4 | (["KH01", "KH02", "KH03"], 2) | [] | [] | Đúng | [] / [] |
| 5 | ([], 2) | [] | [] | Đúng | [] / [] |
| 6 | (["KH02", "KH01", "KH02", "KH01"], 1) | ['KH01', 'KH02'] | ['KH02', 'KH01'] | Sai | ['KH01', 'KH02'] / ['KH01', 'KH02'] |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | (["KH01", "KH02", "KH01"], 2) | if buyers.count(b) > min_orders and b not in result: | Dùng dấu > thay vì >= nên khách có số đơn bằng đúng min_orders bị bỏ sót. |
| 2 | (["KH03", "KH01", "KH03", "KH01"], 2) | return result | Thêm khách theo thứ tự gặp trong buyers mà không sắp xếp tăng dần theo mã trước khi trả về. |
| 3 | (["KH01", "KH01", "KH01", "KH01"], 2) | if buyers.count(b) > min_orders and b not in result: | Đặt buyers.count(b) trước b not in result nên dù khách đã có trong result, các đơn sau của khách đó vẫn bị đếm lại từ đầu. |

### Chạy tay lỗi 1

Với buyers = ["KH01", "KH02", "KH01"] và min_orders = 2, ban đầu result = []:
- Lượt 1 (b = "KH01"): buyers.count("KH01") bằng 2. Điều kiện 2 > 2 sai nên bỏ qua.
- Lượt 2 (b = "KH02"): buyers.count("KH02") bằng 1. Điều kiện 1 > 2 sai nên bỏ qua.
- Lượt 3 (b = "KH01"): buyers.count("KH01") bằng 2. Điều kiện 2 > 2 sai nên bỏ qua.
Hàm trả về [] trong khi KH01 có đủ 2 đơn.

### Chạy tay lỗi 2

Với buyers = ["KH03", "KH01", "KH03", "KH01"] và min_orders = 2, ban đầu result = []:
- Lượt 1 (b = "KH03"): có 2 đơn (sau khi sửa dấu >= thì thỏa mãn) và chưa có trong result -> result thành ["KH03"].
- Lượt 2 (b = "KH01"): có 2 đơn và chưa có trong result -> result thành ["KH03", "KH01"].
- Lượt 3 và 4: cả hai mã đều đã nằm trong result nên bỏ qua.
Hàm trả về ["KH03", "KH01"] chưa xếp tăng dần, đúng phải là ["KH01", "KH03"].

### Chạy tay lỗi 3

Với buyers = ["KH01", "KH01", "KH01", "KH01"] và min_orders = 2:
- Lượt 1 (b = "KH01"): gọi buyers.count("KH01") duyệt hết 4 phần tử, thêm "KH01" vào result.
- Lượt 2, 3, 4 (b = "KH01"): vì vế trái buyers.count(b) viết trước b not in result nên cả 3 lượt sau vẫn chạy lại count() duyệt đủ 4 phần tử mỗi lần rồi mới kiểm tra vế phải.

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: Vòng lặp chạy n lần, mỗi lần gọi buyers.count(b) duyệt qua toàn bộ n phần tử của danh sách nên tổng số lần so sánh là n * n = n^2 lần.

Số lần so sánh của in result: Nếu không có khách nào đủ điều kiện thì vế trước của phép and sai nên in result chạy 0 lần. Trường hợp xấu nhất khi cả n khách đều đủ điều kiện (ví dụ min_orders = 1), ở lượt thứ i danh sách result có i phần tử nên tổng số lần so sánh là 0 + 1 + 2 + ... + (n - 1) = n(n - 1)/2 lần.

Big-O thời gian: O(n^2) ; bộ nhớ phụ: O(n)

Thời gian đo với 50.000 đơn: 14,2 giây (Python 3.14, máy Windows 11, CPU Core i5)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp for b in buyers | Giữ | Vẫn dùng được cho hàm cơ bản loyal_customers để duyệt các đơn hàng. |
| buyers.count(b) > min_orders | Sửa | Đổi dấu > thành >= để lấy cả những khách có số đơn bằng đúng min_orders. |
| b not in result và append | Sửa | Đảo b not in result lên trước buyers.count(b) >= min_orders để tránh đếm lại khách đã có trong kết quả. |
| Giá trị trả về result | Sửa | Gọi result.sort() trước khi return result để danh sách mã khách xếp tăng dần. |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Sai thực tế vì vòng lặp lồng với count() và tìm kiếm tuyến tính tốn O(n^2) thời gian, còn result có thể chứa tới n phần tử nên bộ nhớ phụ là O(n). |

## 5. Giải pháp thứ hai

Ý tưởng: Dùng một từ điển (dict) để đếm số đơn của từng khách trong một lần duyệt danh sách buyers. Sau đó duyệt qua từ điển, giữ lại các mã khách có số đơn từ min_orders trở lên rồi sắp xếp kết quả tăng dần.

Mã giả:

```text
Hàm loyal_customers_fast(buyers, min_orders):
    Tạo từ điển rỗng counts
    Duyệt từng mã b trong buyers:
        counts[b] = counts.get(b, 0) + 1

    Tạo list rỗng result
    Duyệt từng cặp (b, total) trong counts:
        Nếu total >= min_orders:
            Thêm b vào result

    Sắp xếp result tăng dần
    Trả về result
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n^2) | O(n log n) (trường hợp xấu nhất khi có n khách khác nhau) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | 14,2 giây | 0,008 giây |
| Dễ đọc | Ngắn, dễ hiểu với người mới học | Rõ ràng, tách bạch bước đếm và bước lọc |
| Phù hợp với 100 đơn / 50.000 đơn | Ổn với 100 đơn, rất chậm khi lên 50.000 đơn | Chạy nhanh cho cả 100 đơn và 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do: Chọn giải pháp thứ hai (loyal_customers_fast). Dữ liệu đơn hàng của cả quý thường lên tới hàng chục nghìn đơn, nếu dùng cách O(n^2) sẽ mất mười mấy giây cho mỗi lần chạy, trong khi dùng từ điển chỉ mất vài mili-giây mà kết quả vẫn chính xác.