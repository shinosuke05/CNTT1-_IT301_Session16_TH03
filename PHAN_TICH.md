# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu | Lựa chọn menu phụ sub (str: "1" hoặc "2") | In danh sách suất đã sắp xếp: <mã> \| <giờ> \| <tên phim> \| <số ghế> ghế trống (nếu 0 ghế in Hết vé), cuối danh sách in (xếp xong sau <k> lượt) | Menu phụ khác "1", "2": Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2. (Không sửa lịch gốc; cùng khóa thì mã nhỏ hơn trước) |
| 2. Thêm suất chiếu | code (str), film (str), time_text (str), seats_text (str) | Đã thêm suất <MÃ> (mã được chuẩn hóa chữ hoa) | Mã trống/trùng: Lỗi: Mã suất trống hoặc đã có: <mã><br>Tên phim trống: Lỗi: Tên phim không được để trống<br>Giờ sai (07:59, 24:00, 9:15, 09:60, 09-15, chữ): Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59<br>Ghế sai (<0, >200, không phải số nguyên): Lỗi: Số ghế phải là số nguyên từ 0 đến 200 |
| 3. Đặt vé | code (str), qty_text (str) | Đặt vé thành công. Còn <k> ghế | Mã không tồn tại: Lỗi: Không có suất <mã><br>Số vé sai (0, 11, chữ): Lỗi: Số vé phải từ 1 đến 10<br>Vượt quá ghế còn lại / hết vé: Lỗi: Suất <mã> chỉ còn <k> ghế |
| 4. Thoát | "4" (str) | Tạm biệt! và kết thúc chương trình | Menu chính khác "1"–"4": Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình (cả menu phụ)
1. Khởi tạo shows = make_shows() (5 suất mẫu).
2. Lặp vô hạn while True:
   - Gọi show_menu() để in menu chính.
   - Đọc choice = input("Chọn chức năng (1-4): ").strip().
   - Nếu choice == "1" (Xem suất chiếu):
     - In menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống).
     - Đọc sub = input("Xếp theo (1-2): ").strip().
     - Nếu sub == "1" → mode = "gio"; nếu sub == "2" → mode = "ghe"; ngược lại in Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2. rồi quay lại đầu vòng lặp.
     - Gọi sorted_list, passes = sort_shows(shows, mode).
     - Duyệt sorted_list, in từng dòng (0 ghế → Hết vé), cuối cùng in (xếp xong sau <passes> lượt).
   - Nếu choice == "2" (Thêm suất chiếu):
     - Nhập mã suất, tên phim, giờ chiếu, số ghế trống.
     - Gọi add_show(...) trong khối try...except ValueError. Hợp lệ thì in Đã thêm suất <MÃ>, lỗi thì in Lỗi: <thông báo>.
   - Nếu choice == "3" (Đặt vé):
     - Nhập mã suất và số vé.
     - Gọi book(...) trong khối try...except ValueError. Hợp lệ thì in Đặt vé thành công. Còn <k> ghế, lỗi thì in Lỗi: <thông báo>.
   - Nếu choice == "4" (Thoát):
     - In Tạm biệt! và break.
   - Trường hợp khác: In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4..

## 3. Hàm so sánh cho hai cách xếp
Định nghĩa hàm _comes_before(a, b, mode) trả về True khi suất a cần đứng trước suất b:
- Xếp theo giờ (mode == "gio"): So sánh a[2] và b[2] (giờ dạng HH:MM). Giờ sớm hơn đứng trước (a[2] < b[2]). Nếu cùng giờ thì mã suất nhỏ hơn đứng trước (a[0] < b[0]).
- Xếp theo ghế trống (mode == "ghe"): So sánh a[3] và b[3] (số ghế trống). Nhiều ghế hơn đứng trước (a[3] > b[3]). Nếu cùng số ghế thì mã suất nhỏ hơn đứng trước (a[0] < b[0]).

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay
1. Tạo bản sao sâu từng dòng result = [show[:] for show in shows] để không sửa lịch gốc.
2. Nếu n = len(result) == 0, trả về ([], 0).
3. Khởi tạo passes = 0.
4. Lặp i từ 0 đến n - 1:
   - Tăng passes += 1, đặt cờ swapped = False.
   - Lặp j từ 0 đến n - 2 - i:
     - Nếu _comes_before(result[j + 1], result[j], mode) đúng: hoán đổi result[j] và result[j + 1], đặt swapped = True.
   - Nếu swapped == False: dừng sớm (break).
5. Trả về (result, passes).
