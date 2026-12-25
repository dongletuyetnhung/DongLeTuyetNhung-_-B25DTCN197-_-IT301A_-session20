"""Giao diện dòng lệnh Viettel Post Manifest CLI."""

from bang_ke import make_offices, merge_all, receive_item, filter_by_time


def show_menu():
    print("===== VIETTEL POST - BẢNG KÊ BƯU PHẨM =====")
    print("1. Xem các bưu cục")
    print("2. Nhận bưu phẩm")
    print("3. Xem bảng kê chung")
    print("4. Xem bưu phẩm trong khung giờ")
    print("5. Thoát")


def display_manifest(manifest):
    for index, (received_time, code) in enumerate(manifest, start=1):
        print(f"{index}. {received_time} - {code}")


def read_office_number():
    raw_value = input("Bưu cục số: ").strip()
    try:
        if not raw_value or not raw_value.isdigit():
            return None
        return int(raw_value)
    except ValueError:
        return None


def main():
    offices = make_offices()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for index, office in enumerate(offices, start=1):
                print(f"{index}. {office['name']}: {len(office['items'])} bưu phẩm")

        elif choice == "2":
            office_number = read_office_number()
            code = input("Mã bưu phẩm: ").strip()
            time_text = input("Giờ nhận (HH:MM): ").strip()
            success, message = receive_item(offices, office_number, code, time_text)
            print(message if success else f"Lỗi: {message}")

        elif choice == "3":
            manifest, comparisons = merge_all(offices)
            display_manifest(manifest)
            print(f"Tổng {len(manifest)} bưu phẩm, {comparisons} phép so sánh")

        elif choice == "4":
            start_time = input("Giờ bắt đầu (HH:MM): ").strip()
            end_time = input("Giờ kết thúc (HH:MM): ").strip()
            manifest, _ = merge_all(offices)
            result, error = filter_by_time(manifest, start_time, end_time)

            if error:
                print(f"Lỗi: {error}")
            elif not result:
                print("Không có bưu phẩm trong khung giờ này")
            else:
                display_manifest(result)

        elif choice == "5":
            print("Đã thoát")
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")

        print("\n[menu chính]")


if __name__ == "__main__":
    main()
