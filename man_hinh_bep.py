"""Nghiệp vụ màn hình bếp của nhà hàng Jollibee: chỉ hiện N đơn gần nhất.

Màn hình giữ đơn trong deque(maxlen=SCREEN_SIZE): thêm đơn mới khi đã đủ thì đơn cũ nhất tự rời màn hình.
Đơn là tuple (mã, món). Hàm đo so sánh ba cách giữ N phần tử gần nhất.
"""
import timeit
from collections import deque

SCREEN_SIZE = 6


class Board:
    """Có sẵn. Màn hình bếp: orders là deque(maxlen=SCREEN_SIZE), issued là số đơn đã cấp mã."""

    def __init__(self):
        self.orders = deque(maxlen=SCREEN_SIZE)
        self.issued = 0


def add_order(board, text):
    """Thêm đơn mới (món 1 đến 40 ký tự, bỏ khoảng trắng hai đầu; sai báo ValueError("Tên món phải có từ 1 đến 40 ký tự")).
    Mã "JB" + 3 chữ số. Trả về (đơn mới, đơn bị đẩy khỏi màn hình hoặc None)."""
    dish_name = text.strip() if isinstance(text, str) else ""
    if not (1 <= len(dish_name) <= 40):
        raise ValueError("Tên món phải có từ 1 đến 40 ký tự")

    # Nếu màn hình đã đủ SCREEN_SIZE đơn thì đơn ở đầu bên trái (cũ nhất) sẽ tự bị đẩy ra khi append: O(1)
    pushed_out = board.orders[0] if len(board.orders) == board.orders.maxlen else None

    board.issued += 1
    order_code = f"JB{board.issued:03d}"
    new_order = (order_code, dish_name)
    board.orders.append(new_order)
    return new_order, pushed_out


def make_board():
    """Có sẵn. Màn hình mẫu 5 đơn."""
    board = Board()
    for item in ["Gà giòn 2 miếng", "Mì Ý sốt bò", "Burger tôm", "Gà giòn 1 miếng", "Kem sundae"]:
        add_order(board, item)
    return board


def finish(board, text):
    """Bếp làm xong đơn có mã text (viết hoa, bỏ khoảng trắng): bỏ khỏi màn hình, trả về đơn.
    Không có trên màn hình báo ValueError("Đơn <mã> không có trên màn hình")."""
    target_code = text.strip().upper() if isinstance(text, str) else ""

    # Duyệt qua tối đa SCREEN_SIZE (6) đơn đang hiện trên màn hình để tìm đúng mã: O(SCREEN_SIZE)
    for order in board.orders:
        if order[0] == target_code:
            board.orders.remove(order)
            return order

    raise ValueError(f"Đơn {target_code} không có trên màn hình")


def keep_last_del(n, m):
    """Có sẵn. Giữ n phần tử gần nhất trong list: thêm m số, đủ n thì del items[0]."""
    items = []
    for k in range(m):
        if len(items) == n:
            del items[0]
        items.append(k)
    return items


def keep_last_slice(n, m):
    """Có sẵn. Giữ n phần tử gần nhất trong list: thêm m số, mỗi lần cắt lấy n phần tử cuối."""
    items = []
    for k in range(m):
        items.append(k)
        items = items[-n:]
    return items


def keep_last_deque(n, m):
    """Giữ n phần tử gần nhất bằng deque(maxlen=n): thêm m số. Trả về deque."""
    items = deque(maxlen=n)
    for k in range(m):
        items.append(k)  # Khi đủ n phần tử, deque tự đẩy bỏ phần tử cũ nhất bên trái trong O(1)
    return items


def bench_window(sizes, m=20000):
    """Với từng n: đo (ms) ba hàm keep_last_* với cùng n, m. Trả về list bộ (n, ms del, ms cắt lát, ms deque)."""
    results = []
    for n in sizes:
        t_del = min(timeit.repeat(lambda: keep_last_del(n, m), repeat=3, number=1)) * 1000
        t_slice = min(timeit.repeat(lambda: keep_last_slice(n, m), repeat=3, number=1)) * 1000
        t_deque = min(timeit.repeat(lambda: keep_last_deque(n, m), repeat=3, number=1)) * 1000
        results.append((n, round(t_del, 2), round(t_slice, 2), round(t_deque, 2)))
    return results