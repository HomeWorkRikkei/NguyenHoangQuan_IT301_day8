# Phân tích và thiết kế: đặt cọc CellphoneS

Danh sách đặt cọc là danh sách liên kết đơn có `head` (khách đặt sớm nhất) và `tail` (khách cuối). Vị trí người dùng nhập đếm từ 1, chỉ số trong lớp `PreorderList` đếm từ 0 (vị trí k tương ứng chỉ số k - 1). Mọi lỗi dữ liệu (`ValueError`) được `main()` bắt và in `Lỗi: <thông báo>`, chương trình quay lại menu chính, không dừng.

## 1. Input / Output

Danh sách mẫu: `KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None` (n = 5).

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách, cách xem `1` (toàn bộ) | Lựa chọn (chuỗi) | `KH101 -> KH102 -> ... -> None` rồi `Tổng: 5 khách` | Danh sách rỗng: `None` và `Tổng: 0 khách` |
| 1. Xem danh sách, cách xem `2` (một trang 3 khách) | Vị trí bắt đầu (chuỗi, số nguyên 1..n) | Tối đa 3 dòng `<vị trí>. <mã>`, ví dụ từ vị trí 4: `4. KH104`, `5. KH105` | Bẫy 3, trang cuối: từ vị trí n - 1 chỉ có 2 khách. Bẫy 4: `Lỗi: Vị trí phải là số nguyên` (chữ, `1.5`, rỗng); `Lỗi: Vị trí phải từ 1 đến 5` (0, 6, âm; giới hạn theo số khách hiện tại). Danh sách rỗng: `Lỗi: Danh sách đặt cọc đang trống`. Cách xem khác: `Lựa chọn không hợp lệ.` |
| 2. Khách đặt cọc | Mã khách (chuỗi, bỏ khoảng trắng, không phân biệt hoa thường) | `Đã nhận cọc của KH106, vị trí 6.` (thêm sau `tail`, vị trí bằng số khách hiện có) | Bẫy 5: sai dạng (`K12`, `KH12`, `KH1234`, `KHabc`, rỗng): `Lỗi: Mã khách phải có dạng KH và 3 chữ số`; đã có: `Lỗi: Khách KH102 đã có trong danh sách`. Khi lỗi danh sách giữ nguyên |
| 3. Chèn khách ưu tiên | Mã khách (chuỗi), vị trí (chuỗi, số nguyên 1..n + 1) | `Đã chèn KH200 vào vị trí 1.` | Bẫy 1: vị trí n + 1 phải cập nhật `tail`. Bẫy 2: vị trí 1 đổi `head`; danh sách rỗng thì node mới vừa là `head` vừa là `tail`. Bẫy 4: `Lỗi: Vị trí phải là số nguyên`; `Lỗi: Vị trí phải từ 1 đến 9` (khi đang có 8 khách; giới hạn là n + 1). Bẫy 5: kiểm tra **mã trước, vị trí sau** (mã đã có và vị trí sai thì báo mã đã có) |
| 4. Hủy suất theo vị trí | Vị trí (chuỗi, số nguyên 1..n) | `Đã hủy suất của KH201 (vị trí 8).` | Bẫy 1: hủy vị trí n phải lùi `tail`. Bẫy 2: hủy vị trí 1 đổi `head`, hủy node duy nhất đưa `head`, `tail` về `None`. Bẫy 4: `Lỗi: Vị trí phải là số nguyên`; `Lỗi: Vị trí phải từ 1 đến 8`. Bẫy 5, danh sách trống: `Lỗi: Danh sách đặt cọc đang trống` |
| 5. Thoát | Không | `Đã lưu danh sách đặt cọc. Tạm biệt!` | Không có bẫy |
| Menu chính | Chọn 1-5 (chuỗi) | Chạy chức năng tương ứng, rồi in lại menu | Giá trị khác (chữ, 0, rỗng...): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Các hàm trong `dat_coc.py` không gọi `input()`, `print()`; chỉ `main.py` làm việc với bàn phím và màn hình. Các phương thức `count`, `add_last`, `get`, `insert_at`, `remove_at` không dùng list Python để lưu danh sách.

## 2. Luồng chương trình

```text
main():
    customers = make_list()
    lặp mãi:
        in menu chính; đọc lựa chọn (bỏ khoảng trắng hai đầu)
        thử:
            "1": đọc cách xem
                   "1": in customers.to_text() và "Tổng: <count()> khách"
                   "2": đọc vị trí bắt đầu; in từng cặp (vị trí, mã) của page(customers, vị trí)
                   khác: in "Lựa chọn không hợp lệ."
            "2": đọc mã; (mã, vị trí) = deposit(customers, mã)
                   check_code: chuẩn hóa, kiểm tra dạng, kiểm tra trùng -> ValueError
                   add_last(mã); vị trí = count()
            "3": đọc mã, đọc vị trí; (mã, vị trí) = prioritize(customers, mã, vị trí)
                   check_code trước; parse_position(vị trí, count() + 1) sau
                   insert_at(vị trí - 1, mã)
            "4": đọc vị trí; (mã, vị trí) = cancel_at(customers, vị trí)
                   count() == 0 -> ValueError("Danh sách đặt cọc đang trống")
                   parse_position(vị trí, count()); remove_at(vị trí - 1)
            "5": in lời chào, thoát vòng lặp
            khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        bắt ValueError: in "Lỗi: " + thông báo (quay lại menu)

insert_at(index, value):                          # index đếm từ 0, 0..count()
    index < 0: IndexError
    index == 0:
        node = Node(value, head); head = node
        nếu tail là None: tail = node             # danh sách rỗng
        trả về
    previous = đi index - 1 bước từ head          # node đứng ngay trước vị trí chèn
    previous là None (index > count()): IndexError
    node = Node(value, previous.next)              # liên kết của node mới trước
    previous.next = node                           # rồi mới sửa liên kết node đứng trước
    nếu previous là tail: tail = node

remove_at(index):                                  # index đếm từ 0, 0..count()-1
    index < 0 hoặc danh sách rỗng: IndexError
    index == 0:
        value = head.value; head = head.next
        nếu head là None: tail = None
        trả về value
    previous = đi index - 1 bước từ head
    previous là None hoặc previous.next là None: IndexError
    target = previous.next
    previous.next = target.next                    # bỏ qua target
    nếu target là tail: tail = previous
    trả về target.value
```

## 3. Sơ đồ con trỏ khi chèn, hủy

Danh sách mẫu (n = 5), `head` ở `KH101`, `tail` ở `KH105`:

```text
head                                       tail
 |                                          |
KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None
```

**Chèn vào vị trí 1 (chỉ số 0), khách `KH200`.** Không cần duyệt. `KH200.next` đổi từ chưa có thành `KH101`; **đổi `head`**, `tail` giữ nguyên (danh sách không rỗng).

```text
 head                                              tail
  |                                                 |
KH200 --> KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None
 (1) node mới Node("KH200", head): KH200.next = KH101
 (2) head = KH200
```

Danh sách rỗng: node mới vừa là `head` vừa là `tail` (cả hai đổi).

**Chèn vào giữa, vị trí 3 (chỉ số 2), khách `KH200`.** Đi tới node đứng trước là `KH102`; node đổi `next`: `KH200` (mới, gán trước) rồi `KH102`; `head`, `tail` không đổi.

```text
head                                         tail
 |                                            |
KH101 -> KH102 -+  +-> KH103 -> KH104 -> KH105 -> None
                |  |
                v  |
              KH200 +
 (1) KH200.next = KH102.next      (KH200 -> KH103)
 (2) KH102.next = KH200           (KH102 -> KH200)
 Kết quả: KH101 -> KH102 -> KH200 -> KH103 -> KH104 -> KH105 -> None
```

**Chèn vào vị trí n + 1 = 6 (chỉ số 5), khách `KH200`.** Node đứng trước là `tail` (`KH105`): `KH200.next = KH105.next = None` rồi `KH105.next = KH200`; **đổi `tail`** sang `KH200`; `head` không đổi.

```text
head                                                  tail (cũ)    tail (mới)
 |                                                      |             |
KH101 -> KH102 -> KH103 -> KH104 -> KH105 --> KH200 --> None
 (1) KH200.next = KH105.next (None)
 (2) KH105.next = KH200
 (3) tail = KH200
```

Nếu quên (3), lần `add_last` tiếp theo nối vào sau `KH105` và ghi đè `KH200`.

**Hủy vị trí n = 5 (chỉ số 4).** Đi tới node đứng trước là `KH104`; `target = KH105 = tail`. `KH104.next = target.next = None`; **đổi `tail`** về `KH104`; `head` không đổi.

```text
head                           tail (mới)    tail (cũ, bị bỏ)
 |                               |             |
KH101 -> KH102 -> KH103 -> KH104 -> None       KH105
 (1) previous = KH104, target = KH105
 (2) KH104.next = KH105.next (None)
 (3) tail = KH104
```

Hủy vị trí 1: `head = head.next`; nếu danh sách chỉ có một node thì `head` về `None` và `tail` cũng phải về `None`. Hủy ở giữa: chỉ `previous.next` đổi (`head`, `tail` giữ nguyên).

## 4. Số node đi qua và Big-O

Vị trí k (đếm từ 1); n là số khách. "Số node đi qua" tính các node mà con trỏ duyệt đứng lên, kể cả node đứng trước vị trí cần sửa.

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| `count` | n (duyệt hết) | O(n) |
| `add_last` | 0 (nối thẳng sau `tail`) | O(1) |
| `get(i)` (chỉ số i = k - 1) | k | O(k), tệ nhất O(n) |
| `insert_at` (vị trí k) | k = 1: 0 node (sửa `head`); k >= 2: k - 1 node (đi tới node thứ k - 1) | O(k), tệ nhất O(n) (vị trí n + 1 đi qua n node) |
| `remove_at` (vị trí k) | k = 1: 0 node (sửa `head`); k >= 2: k - 1 node | O(k), tệ nhất O(n) (hủy vị trí n đi qua n - 1 node) |
| `page` (bắt đầu từ vị trí s) | `count()` (n) để kiểm tra giới hạn, đi tới s, đọc tối đa 3 node: khoảng n + s + 3 | O(n) |

Ví dụ n = 5: chèn vào vị trí 3 đi qua 2 node (`KH101`, `KH102`), chèn vào vị trí 6 đi qua 5 node, hủy vị trí 5 đi qua 4 node (`KH101` tới `KH104`), chèn hay hủy vị trí 1 đi qua 0 node.

Ở lớp nghiệp vụ, `prioritize` và `cancel_at` còn gọi `count()` để biết giới hạn vị trí, và `check_code` duyệt để kiểm tra trùng, nên cả hàm vẫn tốn O(n) dù `insert_at` ở vị trí 1 chỉ O(1). Riêng `deposit` thêm cuối O(1) ở phần `add_last`, còn kiểm tra trùng O(n).

## 5. So với list Python

| Thao tác | list Python | Danh sách liên kết đơn |
|---|---|---|
| Chèn ở vị trí 1 (`insert(0, x)`) | Phải dịch **cả n** tham chiếu sang phải: O(n) | Không dịch gì: gán `new.next = head` và `head = new`, **O(1)** |
| Chèn ở vị trí k giữa danh sách | Tìm vị trí O(1), nhưng dịch n - k + 1 phần tử phía sau: O(n) | Đi qua k - 1 node để tìm vị trí, sửa hai liên kết, không dịch phần tử nào: O(k) |
| Hủy ở vị trí n (cuối) | `pop()` O(1) | Phải đi tới node n - 1 vì danh sách đơn không lùi được: O(n) |
| Hủy ở vị trí 1 | `pop(0)` dịch n - 1 phần tử: O(n) | `head = head.next`: O(1) |
| Truy cập theo vị trí | O(1) | O(k): phải duyệt từ `head` |
| Thêm vào cuối | `append` O(1) trung bình | Nhờ có `tail`, O(1) |

Kết luận: danh sách liên kết có lợi khi **chèn, hủy ở đầu** (không dời cả danh sách, đúng bài toán "chèn khách ưu tiên vào đầu hàng") và khi đã đứng ở đúng node. Đổi lại truy cập theo vị trí phải duyệt, hủy khách cuối cùng tốn O(n), và người viết phải tự giữ `head`, `tail` luôn đúng (bẫy 1, 2).
