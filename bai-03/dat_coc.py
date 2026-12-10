"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối). Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0. Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        node = Node(value)
        if self.tail is None:
            # Danh sách rỗng: node mới vừa là head vừa là tail
            self.head = node
        else:
            self.tail.next = node
        # tail luôn trỏ node cuối
        self.tail = node

    def get(self, index):
        """Giá trị của node thứ index (đếm từ 0); ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        # Đi index bước từ head; hết danh sách trước khi đủ bước thì chỉ số vượt phạm vi
        current = self.head
        steps = 0
        while current is not None and steps < index:
            current = current.next
            steps += 1
        if current is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        return current.value

    def insert_at(self, index, value):
        """Chèn value để nó đứng ở chỉ số index (0 là trước head, count() là sau tail); ngoài 0..count() báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            # Chèn ở đầu: node mới trỏ vào head cũ rồi trở thành head mới
            node = Node(value, self.head)
            self.head = node
            if self.tail is None:
                # Danh sách rỗng: node mới cũng là tail
                self.tail = node
            return
        # Tìm node đứng ngay trước vị trí chèn (chỉ số index - 1); không có nghĩa là index vượt count()
        previous = self.head
        steps = 0
        while previous is not None and steps < index - 1:
            previous = previous.next
            steps += 1
        if previous is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        # Gán liên kết của node mới trước, rồi mới sửa liên kết của node đứng trước
        node = Node(value, previous.next)
        previous.next = node
        # Chèn sau tail thì node mới thành tail
        if previous is self.tail:
            self.tail = node

    def remove_at(self, index):
        """Xóa node ở chỉ số index, trả về giá trị; ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or self.head is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            # Xóa head: head dời sang node sau; không còn node nào thì tail cũng về None
            value = self.head.value
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return value
        # Tìm node đứng ngay trước node cần xóa
        previous = self.head
        steps = 0
        while previous is not None and steps < index - 1:
            previous = previous.next
            steps += 1
        if previous is None or previous.next is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        target = previous.next
        # Nối node đứng trước bỏ qua node bị xóa
        previous.next = target.next
        # Xóa node cuối thì tail lùi về node đứng trước
        if target is self.tail:
            self.tail = previous
        return target.value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Mã khách viết hoa, bỏ khoảng trắng; sai dạng báo ValueError("Mã khách phải có dạng KH và 3 chữ số"),
    đã có báo ValueError("Khách <mã> đã có trong danh sách")."""
    code = text.strip().upper()
    digits = code[2:]
    # Đúng dạng: KH và đúng 3 chữ số 0-9
    if len(code) != 5 or code[:2] != "KH" or not (digits.isascii() and digits.isdigit()):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    # Đã có trong danh sách thì không nhận nữa (duyệt từ head)
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError("Khách " + code + " đã có trong danh sách")
        current = current.next
    return code


def parse_position(text, largest):
    """Vị trí (số nguyên 1..largest). Không phải số nguyên: ValueError("Vị trí phải là số nguyên");
    ngoài khoảng: ValueError("Vị trí phải từ 1 đến <largest>")."""
    text = text.strip()
    # Cho phép một dấu + hoặc - đứng đầu; phần còn lại chỉ gồm chữ số 0-9 (loại "a", "1.5", rỗng)
    digits = text[1:] if text[:1] in ("+", "-") else text
    if not (digits.isascii() and digits.isdigit()):
        raise ValueError("Vị trí phải là số nguyên")
    position = int(text)
    if position < 1 or position > largest:
        raise ValueError("Vị trí phải từ 1 đến " + str(largest))
    return position


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    code = check_code(customers, text)
    customers.add_last(code)
    # Khách mới ở cuối nên vị trí bằng số khách hiện có
    return code, customers.count()


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí 1..count()+1; trả về (mã, vị trí). Kiểm tra mã trước, vị trí sau."""
    code = check_code(customers, text)
    position = parse_position(position_text, customers.count() + 1)
    # Vị trí người dùng đếm từ 1, chỉ số trong lớp đếm từ 0
    customers.insert_at(position - 1, code)
    return code, position


def cancel_at(customers, position_text):
    """Hủy suất ở vị trí 1..count(); trả về (mã, vị trí). Danh sách rỗng báo ValueError("Danh sách đặt cọc đang trống")."""
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    position = parse_position(position_text, total)
    code = customers.remove_at(position - 1)
    return code, position


def page(customers, start_text):
    """Tối đa PAGE_SIZE khách từ vị trí start (1..count()): list các cặp (vị trí, mã)."""
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    start = parse_position(start_text, total)
    # Đi tới node ở vị trí start rồi lấy tối đa PAGE_SIZE node liên tiếp (trang cuối có thể ít hơn)
    current = customers.head
    for _ in range(start - 1):
        current = current.next
    result = []
    position = start
    while current is not None and len(result) < PAGE_SIZE:
        result.append((position, current.value))
        current = current.next
        position += 1
    return result
