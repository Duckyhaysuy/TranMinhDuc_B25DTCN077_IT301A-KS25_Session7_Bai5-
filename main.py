import sao_ke

# Thông báo cho dữ liệu nhập sai (đối chiếu lại với đề / kiem_tra.py)
MENU_ERROR = "Lỗi: Vui lòng chọn từ 1 đến 5"
K_ERROR = "Lỗi: Số giao dịch phải là số nguyên dương"
N_ERROR = "Lỗi: n phải là số nguyên từ 1 đến 100"

MENU = """
===== MB BANK - SAO KÊ TÀI KHOẢN =====
1. Xem sao kê gần nhất
2. Ghi giao dịch
3. Quan sát dung lượng list
4. Đo bản cũ và bản mới
5. Thoát"""


def show_statement(txs):
    text = input("Số giao dịch: ").strip()
    if not text.isdecimal() or int(text) == 0:
        print(K_ERROR)
        return
    for tx in sao_ke.latest_first(txs, int(text)):
        print(sao_ke.format_tx(tx))


def record_transaction(txs):
    content = input("Nội dung: ")
    amount_text = input("Số tiền (âm là tiền ra): ")
    try:
        tx = sao_ke.add_transaction(txs, content, amount_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã ghi {tx[0]}: {sao_ke.format_money(tx[2])}.")


def show_capacity():
    text = input("n (1-100): ").strip()
    if not text.isdecimal() or not 1 <= int(text) <= 100:
        print(N_ERROR)
        return
    print("số phần tử | getsizeof (byte)")
    for count, size in sao_ke.capacity_steps(int(text)):
        print(f"{count} | {size}")


def compare_speed():
    print("n | insert(0) (ms) | đọc từ cuối (ms)")
    for n in (20000, 40000, 80000):
        txs = sao_ke.make_big_txs(n)
        slow_ms = sao_ke.measure_ms(sao_ke.statement_slow, txs)
        fast_ms = sao_ke.measure_ms(sao_ke.latest_first, txs)
        print(f"{n} | {slow_ms:.1f} | {fast_ms:.2f}")


def main():
    txs = sao_ke.make_txs()
    while True:
        print(MENU)
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_statement(txs)
            elif choice == "2":
                record_transaction(txs)
            elif choice == "3":
                show_capacity()
            elif choice == "4":
                compare_speed()
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print(MENU_ERROR)
        except (EOFError, KeyboardInterrupt):
            # Người dùng bấm Ctrl+D / Ctrl+C
            print("\nTạm biệt!")
            break


if __name__ == "__main__":
    main()
