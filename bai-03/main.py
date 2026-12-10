"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def view_menu(customers):
    """Chức năng 1: xem toàn bộ hoặc một trang 3 khách."""
    print("1. Toàn bộ  2. Một trang 3 khách")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        print(customers.to_text())
        print("Tổng: " + str(customers.count()) + " khách")
    elif choice == "2":
        start_text = input("Từ vị trí: ")
        for position, code in page(customers, start_text):
            print(str(position) + ". " + code)
    else:
        print("Lựa chọn không hợp lệ.")


def deposit_menu(customers):
    """Chức năng 2: khách đặt cọc (thêm cuối)."""
    text = input("Mã khách: ")
    code, position = deposit(customers, text)
    print("Đã nhận cọc của " + code + ", vị trí " + str(position) + ".")


def prioritize_menu(customers):
    """Chức năng 3: chèn khách ưu tiên vào vị trí do quản lý chọn."""
    text = input("Mã khách: ")
    position_text = input("Vị trí chèn: ")
    code, position = prioritize(customers, text, position_text)
    print("Đã chèn " + code + " vào vị trí " + str(position) + ".")


def cancel_menu(customers):
    """Chức năng 4: hủy suất theo vị trí."""
    position_text = input("Vị trí hủy: ")
    code, position = cancel_at(customers, position_text)
    print("Đã hủy suất của " + code + " (vị trí " + str(position) + ").")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                view_menu(customers)
            elif choice == "2":
                deposit_menu(customers)
            elif choice == "3":
                prioritize_menu(customers)
            elif choice == "4":
                cancel_menu(customers)
            elif choice == "5":
                print("Đã lưu danh sách đặt cọc. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            # Lỗi dữ liệu nhập: báo rồi quay lại menu, không dừng chương trình
            print("Lỗi: " + str(error))
        except EOFError:
            # Hết dữ liệu nhập: thoát êm
            print()
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
