import ast
import inspect
import os
import subprocess
import sys

import sao_ke

FOLDER = os.path.dirname(os.path.abspath(__file__))
AMOUNT_ERROR = "Số tiền phải là số nguyên khác 0 (âm là tiền ra)"
CONTENT_ERROR = "Nội dung không được để trống"


def check_latest_first():
    """Thứ tự mới nhất trước, k ở biên, không làm đổi lịch sử."""
    txs = sao_ke.make_txs()
    codes = [tx[0] for tx in sao_ke.latest_first(txs, 3)]
    assert codes == ["MB005", "MB004", "MB003"], "sai thứ tự"
    assert len(sao_ke.latest_first(txs, 99)) == 5, "k lớn phải lấy tất cả"
    assert sao_ke.latest_first([], 3) == [], "lịch sử rỗng"
    assert txs == sao_ke.make_txs(), "lịch sử bị thay đổi"


def check_forbidden():
    """latest_first không dùng insert, reverse, [::-1], reversed."""
    tree = ast.parse(inspect.getsource(sao_ke.latest_first))
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute):
            assert node.attr not in ("insert", "reverse"), f"dùng {node.attr}"
        if isinstance(node, ast.Name):
            assert node.id != "reversed", "dùng reversed"
        if isinstance(node, ast.Slice):
            assert node.step is None, "dùng lát cắt có bước"


def check_add_transaction():
    """Ghi giao dịch đúng và báo lỗi đúng với dữ liệu sai."""
    txs = sao_ke.make_txs()
    tx = sao_ke.add_transaction(txs, "Trà sữa", "-45000")
    assert tx == ["MB006", "Trà sữa", -45000], "giao dịch mới sai"
    assert txs[-1] == tx, "chưa thêm vào cuối"

    bad_inputs = [("a", text, AMOUNT_ERROR)
                  for text in ("0", "-0", "1.5", "abc", "+", "-", "")]
    bad_inputs.append(("   ", "1000", CONTENT_ERROR))
    for content, amount_text, message in bad_inputs:
        try:
            sao_ke.add_transaction(txs, content, amount_text)
        except ValueError as error:
            assert str(error) == message, f"sai thông báo: {error}"
        else:
            raise AssertionError(f"không báo lỗi với {amount_text!r}")
    assert len(txs) == 6, "dữ liệu sai vẫn được ghi"


def check_capacity():
    """So capacity_steps với số đo thật trên máy đang chạy."""
    for n in (1, 20, 40, 100):
        items = []
        expected = [(0, sys.getsizeof(items))]
        for count in range(1, n + 1):
            items.append(count)
            if sys.getsizeof(items) != expected[-1][1]:
                expected.append((count, sys.getsizeof(items)))
        assert sao_ke.capacity_steps(n) == expected, f"sai mốc với n = {n}"


def check_long_history():
    """300.000 giao dịch: sao kê trong 1 giây."""
    txs = sao_ke.make_big_txs(300000)
    elapsed = sao_ke.measure_ms(sao_ke.latest_first, txs)
    assert elapsed < 1000, f"quá chậm: {elapsed:.0f} ms"


def check_menu():
    """Chạy main.py với cả dữ liệu đúng và sai."""
    keys = ["1", "3",
            "2", "Trà sữa", "-45000",
            "2", "", "1000",
            "2", "a", "1.5",
            "1", "abc",
            "3", "101",
            "9",
            "5"]
    result = subprocess.run(
        [sys.executable, "main.py"],
        input="\n".join(keys) + "\n",
        capture_output=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        cwd=FOLDER,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    for message in (
        "MB005 | Tiền nhà | -4.500.000đ",
        "Đã ghi MB006: -45.000đ.",
        "Lỗi: " + CONTENT_ERROR,
        "Lỗi: " + AMOUNT_ERROR,
        "Lỗi: Số giao dịch phải là số nguyên dương",
        "Lỗi: n phải là số nguyên từ 1 đến 100",
        "Lỗi: Vui lòng chọn từ 1 đến 5",
    ):
        assert message in result.stdout, f"thiếu: {message}"


def main():
    checks = [check_latest_first, check_forbidden, check_add_transaction,
              check_capacity, check_long_history, check_menu]
    passed = 0
    for number, check in enumerate(checks, start=1):
        try:
            check()
        except Exception as error:
            print(f"Mục {number}: LỖI - {check.__doc__} ({error})")
        else:
            passed += 1
            print(f"Mục {number}: ĐẠT - {check.__doc__}")
    print(f"Kết quả: {passed}/{len(checks)} mục đạt")


if __name__ == "__main__":
    main()
