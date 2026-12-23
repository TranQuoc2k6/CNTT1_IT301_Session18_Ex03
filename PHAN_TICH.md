# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu | Menu phụ (`1` hoặc `2`) | Từng dòng `<mã> \| <HH:MM> \| <phim> \| <k> ghế trống` (0 ghế in `Hết vé`), cuối in `(xếp xong sau <k> lượt)` | - Cùng khóa: mã nhỏ hơn trước (`S1` trước `S5`)<br>- Lịch đã xếp dừng sau `1` lượt; lệch 1 cặp kề chạy `2` lượt<br>- Menu phụ sai: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`<br>- Không đổi lịch gốc |
| 2. Thêm suất chiếu | `code`, `film`, `time_text`, `seats_text` (`str`) | `Đã thêm suất <MÃ>` | - Mã trống/trùng: `Lỗi: Mã suất trống hoặc đã có: <MÃ>`<br>- Phim trống: `Lỗi: Tên phim không được để trống`<br>- Giờ sai: `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`<br>- Ghế sai: `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| 3. Đặt vé | `code`, `qty_text` (`str`) | `Đặt vé thành công. Còn <k> ghế` | - Không có suất: `Lỗi: Không có suất <MÃ>`<br>- Vé ngoài `1..10`/chữ: `Lỗi: Số vé phải từ 1 đến 10`<br>- Thiếu ghế/hết vé: `Lỗi: Suất <MÃ> chỉ còn <k> ghế` (không trừ ghế) |
| Menu chính (`4` thoát) | `choice: str` (`1`–`4`) | Chức năng tương ứng; `4` in `Tạm biệt!` | Ngoài `1`–`4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo `shows = make_shows()` (5 suất mẫu `S1`–`S5`).
2. Lặp vô hạn: gọi `show_menu()` và đọc `choice`.
3. Rẽ nhánh:
   - `1`: vào `view_menu(shows)` → in menu phụ (`1. Theo giờ chiếu`, `2. Theo ghế trống`), đọc `pick`.
     - `1` → `sort_shows(shows, "gio")`, `2` → `sort_shows(shows, "ghe")`, khác → báo lỗi menu phụ và quay lại menu chính.
     - In từng suất (`0` ghế in `Hết vé`) và `(xếp xong sau <k> lượt)`.
   - `2`: nhập thông tin suất mới, gọi `add_show(...)` trong `try/except ValueError`.
   - `3`: nhập mã suất và số vé, gọi `book(...)` trong `try/except ValueError`.
   - `4`: in `Tạm biệt!` và dừng.
   - Khác `1`–`4`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Hàm so sánh cho hai cách xếp

Hàm `comes_before(a, b, mode)` trả về `True` nếu suất `a` phải đứng trước suất `b`:

- **Theo giờ (`mode = "gio"`):**
  - Nếu `a[2] != b[2]` → `a[2] < b[2]` (chuỗi `"HH:MM"` đủ 2 chữ số nên so trực tiếp đúng thứ tự thời gian).
  - Nếu cùng giờ → `a[0] < b[0]` (mã nhỏ hơn đứng trước).
- **Theo ghế trống (`mode = "ghe"`):**
  - Nếu `a[3] != b[3]` → `a[3] > b[3]` (nhiều ghế trống hơn đứng trước).
  - Nếu cùng số ghế → `a[0] < b[0]` (mã nhỏ hơn đứng trước).

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước
- **B1.** Chép lịch gốc sang list mới `result = [show[:] for show in shows]` để không đổi `shows`. Nếu `n == 0`, trả `([], 0)`.
- **B2.** Đặt `passes = 0`. Lặp `i` từ `0` đến `n - 2`:
  - Đặt `swapped = False`, tăng `passes += 1`.
  - Lặp `j` từ `0` đến `n - 2 - i`: nếu `comes_before(result[j + 1], result[j], mode)` thì đổi chỗ `result[j]` và `result[j + 1]`, đặt `swapped = True`.
  - Nếu `swapped == False` → dừng vòng lặp sớm (`break`).
- **B3.** Trả về `(result, passes)`.

### Lưu đồ

```mermaid
flowchart TD
    A["Bắt đầu: result = bản chép shows"] --> B{"n == 0?"}
    B -- "Có" --> C["Trả ([], 0)"]
    B -- "Không" --> D["passes = 0; i = 0"]
    D --> E{"i < n - 1?"}
    E -- "Không" --> K["Trả (result, passes)"]
    E -- "Có" --> F["swapped = False; passes += 1; j = 0"]
    F --> G{"j < n - 1 - i?"}
    G -- "Có" --> H{"result[j+1] đứng trước result[j]?"}
    H -- "Có" --> I["Đổi chỗ; swapped = True"]
    H -- "Không" --> J["j += 1"]
    I --> J
    J --> G
    G -- "Hết" --> L{"swapped?"}
    L -- "False" --> K
    L -- "True" --> M["i += 1"]
    M --> E
```

### Chạy tay xếp theo giờ (`"gio"`) trên 5 suất mẫu

Ban đầu: `[S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)]`.

| Lượt | List sau lượt | `swapped` |
|---|---|---|
| 1 | `[S2(09:15), S3(14:00), S4(10:45), S1(19:30), S5(21:50)]` | `True` |
| 2 | `[S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)]` | `True` |
| 3 | `[S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)]` | `False` → dừng |

- **Vì sao lượt 3 không đổi chỗ mà vẫn phải chạy:** Ở lượt 2 có đổi chỗ (`S4` và `S3`), nên thuật toán chưa có bằng chứng chắc chắn rằng toàn bộ các cặp còn lại đều đã đúng thứ tự. Nó bắt buộc phải duyệt thêm lượt 3 để xác nhận không còn cặp nghịch thế nào (`swapped = False`), lúc đó mới dừng sớm.
