"""Các hàm nghiệp vụ cho Co.opmart Promo Board CLI."""

MIN_PRICE = 1000
MAX_PRICE = 5_000_000


def make_items():
    """Tạo bảng giá mẫu theo đúng thứ tự ngành hàng gửi."""
    return [
        ("Sữa tươi 1L", 32000),
        ("Bánh quy", 39000),
        ("Nước mắm 500ml", 39000),
        ("Dầu ăn 1L", 52000),
        ("Mì gói thùng", 105000),
        ("Gạo ST25 5kg", 165000),
    ]


def normalize_name(name):
    """Chuẩn hóa tên để so sánh: bỏ khoảng trắng hai đầu, không phân biệt hoa thường."""
    return name.strip().casefold()


def is_valid_price(price):
    """Kiểm tra giá là số nguyên nằm trong khoảng cho phép."""
    return type(price) is int and MIN_PRICE <= price <= MAX_PRICE


def merge(left, right):
    """Trộn hai nửa đã được sắp xếp."""
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        left_key = (left[i][1], normalize_name(left[i][0]))
        right_key = (right[j][1], normalize_name(right[j][0]))

        if left_key <= right_key:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort_items(items):
    """Trả về danh sách mới được sắp xếp theo giá tăng dần, rồi theo tên."""
    if len(items) <= 1:
        return items[:]

    middle = len(items) // 2
    left = merge_sort_items(items[:middle])
    right = merge_sort_items(items[middle:])
    return merge(left, right)


def add_item(items, name, price):
    """Thêm sản phẩm; trả về (thành_công, thông_báo)."""
    clean_name = name.strip()

    if not clean_name:
        return False, "Tên sản phẩm không được để trống"

    if not is_valid_price(price):
        return False, "Giá phải là số nguyên từ 1000 đến 5000000"

    for item_name, _ in items:
        if normalize_name(item_name) == normalize_name(clean_name):
            return False, f"Sản phẩm đã có: {clean_name}"

    items.append((clean_name, price))
    return True, f"Đã thêm {clean_name}"


def update_price(items, name, new_price):
    """Đổi giá sản phẩm; trả về (thành_công, thông_báo)."""
    clean_name = name.strip()

    if not clean_name:
        return False, "Tên sản phẩm không được để trống"

    if not is_valid_price(new_price):
        return False, "Giá phải là số nguyên từ 1000 đến 5000000"

    for index, (item_name, old_price) in enumerate(items):
        if normalize_name(item_name) == normalize_name(clean_name):
            items[index] = (item_name, new_price)
            return True, f"Đã đổi giá {item_name}: {old_price} -> {new_price}"

    return False, f"Không có sản phẩm {clean_name}"


def cheapest_items(items, k):
    """Lấy k sản phẩm rẻ nhất, không làm thay đổi danh sách gốc."""
    if type(k) is not int or k < 1 or k > len(items):
        return None
    return merge_sort_items(items)[:k]
