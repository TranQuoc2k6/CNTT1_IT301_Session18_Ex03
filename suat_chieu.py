"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    clean = text.strip()
    if len(clean) != 5 or clean[2] != ":":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    hh = clean[:2]
    mm = clean[3:]
    # Kiểm tra toàn bộ là chữ số ASCII trước khi ép int để tránh lỗi và ký tự lạ
    if not (hh.isascii() and hh.isdigit() and mm.isascii() and mm.isdigit()):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    hour = int(hh)
    minute = int(mm)
    if hour < 8 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return clean


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    target = code.strip().upper()
    for show in shows:
        if show[0].upper() == target:
            return show
    raise ValueError(f"Không có suất {target}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    clean_code = code.strip().upper()
    if not clean_code:
        raise ValueError(f"Mã suất trống hoặc đã có: {clean_code}")
    for show in shows:
        if show[0].upper() == clean_code:
            raise ValueError(f"Mã suất trống hoặc đã có: {clean_code}")

    clean_film = film.strip()
    if not clean_film:
        raise ValueError("Tên phim không được để trống")

    clean_time = check_time(time_text)

    clean_seats = seats_text.strip()
    if not (clean_seats.isascii() and clean_seats.isdigit()):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    seats = int(clean_seats)
    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([clean_code, clean_film, clean_time, seats])
    return clean_code


def comes_before(a, b, mode):
    """True nếu suất a phải đứng trước suất b theo chế độ mode."""
    if mode == "gio":
        # Chuỗi giờ HH:MM đủ 2 chữ số nên so trực tiếp theo thứ tự thời gian được
        if a[2] != b[2]:
            return a[2] < b[2]
        return a[0] < b[0]

    # mode == "ghe": ghế trống giảm dần; bằng nhau thì mã nhỏ hơn trước
    if a[3] != b[3]:
        return a[3] > b[3]
    return a[0] < b[0]


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if mode not in ("gio", "ghe"):
        raise ValueError("Chế độ xếp phải là gio hoặc ghe")

    # Tạo bản chép để không làm thay đổi lịch gốc
    result = [show[:] for show in shows]
    n = len(result)
    if n == 0:
        return (result, 0)

    passes = 0
    for i in range(n - 1):
        swapped = False
        passes += 1
        for j in range(n - 1 - i):
            if comes_before(result[j + 1], result[j], mode):
                temp = result[j]
                result[j] = result[j + 1]
                result[j + 1] = temp
                swapped = True
        # Không có lần đổi chỗ nào nghĩa là đã đúng thứ tự, dừng sớm
        if not swapped:
            break
    return (result, passes)


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)

    clean_qty = qty_text.strip()
    if not (clean_qty.isascii() and clean_qty.isdigit()):
        raise ValueError("Số vé phải từ 1 đến 10")
    qty = int(clean_qty)
    if qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")

    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= qty
    return show[3]
