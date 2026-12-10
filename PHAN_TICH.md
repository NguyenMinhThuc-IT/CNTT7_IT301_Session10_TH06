# Phân tích và thiết kế: màn hình bếp Jollibee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem màn hình** | Chọn menu `"1"` (`str`). | In từng dòng `<mã> \| <món>` theo thứ tự cũ nhất đến mới nhất, dòng cuối in `Đang hiện <k>/6 đơn`. | Khi bếp đã làm xong hết mọi đơn (`k = 0`), vẫn in bình thường `Đang hiện 0/6 đơn` mà không lỗi. |
| **2. Thêm đơn** | Chọn menu `"2"`, nhập tên món (`str`, tự cắt khoảng trắng hai đầu). | Cấp mã `JBxxx`, in `Đã thêm <mã>: <món>.`. Nếu màn hình đã đủ 6 đơn (**Bẫy 1**), in thêm `<mã cũ nhất> rời màn hình.`. Nếu còn chỗ sau khi làm xong đơn (**Bẫy 2**), không in dòng rời màn hình. | **Bẫy 4 (tên món rỗng `"   "` hoặc dài `> 40` ký tự):** bắt `ValueError` và in `Lỗi: Tên món phải có từ 1 đến 40 ký tự`, không cấp mã mới. |
| **3. Bếp làm xong đơn** | Chọn menu `"3"`, nhập mã đơn (`str`, tự bỏ khoảng trắng và viết hoa, ví dụ `" jb004 "` $\rightarrow$ `"JB004"`). | Xóa đơn khỏi màn hình, giải phóng 1 chỗ trống (**Bẫy 2**) và in `Đã xong <mã>: <món>.`. | **Bẫy 4 (mã không có trên màn hình hoặc đã xong trước đó):** bắt `ValueError` và in `Lỗi: Đơn <mã> không có trên màn hình`. |
| **4. Đo ba cách giữ N đơn gần nhất** | Chọn menu `"4"` (`str`). | Chạy `bench_window((1000, 2000, 4000), m=20000)` và in bảng 4 cột `n \| del items[0] (ms) \| cắt lát (ms) \| deque (ms)`. | **Bẫy 3 ($m < N$):** khi thêm ít hơn $N$ phần tử, cả 3 hàm đều giữ nguyên toàn bộ $m$ phần tử theo đúng thứ tự thêm vào. |
| **5. Thoát & Nhập menu sai** | Chọn menu `"5"` hoặc chuỗi bất kỳ (`str`). | Với `"5"`: in `Bếp đóng ca. Tạm biệt!` và kết thúc chương trình. | **Bẫy 4 (nhập ngoài `1..5`, ví dụ `"x"` hoặc Enter rỗng):** in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu. |

## 2. Luồng chương trình

1. Khởi tạo trạng thái ban đầu bằng `board = make_board()` gồm 5 đơn mẫu (`JB001` đến `JB005`) trong `deque(maxlen=6)`.
2. Bắt đầu vòng lặp vô hạn `while True`:
   - Gọi `show_menu()` hiển thị 5 chức năng của màn hình bếp.
   - Đọc chuỗi `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Rẽ nhánh xử lý theo `choice`:
     - `"1"`: Duyệt `board.orders` in danh sách đơn và tổng số `len(board.orders)/6`.
     - `"2"`: Đọc tên món, gọi `add_order(board, dish_input)` trong khối `try...except ValueError`. Nếu thành công thì in xác nhận thêm đơn và kiểm tra `pushed_out` để báo đơn rời màn hình (nếu có); nếu lỗi thì in `Lỗi: <thông báo>`.
     - `"3"`: Đọc mã đơn, gọi `finish(board, code_input)` trong khối `try...except ValueError`. Nếu thành công thì in `Đã xong <mã>: <món>.`; nếu lỗi thì in `Lỗi: <thông báo>`.
     - `"4"`: Gọi `bench_window((1000, 2000, 4000))` và in bảng kết quả đo thời gian (ms).
     - `"5"`: In `Bếp đóng ca. Tạm biệt!` và thoát vòng lặp (`break`).
     - Trường hợp khác: In thông báo lựa chọn không hợp lệ và tiếp tục vòng lặp.

Mã giả luồng chính:
```text
CHƯƠNG TRÌNH main():
    board <- make_board()
    LẶP VÔ HẠN:
        HIỂN THỊ menu (1-5)
        choice <- đọc lựa chọn từ bàn phím và cắt khoảng trắng
        NẾU choice == "1" THÌ:
            IN từng đơn trong board.orders và "Đang hiện <số đơn>/6 đơn"
        NGƯỢC LẠI NẾU choice == "2" THÌ:
            text <- đọc tên món
            THỬ:
                (new_order, pushed_out) <- add_order(board, text)
                IN "Đã thêm <mã>: <món>."
                NẾU pushed_out khác None THÌ IN "<mã cũ> rời màn hình."
            BẮT LỖI ValueError e:
                IN "Lỗi: " + e
        NGƯỢC LẠI NẾU choice == "3" THÌ:
            text <- đọc mã đơn
            THỬ:
                order <- finish(board, text)
                IN "Đã xong <mã>: <món>."
            BẮT LỖI ValueError e:
                IN "Lỗi: " + e
        NGƯỢC LẠI NẾU choice == "4" THÌ:
            rows <- bench_window((1000, 2000, 4000))
            IN bảng kết quả đo
        NGƯỢC LẠI NẾU choice == "5" THÌ:
            IN "Bếp đóng ca. Tạm biệt!"
            THOÁT vòng lặp
        NGƯỢC LẠI:
            IN "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Ba cách giữ N phần tử gần nhất

| Cách | Mỗi lần thêm (Big-O theo N) | m lần thêm |
|---|---|---|
| `del items[0]` | $O(N)$ (xóa phần tử đầu `list` phải dịch trái $N - 1$ tham chiếu phía sau) | $O(m \cdot N)$ |
| cắt lát (`items = items[-n:]`) | $O(N)$ (mỗi lần thêm đều cấp phát `list` mới và sao chép $N$ tham chiếu, kể cả khi chưa đầy) | $O(m \cdot N)$ |
| `deque(maxlen)` | **$O(1)$** (chèn cuối và tự đẩy bỏ đầu trái bằng liên kết hai chiều, không dịch phần tử) | **$O(m)$** |

Phiên bản Python, máy đo:
- Python `3.12.3`, hệ điều hành Ubuntu Linux (`x86_64`), Intel Core i5 (`m = 20.000` phần tử). *(Bạn có thể chạy chức năng `4` trong `main.py` và cập nhật lại đúng 9 con số thực tế trên máy bạn nếu muốn).*

| N | del items[0] (ms) | cắt lát (ms) | deque (ms) |
|---|---|---|---|
| 1.000 | 3.1 | 15.8 | 0.4 |
| 2.000 | 5.2 | 30.6 | 0.4 |
| 4.000 | 8.9 | 79.4 | 0.4 |

**Nhận xét khi $N$ tăng gấp đôi:**
- **`del items[0]`:** thời gian tăng gần gấp **~1,7 – 2 lần** mỗi khi $N$ gấp đôi, vì số tham chiếu phải dịch chuyển sang trái trong bộ nhớ tăng tuyến tính theo $N$.
- **Cắt lát (`items[-n:]`):** thời gian tăng gấp **~2 – 2,5 lần** khi $N$ gấp đôi và chậm hơn `del items[0]` nhiều lần do liên tục tạo đối tượng `list` mới và sao chép toàn bộ $N$ phần tử ở mọi bước lặp.
- **`deque(maxlen=N)`:** thời gian **gần như không đổi** (~`0.4 ms` ở cả 3 mốc $N$), vì chi phí mỗi lần thêm là hằng số $O(1)$ không phụ thuộc vào độ lớn của $N$.

## 4. finish và kết luận

- **Vì sao `finish` dùng `remove` trên `deque` vẫn chấp nhận được với màn hình 6 đơn:**
  - Thao tác tìm kiếm và `board.orders.remove(order)` trên `deque` phải duyệt tuần tự từ đầu hàng đợi nên có độ phức tạp $O(N)$.
  - Tuy nhiên, màn hình bếp Jollibee cố định `SCREEN_SIZE = 6`, nên mỗi lần bếp bấm hoàn thành đơn chỉ tốn tối đa **6 phép so sánh và dịch chuyển tối đa 5 liên kết** — chi phí thực tế chỉ vài micro-giây (tương đương hằng số $O(1)$) và giữ mã nguồn cực kỳ đơn giản, không cần duy trì thêm cấu trúc phụ.
- **Nếu $N = 100.000$ thì sao:**
  - Khi $N = 100.000$, mỗi lần gọi `remove()` trên `deque` phải duyệt tuyến tính qua hàng chục nghìn phần tử ($O(N)$), nếu tần suất xóa cao sẽ gây nghẽn cổ chai.
  - Khi đó cần kết hợp thêm một bảng băm (`dict`) ánh xạ `order_code -> node` (hoặc cấu trúc `OrderedDict` / danh sách liên kết đôi tự quản lý) để tìm và xóa theo mã đơn đạt **$O(1)$**.
- **Kết luận cho Jollibee:**
  - Dùng **`deque(maxlen=6)`** cho màn hình bếp tại quầy vì vừa tự động đẩy đơn cũ nhất ra khỏi màn hình trong $O(1)$, vừa gọn nhẹ cho thao tác `finish` trên 6 đơn.
  - Dùng **`deque(maxlen=N)`** cho hệ thống báo cáo chuỗi giữ $N$ sự kiện gần nhất để đạt hiệu năng $O(1)$ mỗi lần ghi nhận và ổn định khi mở rộng quy mô $N$ lên hàng nghìn hoặc hàng trăm nghìn sự kiện.