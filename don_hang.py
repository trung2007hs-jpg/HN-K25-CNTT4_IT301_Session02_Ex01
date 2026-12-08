SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Tạo bản sao độc lập của danh sách đơn mẫu."""
    return [order.copy() for order in SAMPLE_ORDERS]

def _normalize_order_id(order_id):
    """Chuẩn hóa mã đơn bằng cách bỏ khoảng trắng và viết hoa."""
    return order_id.strip().upper() if isinstance(order_id, str) else ""

def _find_order_with_comparisons(orders, order_id):
    """Tìm đơn và trả kèm số mã đã so sánh."""
    normalized_id = _normalize_order_id(order_id)
    comparisons = 0
    for order in orders:
        comparisons += 1
        if _normalize_order_id(order[0]) == normalized_id:
            return order, comparisons
    return None, comparisons

def find_order(orders, order_id):
    """Tìm đơn theo mã và trả kèm số lần so sánh."""
    return _find_order_with_comparisons(orders, order_id)

def money(amount):
    """Định dạng số tiền với dấu chấm phân cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")

def format_order(order):
    """Tạo chuỗi hiển thị thông tin của một đơn hàng."""
    order_id, recipient, district, amount = order
    return f"{order_id} | {recipient} | {district} | {money(amount)}đ"

def total_cod(orders):
    """Trả về số đơn và tổng tiền thu hộ."""
    return len(orders), sum(order[3] for order in orders)

def add_order(orders, order_id, recipient, district, amount):
    """Kiểm tra dữ liệu rồi thêm đơn mới vào cuối danh sách."""
    normalized_id = _normalize_order_id(order_id)
    if not normalized_id:
        raise ValueError("Mã đơn không được để trống")
    existing_order, _ = find_order(orders, normalized_id)
    if existing_order is not None:
        raise ValueError(f"Mã đơn {normalized_id} đã tồn tại")

    normalized_recipient = (
        recipient.strip() if isinstance(recipient, str) else ""
    )
    if not normalized_recipient:
        raise ValueError("Người nhận không được để trống")
    normalized_district = district.strip() if isinstance(district, str) else ""
    if not normalized_district:
        raise ValueError("Quận không được để trống")
    if isinstance(amount, bool):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    if isinstance(amount, str):
        try:
            amount = int(amount.strip())
        except ValueError:
            raise ValueError("Tiền thu hộ phải là số nguyên không âm") from None
    elif not isinstance(amount, int):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    if amount < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    new_order = [
        normalized_id,
        normalized_recipient,
        normalized_district,
        amount,
    ]
    orders.append(new_order)
    return new_order

def find_orders_by_id(orders, order_id):
    """Tìm đơn theo mã và trả về số lần so sánh."""
    return find_order(orders, order_id)

def count_by_district(orders, district):
    """Đếm số đơn thuộc quận, không phân biệt chữ hoa và chữ thường."""
    normalized_district = district.strip().casefold()
    return sum(1 for order in orders if order[2].strip().casefold() == normalized_district)
