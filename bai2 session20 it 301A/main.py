"""Giao diện dòng lệnh Co.opmart Promo Board CLI."""

from khuyen_mai import (
    make_items,
    merge_sort_items,
    add_item,
    update_price,
    cheapest_items,
)


def show_menu():
    print("===== CO.OPMART - KHUYẾN MÃI CUỐI TUẦN =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm sản phẩm")
    print("3. Đổi giá")
    print("4. Xem k sản phẩm rẻ nhất")
    print("5. Thoát")


def read_price(prompt):
    """Đọc giá dạng số nguyên; dữ liệu sai được trả về None."""
    raw_price = input(prompt).strip()
    try:
        # Chỉ chấp nhận chuỗi biểu diễn số nguyên, không nhận số thập phân.
        if not raw_price or any(char not in "0123456789" for char in raw_price):
            return None
        return int(raw_price)
    except ValueError:
        return None


def display_items(items):
    for index, (name, price) in enumerate(items, start=1):
        print(f"{index}. {name} - {price} đ")


def main():
    items = make_items()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_items(merge_sort_items(items))

        elif choice == "2":
            name = input("Tên sản phẩm: ").strip()
            price = read_price("Giá (đồng): ")
            success, message = add_item(items, name, price)
            if success:
                print(message)
            else:
                print(f"Lỗi: {message}")

        elif choice == "3":
            name = input("Tên sản phẩm cần đổi giá: ").strip()
            new_price = read_price("Giá mới (đồng): ")
            success, message = update_price(items, name, new_price)
            if success:
                print(message)
            else:
                print(f"Lỗi: {message}")

        elif choice == "4":
            raw_k = input("Số sản phẩm muốn xem: ").strip()
            try:
                if not raw_k or any(char not in "0123456789" for char in raw_k):
                    raise ValueError
                k = int(raw_k)
            except ValueError:
                k = 0

            result = cheapest_items(items, k)
            if result is None:
                print(f"Lỗi: Số sản phẩm phải từ 1 đến {len(items)}")
            else:
                display_items(result)

        elif choice == "5":
            print(f"Đã thoát. Số sản phẩm: {len(items)}")
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")

        print("\n[menu chính]")


if __name__ == "__main__":
    main()
