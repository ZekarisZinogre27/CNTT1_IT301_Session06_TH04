"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng: ").strip()
            if choice == "1":
                if not route:
                    print("Lộ trình đang trống.")
                else:
                    print(" -> ".join(f"{i + 1}. {route[i]}" for i in range(len(route))))
            elif choice == "2":
                pos = read_pos("Chèn vào vị trí: ")
                name = input("Tên điểm dừng: ")
                shifts = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")
            elif choice == "3":
                pos = read_pos("Xóa vị trí: ")
                name, shifts = remove_stop(route, pos)
                print(f"Đã xóa {name} (dịch {shifts} điểm).")
            elif choice == "4":
                print("1. Đảo ngược lộ trình")
                print("2. Xoay lộ trình (bắt đầu từ điểm k)")
                sub = input("Chọn cách sắp lại: ").strip()
                if sub == "1":
                    swaps = reverse_route(route)
                    print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
                elif sub == "2":
                    k = read_pos("Bắt đầu từ điểm thứ: ")
                    swaps = rotate_route(route, k)
                    print(f"Đã xoay ({swaps} lần đổi chỗ).")
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "5":
                print("Chúc tài xế giao hàng thuận lợi!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
