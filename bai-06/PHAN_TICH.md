# Phân tích và thiết kế: lệnh chờ Agribank

Mỗi lệnh là tuple `(mã lệnh, số tài khoản nhận, số tiền)`. Danh sách lệnh là danh sách liên kết đơn có `head`, `tail`, `size`; `issued` là số lệnh đã cấp mã (chỉ tăng). Lệnh nhập sau nằm ở `tail`, lệnh xử lý lấy ở `head`. Mọi lỗi dữ liệu (`ValueError`) được `main()` bắt và in `Lỗi: <thông báo>`, chương trình quay lại menu chính, không dừng.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lệnh chờ | Không nhập | Mỗi lệnh một dòng `LC0001 \| 1500201234567 \| 2.500.000đ`, cuối cùng `Tổng: 4 lệnh, 138.250.000đ` | Không có lệnh nào: chỉ in `Tổng: 0 lệnh, 0đ` |
| 2. Nhập lệnh | Tài khoản nhận (chuỗi), số tiền (chuỗi) | `Đã nhập LC0005: 5.000.000đ. Còn 5 lệnh chờ.` (mã `LC` + số lệnh đã cấp, 4 chữ số; thêm sau `tail`) | Bẫy 4: tài khoản không đủ 13 chữ số (thiếu, thừa, có chữ, rỗng): `Lỗi: Số tài khoản phải gồm 13 chữ số`. Số tiền ngoài khoảng, thập phân, âm, rỗng, chữ: `Lỗi: Số tiền phải là số nguyên từ 10.000 đến 500.000.000`. Tài khoản kiểm tra trước, số tiền sau. Lỗi thì không cấp mã (`issued` không tăng), danh sách giữ nguyên. Bẫy 1: sau khi lấy hết lệnh, lệnh nhập tiếp có mã **tiếp theo** (`LC0006`), không dùng lại mã cũ |
| 3. Xử lý lệnh | `k`: số lệnh cần xử lý (chuỗi, số nguyên dương) | Mỗi lệnh một dòng `Đã xử lý LC0001: 2.500.000đ`, rồi `Còn 3 lệnh chờ.`; `k` lớn hơn số lệnh thì xử lý hết (`Còn 0 lệnh chờ.`) | `k` không phải số nguyên dương (`0`, `x`, `-1`, rỗng): `Lỗi: Số lệnh phải là số nguyên dương` (kiểm tra **trước**, kể cả khi hết lệnh). Hết lệnh chờ: `Lỗi: Không có lệnh chờ xử lý`. Bẫy 1: lấy lệnh cuối cùng thì `head`, `tail` về `None`, `size` về 0 |
| 4. Đo so sánh với list | Không nhập | Bảng `n \| pop(0) (ms) \| remove_first (ms)` với n = 10000, 20000, 40000, rồi `Bộ nhớ mỗi phần tử: list 8 byte, node 136 byte` | Bẫy 2: dựng dữ liệu nằm ngoài phần tính giờ. Bẫy 3: số byte lấy bằng `sys.getsizeof` trên chính máy chạy |
| 5. Thoát | Không | `Agribank cảm ơn quý khách!` | Không có bẫy |
| Menu chính | Chọn 1-5 (chuỗi) | Chạy chức năng tương ứng, rồi in lại menu | Giá trị khác (chữ, 0, rỗng...): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Các hàm trong `lenh_cho.py` không gọi `input()`, `print()`; chỉ `main.py` làm việc với bàn phím và màn hình. `add_last` và `remove_first` không duyệt danh sách (không có `while`, `for`) và không dùng list Python.

## 2. Luồng chương trình

```text
main():
    line = make_line()                               # 4 lệnh mẫu, issued = 4
    lặp mãi:
        in menu chính; đọc lựa chọn (bỏ khoảng trắng hai đầu)
        thử:
            "1": duyệt từ head, in từng lệnh; in "Tổng: <size> lệnh, <pending_total(line)>"
            "2": đọc tài khoản, đọc số tiền; lệnh = submit(line, tài khoản, số tiền)
                   tài khoản sai -> ValueError; số tiền sai -> ValueError
                   issued += 1; mã = "LC" + issued (4 chữ số); add_last(lệnh)
                   in "Đã nhập <mã>: <tiền>. Còn <size> lệnh chờ."
            "3": đọc k; danh sách = process(line, k)
                   k không phải số nguyên dương -> ValueError; size == 0 -> ValueError
                   lặp tối đa k lần và khi size > 0: remove_first()
                   in "Đã xử lý <mã>: <tiền>" cho từng lệnh, rồi "Còn <size> lệnh chờ."
            "4": in bảng bench_drain((10000, 20000, 40000)); in bộ nhớ memory_per_item()
            "5": in lời chào, thoát vòng lặp
            khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        bắt ValueError: in "Lỗi: " + thông báo (quay lại menu)

add_last(value):                       # không duyệt, O(1)
    node = Node(value)
    nếu tail là None: head = node
    ngược lại: tail.next = node
    tail = node; size += 1

remove_first():                        # không duyệt, O(1)
    head là None: IndexError("danh sách rỗng, không có phần tử để lấy")
    node = head; head = node.next
    nếu head là None: tail = None      # vừa lấy node cuối cùng
    size -= 1; trả về node.value

bench_drain(sizes, number):
    với mỗi n:
        dựng list n phần tử (không tính giờ); bắt giờ; n lần items.pop(0); dừng giờ
        dựng OrderLine n phần tử (không tính giờ); bắt giờ; n lần remove_first(); dừng giờ
        trả về (n, ms list, ms danh sách liên kết), trung bình `number` lần
```

## 3. Thời gian

n là số phần tử.

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | `pop(0)`: **O(n)** | `remove_first`: **O(1)** | `pop(0)` phải dịch n - 1 phần tử còn lại lên một ô để lấp chỗ trống ở ô 0. `remove_first` chỉ đổi `head = head.next` (và `tail`, `size` khi cần), không dịch gì |
| Lấy hết n phần tử | **O(n²)**: tổng số phần tử phải dịch là (n - 1) + (n - 2) + ... + 0 = n(n - 1) / 2 | **O(n)**: n lần O(1) | Với n = 10.000: khoảng 50 triệu phần tử bị dịch; n = 20.000: khoảng 200 triệu; n = 40.000: khoảng 800 triệu |

Phiên bản Python, máy đo: Python 3.12.3, Linux; số liệu là trung bình một lần từ chức năng 4 (dữ liệu dựng ngoài phần tính giờ), mỗi lần chạy lại lệch chút ít:

| n | pop(0) (ms) | remove_first (ms) |
|---|---|---|
| 10.000 | 5,1 | 0,9 |
| 20.000 | 26,6 | 1,7 |
| 40.000 | 119,9 | 3,5 |

Khi n gấp đôi: `pop(0)` tăng khoảng **4 đến 5 lần** (5,1 → 26,6 → 119,9; hệ số 5,2 rồi 4,5), phù hợp O(n²) (lý thuyết gấp 4 lần); `remove_first` tăng khoảng **2 lần** (0,9 → 1,7 → 3,5), phù hợp O(n). Ở n = 40.000 danh sách liên kết lấy hết nhanh hơn khoảng 34 lần (119,9 / 3,5), và khoảng cách còn rộng ra khi n lớn hơn. (Đề ghi số tham khảo trên máy soạn đề, Python 3.10: 124,7 và 7,0 ở n = 40.000; xu hướng giống nhau, giá trị tuyệt đối khác theo máy.)

## 4. Bộ nhớ

Số đo bằng `sys.getsizeof` theo công thức của đề, trên máy này (Python 3.12.3). Không tính bộ nhớ của chính giá trị (tuple lệnh), vì phần này giống nhau ở cả hai cách.

| Thành phần | Byte |
|---|---|
| Mỗi ô của list: `(getsizeof([0] * 1000) - getsizeof([])) / 1000` | **8** |
| Đối tượng `Node` (`getsizeof(Node(0))`) | 48 |
| Từ điển thuộc tính của node (`getsizeof(Node(0).__dict__)`, chứa `value` và `next`) | 88 |
| Mỗi node = 48 + 88 | **136** |

Vì sao node tốn hơn ô list: ô list chỉ là **một con trỏ 8 byte** tới giá trị, còn mỗi node là **một đối tượng Python đầy đủ**: có phần đầu đối tượng (bộ đếm tham chiếu, con trỏ kiểu...) và một từ điển thuộc tính riêng để giữ hai thuộc tính `value`, `next`. Các thuộc tính này bản thân chỉ là hai con trỏ, nhưng phần "cấu trúc đối tượng" và từ điển đi kèm tốn thêm vài chục byte mỗi node. Tỉ lệ: 136 / 8 = 17 lần.

Với 40.000 lệnh: chênh lệch = (136 - 8) × 40.000 = 5.120.000 byte, tức **5000 KiB** (khoảng 4,9 MiB) tính riêng phần "khung" của phần tử.

Lưu ý khi đo: trong một tiến trình mới, vài chục node đầu tiên có từ điển thuộc tính to hơn mức ổn định (số đo giảm dần từ 344 xuống 136 byte rồi dừng). Vì vậy `memory_per_item` tạo trước một loạt node rồi mới đo, để ra đúng con số ổn định; không khởi động trước thì lần đo đầu cho số cao giả tạo. Con số 136 ở Python 3.12.3 khác 152 ở Python 3.10 của máy soạn đề, vì cách Python tổ chức bộ nhớ đối tượng đổi theo phiên bản.

## 5. Kết luận

Trả lời chuyên viên vận hành: **có**, mỗi node tốn nhiều bộ nhớ hơn một ô list: 136 byte so với 8 byte (gấp 17 lần), tức thêm khoảng 5 MB cho 40.000 lệnh. Đây là mức nhỏ với máy chủ ngày nay. Đổi lại thời gian xử lý hết hàng đợi giảm từ O(n²) xuống O(n): ở 40.000 lệnh từ 119,9 ms xuống 3,5 ms (nhanh khoảng 34 lần) và còn rõ hơn khi ngày cao điểm có hàng chục nghìn lệnh. Vì lệnh xử lý theo thứ tự nhập (lấy ở đầu, nhập ở cuối), danh sách liên kết có `head`, `tail` là lựa chọn phù hợp cho Agribank; chỉ khi bộ nhớ cực kỳ eo hẹp thì mới cân nhắc đánh đổi, và khi đó nên dùng cấu trúc hàng đợi có sẵn như `collections.deque` (lấy đầu O(1), ít tốn bộ nhớ hơn node tự viết) thay vì quay lại `pop(0)`.
