# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

Mỗi đơn là list `[mã đơn, người nhận, quận, tiền thu hộ]`. `don_hang.py` xử lý dữ liệu và trả kết quả; `main.py` nhận dữ liệu từ người dùng và in ra màn hình.

| Chức năng / hàm | Đầu vào | Kết quả khi hợp lệ | Trường hợp lỗi hoặc dữ liệu rỗng |
|---|---|---|---|
| `make_orders()` | Không có | Trả về bản sao mới của danh sách mẫu, gồm cả các list con. | Không có lỗi nghiệp vụ. |
| `total_cod(orders)` | `orders: list[list]` | Trả về tuple `(số_đơn, tổng_tiền_thu_hộ)`. | List rỗng trả về `(0, 0)`. |
| `money(amount)` / `format_order(order)` | Số tiền `int` / một đơn `list` | Trả về chuỗi tiền có dấu chấm phân cách hàng nghìn / chuỗi hiển thị thông tin đơn. | Không có xử lý lỗi dữ liệu sai định dạng. |
| `show_orders(orders)` | `orders: list[list]` | In các đơn có số thứ tự và dòng tổng tiền thu hộ. | List rỗng: in `Danh sách đơn đang trống.` |
| `add_order(orders, order_id, recipient, district, amount)` | List đơn; mã, tên, quận dạng chuỗi; tiền là chuỗi số nguyên hoặc `int`. | Chuẩn hóa mã bằng cách bỏ khoảng trắng hai đầu và đổi sang chữ hoa; bỏ khoảng trắng hai đầu tên/quận; thêm đơn vào cuối list và trả về đơn vừa thêm. | Ném `ValueError` với thông báo tương ứng nếu dữ liệu sai; list không đổi. `main.py` in `Lỗi: <thông báo>`. |
| `find_order(orders, order_id)` | `orders: list[list]`, `order_id: str` | Trả về tuple `(đơn_tìm_thấy, số_lần_so_sánh)`. Mã tra cứu được bỏ khoảng trắng hai đầu và đổi sang chữ hoa. | Không tìm thấy trả về `(None, số_lần_đã_so_sánh)`; list rỗng trả về `(None, 0)`. |
| `count_by_district(orders, district)` | `orders: list[list]`, `district: str` | Trả về số đơn trong quận, so sánh không phân biệt hoa thường. | Không có đơn khớp hoặc list rỗng thì trả về `0`. |
| Menu trong `main.py` | Lựa chọn và dữ liệu được nhập dưới dạng chuỗi. | Lựa chọn `1`–`4` chạy chức năng tương ứng; lựa chọn `5` in lời chào và kết thúc. | Lựa chọn menu sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại. Quận tra cứu trống in `Lỗi: Quận không được để trống`. |

Thông báo lỗi của `add_order`:

- Mã trống: `Mã đơn không được để trống`
- Mã trùng: `Mã đơn <mã> đã tồn tại`
- Người nhận trống: `Người nhận không được để trống`
- Quận trống: `Quận không được để trống`
- Tiền không phải số nguyên không âm: `Tiền thu hộ phải là số nguyên không âm`

Mã trùng được kiểm tra sau khi chuẩn hóa nên nhập `gh1001` vẫn khớp với `GH1001`. `add_order` chỉ cập nhật list sau khi mọi dữ liệu hợp lệ; nếu ném `ValueError`, danh sách được giữ nguyên.

## 2. Luồng chương trình

```text
main():
    tạo danh sách làm việc bằng make_orders()
    lặp:
        hiển thị menu và đọc lựa chọn
        nếu lựa chọn là 1:
            nếu list rỗng: in "Danh sách đơn đang trống."
            nếu không: in từng đơn có số thứ tự và tổng COD
        nếu lựa chọn là 2:
            đọc mã, người nhận, quận và tiền thu hộ
            gọi add_order()
            nếu có ValueError: in "Lỗi: <thông báo>"
            nếu thành công: in mã đơn và số đơn hiện có
        nếu lựa chọn là 3:
            đọc mã và gọi find_order()
            in đơn tìm thấy hoặc thông báo không tìm thấy,
            kèm số mã đã so sánh
        nếu lựa chọn là 4:
            đọc tên quận
            nếu tên trống: in thông báo lỗi
            nếu không: đếm đơn và in kết quả
        nếu lựa chọn là 5:
            in lời chào và kết thúc
        nếu lựa chọn không hợp lệ:
            in thông báo lỗi rồi lặp lại
```

`make_orders()` sao chép list ngoài và từng list đơn bên trong, nên việc thêm đơn trong phiên làm việc không làm đổi `SAMPLE_ORDERS`.

## 3. Số lần so sánh của tra cứu

`find_order` duyệt đơn từ đầu danh sách. Mỗi đơn được kiểm tra tương ứng với một lần so sánh mã; khi thấy mã khớp, hàm dừng ngay.

| Trường hợp | Với 5 đơn mẫu | Với `n` đơn |
|---|---:|---:|
| Mã ở đầu danh sách | 1 lần | Tốt nhất: 1 lần |
| Mã ở cuối danh sách | 5 lần | Xấu nhất: `n` lần |
| Không có mã cần tìm | 5 lần | Xấu nhất: `n` lần |

## 4. Big-O

Gọi `n` là số đơn trong danh sách.

| Chức năng / hàm | Big-O thời gian | Lý do |
|---|---:|---|
| `show_orders` | `O(n)` | Duyệt tất cả đơn để định dạng từng dòng và cộng tổng COD. |
| `add_order` | `O(n)` | Kiểm tra mã trùng bằng tìm kiếm tuyến tính; thêm vào cuối list là `O(1)` trung bình. |
| `find_order` | Tốt nhất `O(1)`, xấu nhất `O(n)` | Tìm tuần tự, có thể dừng ở đơn đầu hoặc phải kiểm tra toàn bộ list. |
| `count_by_district` | `O(n)` | Kiểm tra quận của từng đơn để đếm đủ số đơn khớp. |
