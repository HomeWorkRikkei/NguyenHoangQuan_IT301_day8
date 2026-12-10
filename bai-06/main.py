"""Chương trình menu dòng lệnh lệnh chuyển tiền chờ Agribank. Chạy: python main.py"""
from lenh_cho import make_line, money, submit, pending_total, process, bench_drain, memory_per_item

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
    print("1. Xem lệnh chờ")
    print("2. Nhập lệnh")
    print("3. Xử lý lệnh")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def show_pending(line):
    """Chức năng 1: in từng lệnh và tổng."""
    current = line.head
    while current is not None:
        code, account, amount = current.value
        print(code + " | " + account + " | " + money(amount))
        current = current.next
    print("Tổng: " + str(line.size) + " lệnh, " + money(pending_total(line)))


def submit_menu(line):
    """Chức năng 2: nhập lệnh mới."""
    account_text = input("Tài khoản nhận: ")
    amount_text = input("Số tiền: ")
    code, _, amount = submit(line, account_text, amount_text)
    print("Đã nhập " + code + ": " + money(amount) + ". Còn " + str(line.size) + " lệnh chờ.")


def process_menu(line):
    """Chức năng 3: xử lý k lệnh theo thứ tự nhập."""
    k_text = input("Số lệnh cần xử lý: ")
    for code, _, amount in process(line, k_text):
        print("Đã xử lý " + code + ": " + money(amount))
    print("Còn " + str(line.size) + " lệnh chờ.")


def benchmark_menu():
    """Chức năng 4: đo pop(0) và remove_first, rồi bộ nhớ mỗi phần tử."""
    print("n | pop(0) (ms) | remove_first (ms)")
    for n, list_ms, line_ms in bench_drain(SIZES):
        print(str(n) + " | " + format(list_ms, ".1f") + " | " + format(line_ms, ".1f"))
    slot_bytes, node_bytes = memory_per_item()
    print("Bộ nhớ mỗi phần tử: list " + format(slot_bytes, "g") + " byte, node " + format(node_bytes, "g") + " byte")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    line = make_line()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_pending(line)
            elif choice == "2":
                submit_menu(line)
            elif choice == "3":
                process_menu(line)
            elif choice == "4":
                benchmark_menu()
            elif choice == "5":
                print("Agribank cảm ơn quý khách!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            # Lỗi dữ liệu nhập: báo rồi quay lại menu, không dừng chương trình
            print("Lỗi: " + str(error))
        except EOFError:
            # Hết dữ liệu nhập: thoát êm
            print()
            print("Agribank cảm ơn quý khách!")
            break


if __name__ == "__main__":
    main()
