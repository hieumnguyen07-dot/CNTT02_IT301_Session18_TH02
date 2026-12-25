"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""

MIN_PRICE = 1000
MAX_PRICE = 5000000


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    if not isinstance(text, str):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    cleaned = text.strip()
    if not cleaned or not cleaned.isdigit():
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    price = int(cleaned)
    if price < MIN_PRICE or price > MAX_PRICE:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    return price


def _normalize_name(name):
    """Chuẩn hóa tên để so sánh không phân biệt hoa thường và bỏ khoảng trắng hai đầu."""
    return name.strip().casefold()


def find_index(items, name):
    """Vị trí sản phẩm có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target = _normalize_name(name)
    for idx, (item_name, _) in enumerate(items):
        if _normalize_name(item_name) == target:
            return idx
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, cleaned_name) != -1:
        raise ValueError(f"Sản phẩm đã có: {cleaned_name}")
    price = check_price(price_text)
    items.append((cleaned_name, price))
    return cleaned_name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có; trả (tên, giá cũ, giá mới)."""
    cleaned_name = name.strip()
    idx = find_index(items, cleaned_name)
    if idx == -1:
        raise ValueError(f"Không có sản phẩm {cleaned_name}")
    new_price = check_price(price_text)
    current_name, old_price = items[idx]
    items[idx] = (current_name, new_price)
    return (current_name, old_price, new_price)


def comes_first(x, y):
    """True nếu x đứng trước hoặc ngang y: giá nhỏ hơn, cùng giá thì tên nhỏ hơn hoặc bằng."""
    name_x, price_x = x
    name_y, price_y = y
    if price_x != price_y:
        return price_x < price_y
    return name_x.casefold() <= name_y.casefold()


def _merge(left, right):
    """Trộn hai danh sách đã sắp xếp thành một danh sách mới, giữ tính ổn định."""
    merged = []
    i = 0
    j = 0
    len_left = len(left)
    len_right = len(right)

    while i < len_left and j < len_right:
        if comes_first(left[i], right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    if i < len_left:
        merged.extend(left[i:])
    if j < len_right:
        merged.extend(right[j:])
    return merged


def merge_sort_items(items):
    """List MỚI xếp giá tăng dần, cùng giá theo tên; Merge sort tự viết (cắt tại len // 2); không sửa items."""
    n = len(items)
    if n <= 1:
        return list(items)
    mid = n // 2
    left_sorted = merge_sort_items(items[:mid])
    right_sorted = merge_sort_items(items[mid:])
    return _merge(left_sorted, right_sorted)


def cheapest(items, k_text):
    """k sản phẩm rẻ nhất (k từ 1 đến số sản phẩm), theo thứ tự tăng dần."""
    n = len(items)
    cleaned_k = k_text.strip()
    if not cleaned_k or not cleaned_k.isdigit():
        raise ValueError(f"Số sản phẩm phải từ 1 đến {n}")
    k = int(cleaned_k)
    if n == 0 or k < 1 or k > n:
        raise ValueError(f"Số sản phẩm phải từ 1 đến {n}")
    sorted_items = merge_sort_items(items)
    return sorted_items[:k]
