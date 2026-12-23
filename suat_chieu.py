"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [
        ["S1", "Mắt Biếc 2", "19:30", 42],
        ["S2", "Lật Mặt 8", "09:15", 120],
        ["S3", "Mắt Biếc 2", "14:00", 5],
        ["S4", "Hoạt hình Tí Hon", "10:45", 0],
        ["S5", "Lật Mặt 8", "21:50", 42],
    ]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    clean = str(text).strip()
    if len(clean) != 5 or clean[2] != ":":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hh_str, mm_str = clean[:2], clean[3:]
    if not (hh_str.isdigit() and mm_str.isdigit()):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hh, mm = int(hh_str), int(mm_str)
    if not (8 <= hh <= 23 and 0 <= mm <= 59):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return clean


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    target = str(code).strip().upper()
    for show in shows:
        if show[0].upper() == target:
            return show
    raise ValueError(f"Không có suất {target}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    clean_code = str(code).strip().upper()
    if not clean_code:
        raise ValueError(f"Mã suất trống hoặc đã có: {clean_code}")
    for show in shows:
        if show[0].upper() == clean_code:
            raise ValueError(f"Mã suất trống hoặc đã có: {clean_code}")

    clean_film = str(film).strip()
    if not clean_film:
        raise ValueError("Tên phim không được để trống")

    clean_time = check_time(time_text)

    seats_str = str(seats_text).strip()
    try:
        seats = int(seats_str)
    except ValueError:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([clean_code, clean_film, clean_time, seats])
    return clean_code


def _comes_before(a, b, mode):
    """Trả True nếu suất a phải đứng trước suất b theo chế độ mode."""
    if mode == "gio":
        # Giờ tăng dần; cùng giờ thì theo mã tăng dần
        if a[2] != b[2]:
            return a[2] < b[2]
        return a[0] < b[0]
    else:
        # Số ghế trống giảm dần; cùng số ghế thì theo mã tăng dần
        if a[3] != b[3]:
            return a[3] > b[3]
        return a[0] < b[0]


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode 'gio': giờ tăng dần, 'ghe': ghế giảm dần."""
    result = [show[:] for show in shows]
    n = len(result)
    if n == 0:
        return [], 0

    passes = 0
    for i in range(n):
        passes += 1
        swapped = False
        for j in range(0, n - 1 - i):
            if _comes_before(result[j + 1], result[j], mode):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)

    qty_str = str(qty_text).strip()
    try:
        qty = int(qty_str)
    except ValueError:
        raise ValueError("Số vé phải từ 1 đến 10")
    if qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")

    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= qty
    return show[3]