# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lộ trình | không có | 1. <điểm 1> -> 2. <điểm 2> -> ... | không có |
| 2. Chèn điểm dừng | vị trí (số nguyên), tên (chuỗi) | Đã chèn vào vị trí <pos>. | Lỗi: Vị trí phải là số nguyên; Lỗi: Vị trí phải từ 1 đến <len + 1>; Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự |
| 3. Xóa điểm dừng | vị trí (số nguyên) | Đã xóa <tên>. | Lỗi: Vị trí phải là số nguyên; Lỗi: Vị trí phải từ 1 đến <len> |
| 4. Sắp lại | chọn 1 (đảo ngược) hoặc 2 (xoay, nhập thêm k là số nguyên) | Đã đảo ngược. hoặc Đã xoay. | Lựa chọn không hợp lệ.; Lỗi: Vị trí phải là số nguyên; Lỗi: Vị trí phải từ 1 đến <len> |
| 5. Thoát | không có | Chúc tài xế giao hàng thuận lợi! | Lựa chọn khác 1-5: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Tạo lộ trình mẫu bằng make_route().
2. Lặp: in menu, đọc lựa chọn.
3. Chọn 1: in các điểm dừng đánh số từ 1, nối bằng -> .
4. Chọn 2: read_pos đọc vị trí, đọc tên; insert_stop kiểm tra vị trí và tên, thêm một ô cuối bằng append, dịch các điểm sang phải từ cuối về vị trí cần chèn, gán tên, trả về số điểm đã dịch.
5. Chọn 3: read_pos đọc vị trí; remove_stop dịch các điểm phía sau sang trái, bỏ ô cuối bằng pop(), trả về tên và số điểm đã dịch.
6. Chọn 4: hiện menu con. Chọn 1 gọi reverse_route, chọn 2 đọc k rồi gọi rotate_route; lựa chọn khác in Lựa chọn không hợp lệ.
7. Mọi ValueError được bắt và in Lỗi: <thông báo>, lộ trình giữ nguyên; quay lại bước 2.
8. Chọn 5: in lời chúc và thoát vòng lặp.

## 3. Số điểm phải dịch

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | 5 (n điểm) | 3 (chèn vào vị trí 3: n - pos + 1) | 0 (vị trí n + 1) | O(n) |
| Xóa | 4 (n - 1 điểm) | 2 (xóa vị trí 3: n - pos) | 0 (vị trí n) | O(n) |

## 4. Xoay bằng ba lần đảo

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu | [Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền] |
| Đảo đoạn sau | [Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà] |
| Đảo cả list | [Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành] |

Số lần đổi chỗ, bộ nhớ phụ: đảo đoạn m phần tử tốn m/2 lần đổi chỗ. Ba lần đảo cộng lại không quá n lần. Thời gian O(n), bộ nhớ phụ O(1) vì đổi chỗ tại chỗ, không tạo list mới.
