"""Nghiệp vụ lệnh chuyển tiền chờ xử lý tại Agribank.

Lệnh là tuple (mã lệnh, số tài khoản nhận, số tiền). Lệnh được xử lý theo thứ tự nhập: lấy ở head, nhập ở tail.
Danh sách lệnh là danh sách liên kết đơn có head, tail, size. Không dùng list Python để lưu danh sách lệnh.
"""
import sys
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class OrderLine:
    """Danh sách liên kết đơn có head, tail, size; issued là số lệnh đã cấp mã."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.issued = 0

    def add_last(self, value):
        """Thêm value sau tail, tăng size."""
        node = Node(value)
        if self.tail is None:
            # Danh sách rỗng: node mới vừa là head vừa là tail
            self.head = node
        else:
            # Nối thẳng sau tail, không phải đi từ head
            self.tail.next = node
        self.tail = node
        self.size += 1

    def remove_first(self):
        """Lấy và trả về giá trị ở head, giảm size; rỗng báo IndexError("danh sách rỗng, không có phần tử để lấy")."""
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")
        node = self.head
        # head dời sang node kế tiếp, không dịch phần tử nào
        self.head = node.next
        if self.head is None:
            # Vừa lấy node cuối cùng: tail cũng phải về None
            self.tail = None
        self.size -= 1
        return node.value


def money(value):
    """Có sẵn. 2500000 -> "2.500.000đ"."""
    return f"{value:,}".replace(",", ".") + "đ"


def submit(line, account_text, amount_text):
    """Nhập lệnh: tài khoản đủ 13 chữ số, số tiền là số nguyên 10.000 đến 500.000.000. Mã lệnh "LC" + số lệnh đã cấp (4 chữ số).
    Lỗi: "Số tài khoản phải gồm 13 chữ số", "Số tiền phải là số nguyên từ 10.000 đến 500.000.000". Trả về lệnh vừa nhập."""
    # 1. Tài khoản: bỏ khoảng trắng hai đầu, đúng 13 chữ số 0-9
    account = account_text.strip()
    if len(account) != 13 or not (account.isascii() and account.isdigit()):
        raise ValueError("Số tài khoản phải gồm 13 chữ số")
    # 2. Số tiền: chỉ gồm chữ số 0-9 (loại thập phân, âm, rỗng) và nằm trong khoảng cho phép
    digits = amount_text.strip()
    if not (digits.isascii() and digits.isdigit()) or not 10000 <= int(digits) <= 500000000:
        raise ValueError("Số tiền phải là số nguyên từ 10.000 đến 500.000.000")
    # Hợp lệ mới cấp mã; issued chỉ tăng, nên mã không bao giờ dùng lại sau khi xử lý
    line.issued += 1
    order = ("LC" + str(line.issued).zfill(4), account, int(digits))
    line.add_last(order)
    return order


def make_line():
    """Có sẵn. Danh sách mẫu 4 lệnh."""
    line = OrderLine()
    for account, amount in [("1500201234567", "2500000"), ("3100205551234", "15000000"),
                            ("1500209876543", "750000"), ("5400201112223", "120000000")]:
        submit(line, account, amount)
    return line


def pending_total(line):
    """Tổng số tiền các lệnh đang chờ, duyệt từ head."""
    total = 0
    current = line.head
    while current is not None:
        total += current.value[2]
        current = current.next
    return total


def process(line, k_text):
    """Xử lý tối đa k lệnh (k nguyên dương) theo thứ tự, trả về list lệnh đã xử lý.
    Lỗi: "Số lệnh phải là số nguyên dương"; không còn lệnh: "Không có lệnh chờ xử lý"."""
    # Kiểm tra k trước (lỗi dữ liệu nhập), rồi mới xét có lệnh để xử lý không
    digits = k_text.strip()
    if not (digits.isascii() and digits.isdigit()) or int(digits) < 1:
        raise ValueError("Số lệnh phải là số nguyên dương")
    if line.size == 0:
        raise ValueError("Không có lệnh chờ xử lý")
    processed = []
    remaining = int(digits)
    # k lớn hơn số lệnh thì xử lý hết: dừng khi đủ k hoặc hết lệnh
    while remaining > 0 and line.size > 0:
        processed.append(line.remove_first())
        remaining -= 1
    return processed


def bench_drain(sizes, number=1):
    """Với từng n: dựng sẵn list và OrderLine n phần tử (không tính giờ), đo (ms) lấy hết từ đầu bằng pop(0) và bằng remove_first.
    Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    rows = []
    timer = timeit.default_timer
    for n in sizes:
        list_seconds = 0.0
        line_seconds = 0.0
        for _ in range(number):
            # Dựng dữ liệu NGOÀI phần tính giờ (bẫy 2); lấy hết nên mỗi lần đo phải dựng lại
            items = list(range(n))
            start = timer()
            for _ in range(n):
                items.pop(0)
            list_seconds += timer() - start
            line = OrderLine()
            for value in range(n):
                line.add_last(value)
            start = timer()
            for _ in range(n):
                line.remove_first()
            line_seconds += timer() - start
        # Trung bình một lần, đổi sang mili giây
        rows.append((n, list_seconds / number * 1000, line_seconds / number * 1000))
    return rows


def memory_per_item():
    """Byte cho mỗi phần tử: list = (getsizeof([0] * 1000) - getsizeof([])) / 1000; node = getsizeof(Node(0)) + getsizeof(Node(0).__dict__).
    Không tính bộ nhớ của chính giá trị. Trả về (byte mỗi ô list, byte mỗi node)."""
    slot_bytes = (sys.getsizeof([0] * 1000) - sys.getsizeof([])) / 1000
    # Khởi động trước: vài chục node đầu tiên của tiến trình có từ điển thuộc tính to hơn mức ổn định
    # (số đo giảm dần rồi dừng ở một giá trị), nên tạo trước một loạt node để đo đúng giá trị ổn định
    for _ in range(100):
        Node(0).__dict__
    # Node gồm chính đối tượng và từ điển thuộc tính (value, next) đi kèm
    sample = Node(0)
    node_bytes = sys.getsizeof(sample) + sys.getsizeof(sample.__dict__)
    return slot_bytes, node_bytes
