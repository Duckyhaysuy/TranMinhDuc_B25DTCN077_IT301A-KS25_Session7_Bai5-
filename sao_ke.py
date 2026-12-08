"""Các hàm nghiệp vụ của MB Bank Statement CLI (không dùng input/print)."""
import sys
import time


def make_txs():
    """Dữ liệu mẫu: 5 giao dịch, cũ trước mới sau."""
    return [
        ["MB001", "Nhận lương", 15000000],
        ["MB002", "Tiền điện", -650000],
        ["MB003", "Chuyển khoản cho mẹ", -2000000],
        ["MB004", "Hoàn tiền Shopee", 120000],
        ["MB005", "Tiền nhà", -4500000],
    ]


def make_big_txs(n):
    """Tạo lịch sử giả lập gồm n giao dịch."""
    return [[f"MB{i:03d}", "Giao dịch giả lập", -1000] for i in range(1, n + 1)]


def statement_slow(txs):
    """Cách cũ: chèn từng giao dịch vào đầu list - O(n^2)."""
    result = []
    for tx in txs:
        result.insert(0, tx)
    return result


def latest_first(txs, k=None):
    """Trả về k giao dịch mới nhất (mới trước), không làm đổi txs - O(k)."""
    # Không truyền k hoặc k quá lớn thì lấy tất cả
    if k is None or k > len(txs):
        k = len(txs)

    result = []
    last_index = len(txs) - 1
    # Đọc theo chỉ số từ cuối về đầu
    for i in range(last_index, last_index - k, -1):
        result.append(txs[i])
    return result


def format_money(amount):
    """Ví dụ: -45000 -> '-45.000đ', 120000 -> '+120.000đ'."""
    return f"{amount:+,}".replace(",", ".") + "đ"


def format_tx(tx):
    """Định dạng: <mã> | <nội dung> | <+/-tiền>."""
    code, content, amount = tx
    return f"{code} | {content} | {format_money(amount)}"


def parse_amount(text):
    """Đổi chuỗi thành số nguyên khác 0, cho phép dấu + hoặc - ở đầu."""
    error = "Số tiền phải là số nguyên khác 0 (âm là tiền ra)"
    text = text.strip()
    digits = text[1:] if text.startswith(("+", "-")) else text

    if not digits.isdecimal() or int(text) == 0:
        raise ValueError(error)
    return int(text)


def add_transaction(txs, content, amount_text):
    """Kiểm tra dữ liệu, thêm giao dịch vào cuối lịch sử và trả về nó."""
    content = content.strip()
    if not content:
        raise ValueError("Nội dung không được để trống")
    amount = parse_amount(amount_text)

    code = f"MB{len(txs) + 1:03d}"  # mã tự sinh
    tx = [code, content, amount]
    txs.append(tx)
    return tx


def capacity_steps(n):
    """Thêm n phần tử vào list rỗng, ghi lại mốc mỗi khi getsizeof đổi."""
    items = []
    steps = [(0, sys.getsizeof(items))]
    for count in range(1, n + 1):
        items.append(count)
        size = sys.getsizeof(items)
        if size != steps[-1][1]:
            steps.append((count, size))
    return steps


def measure_ms(func, txs):
    """Đo thời gian chạy func(txs), đơn vị mili giây."""
    start = time.perf_counter()
    func(txs)
    return (time.perf_counter() - start) * 1000
