"""Chương trình menu dòng lệnh cho bưu cục GHTK. Chạy: python main.py"""
from don_hang import add_order, count_by_district, find_order, format_order, make_orders, money, total_cod


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: in danh sách có số thứ tự và dòng tổng; danh sách rỗng in "Danh sách đơn đang trống."."""
    if not orders:
        print("Danh sách đơn đang trống.")
        return
    for index, order in enumerate(orders, start=1):
        print(f"{index}. {format_order(order)}")
    order_count, total_amount = total_cod(orders)
    print(
        f"Tổng: {order_count} đơn, thu hộ {money(total_amount)}đ"
    )


def add_menu(orders):
    """Chức năng 2: hỏi mã, người nhận, quận, tiền thu hộ; in kết quả hoặc "Lỗi: <thông báo>"."""
    order_id = input("Nhập mã đơn: ")
    recipient = input("Nhập người nhận: ")
    district = input("Nhập quận: ")
    amount = input("Nhập tiền thu hộ (đồng): ")

    try:
        added_order = add_order(orders, order_id, recipient, district, amount)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    print(f"Đã thêm đơn {added_order[0]}. Hiện có {len(orders)} đơn.")


def find_menu(orders):
    """Chức năng 3: hỏi mã đơn, in đơn tìm thấy hoặc thông báo không tìm thấy, kèm số mã đã so sánh."""
    order_id = input("Nhập mã đơn: ").strip().upper()
    order, comparisons = find_order(orders, order_id)
    if order is None:
        print(
            f"Không tìm thấy đơn {order_id} "
            f"(đã so sánh {comparisons} mã)."
        )
        return
    print(
        f"Tìm thấy: {format_order(order)} "
        f"(đã so sánh {comparisons} mã)."
    )


def district_menu(orders):
    """Chức năng 4: hỏi tên quận, in số đơn; tên trống in "Lỗi: Quận không được để trống"."""
    district = input("Nhập tên quận: ").strip()
    if not district:
        print("Lỗi: Quận không được để trống")
        return

    count = count_by_district(orders, district)
    print(f"Quận {district} có {count} đơn.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    orders = make_orders()
    actions = {
        "1": show_orders,
        "2": add_menu,
        "3": find_menu,
        "4": district_menu,
    }
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            return
        action = actions.get(choice)
        if action is None:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue
        action(orders)


if __name__ == "__main__":
    main()