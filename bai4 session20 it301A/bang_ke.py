"""Các hàm nghiệp vụ cho Viettel Post Manifest CLI."""

import re
from datetime import datetime


def make_offices():
    """Tạo dữ liệu mẫu: mỗi bưu cục đã được xếp theo giờ nhận."""
    return [
        {
            "name": "Cầu Giấy",
            "items": [
                ("07:10", "VP1001"),
                ("08:20", "VP1003"),
                ("10:00", "VP1005"),
            ],
        },
        {
            "name": "Hà Đông",
            "items": [
                ("07:10", "VP1002"),
                ("09:00", "VP1004"),
            ],
        },
        {
            "name": "Long Biên",
            "items": [
                ("08:00", "VP1006"),
                ("09:30", "VP1007"),
                ("11:30", "VP1008"),
            ],
        },
    ]


def check_time(time_text):
    """Kiểm tra giờ HH:MM trong khoảng 06:00 đến 21:00."""
    if not isinstance(time_text, str) or not re.fullmatch(r"\d{2}:\d{2}", time_text):
        return False

    try:
        parsed_time = datetime.strptime(time_text, "%H:%M")
    except ValueError:
        return False

    return "06:00" <= time_text <= "21:00" and parsed_time.strftime("%H:%M") == time_text


def normalize_code(code):
    """Chuẩn hóa mã bưu phẩm để so sánh không phân biệt hoa thường."""
    return code.strip().upper()


def is_valid_code(code):
    """Mã phải gồm VP và đúng 4 chữ số."""
    return isinstance(code, str) and re.fullmatch(r"VP\d{4}", code.strip(), re.IGNORECASE) is not None


def merge_two(left, right):
    """Trộn hai danh sách đã xếp; khi cùng giờ, phần tử bên trái được ưu tiên."""
    result = []
    i = 0
    j = 0
    comparisons = 0

    while i < len(left) and j < len(right):
        comparisons += 1
        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result, comparisons


def merge_all(offices):
    """Trộn lần lượt từng bưu cục, trả về (bảng_kê_mới, số_phép_so_sánh)."""
    result = []
    total_comparisons = 0

    for office in offices:
        result, comparisons = merge_two(result, office["items"])
        total_comparisons += comparisons

    return result, total_comparisons


def receive_item(offices, office_number, code, time_text):
    """Nhận bưu phẩm; trả về (thành_công, thông_báo)."""
    # Kiểm tra theo đúng thứ tự được yêu cầu.
    if type(office_number) is not int or not 1 <= office_number <= len(offices):
        return False, f"Bưu cục phải từ 1 đến {len(offices)}"

    clean_code = normalize_code(code)
    if not is_valid_code(code):
        return False, "Mã bưu phẩm phải có dạng VP và 4 chữ số"

    for office in offices:
        for _, existing_code in office["items"]:
            if normalize_code(existing_code) == clean_code:
                return False, f"Mã bưu phẩm đã có: {clean_code}"

    if not check_time(time_text):
        return False, "Giờ phải có dạng HH:MM từ 06:00 đến 21:00"

    selected_office = offices[office_number - 1]
    if selected_office["items"] and time_text < selected_office["items"][-1][0]:
        last_time = selected_office["items"][-1][0]
        return False, (
            "Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục "
            f"({last_time})"
        )

    selected_office["items"].append((time_text, clean_code))
    return True, f"Đã nhận {clean_code} tại bưu cục {selected_office['name']}"


def filter_by_time(manifest, start_time, end_time):
    """Lọc bảng kê theo khoảng giờ, tính cả hai đầu."""
    if not check_time(start_time):
        return None, "Giờ phải có dạng HH:MM từ 06:00 đến 21:00"
    if not check_time(end_time):
        return None, "Giờ phải có dạng HH:MM từ 06:00 đến 21:00"
    if start_time > end_time:
        return None, "Giờ bắt đầu không được muộn hơn giờ kết thúc"

    return [item for item in manifest if start_time <= item[0] <= end_time], None
