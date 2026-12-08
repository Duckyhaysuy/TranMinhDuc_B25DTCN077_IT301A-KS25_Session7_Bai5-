 1. Input / Output

 Chức năng 1: Xem sao kê gần nhất

| Trường hợp | Input | Output |
|---|---|---|
| Thường | k = 3 | 3 dòng `<mã> \| <nội dung> \| <+/-tiền>`, mới nhất trước |
| Bẫy 1: k lớn hơn số giao dịch | k = 99 | In tất cả giao dịch |
| Bẫy 1: lịch sử rỗng | k bất kỳ | Không in gì |
| Bẫy 4: lịch sử dài | 300.000 giao dịch | Sao kê trong 1 giây |
| Bẫy 5: k sai | `abc`, `0`, `-1`, `1.5`, để trống | `Lỗi: Số giao dịch phải là số nguyên dương` |

 Chức năng 2: Ghi giao dịch

| Trường hợp | Input (nội dung, số tiền) | Output |
|---|---|---|
| Thường | `Trà sữa`, `-45000` | `Đã ghi MB006: -45.000đ.` và thêm vào cuối lịch sử |
| Bẫy 2: số tiền sai | `0`, `-0`, `1.5`, chữ, chỉ có dấu | `Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra)` |
| Bẫy 2: nội dung trống | để trống, `1000` | `Lỗi: Nội dung không được để trống` |

Khi có lỗi, lịch sử không thay đổi. Nếu cả hai ô đều sai thì báo lỗi nội dung trước.

 Chức năng 3: Quan sát dung lượng list

| Trường hợp | Input | Output |
|---|---|---|
| Thường | n từ 1 đến 100 | Bảng `số phần tử \| getsizeof (byte)`, chỉ gồm mốc 0 và các mốc dung lượng đổi |
| Bẫy 3: máy khác nhau | n bất kỳ | Số đo thật bằng `sys.getsizeof` trên máy đang chạy, không viết cứng |
| Bẫy 5: n sai | `0`, `101`, chữ, để trống | `Lỗi: n phải là số nguyên từ 1 đến 100` |

 Chức năng 4: Đo bản cũ và bản mới

- Input: không có (n cố định là 20.000, 40.000, 80.000).
- Output: bảng `n | insert(0) (ms) | đọc từ cuối (ms)`.

 Chức năng 5 và menu

- Chọn `5`: in `Tạm biệt!` và thoát.
- Bẫy 5, chọn sai (`9`, chữ, để trống): `Lỗi: Vui lòng chọn từ 1 đến 5`, rồi in lại menu.

 2. Luồng chương trình (mã giả)

```
txs = make_txs()
lặp:
    in menu, đọc lựa chọn
    nếu "1": đọc k
             nếu k sai: báo lỗi
             ngược lại: in từng giao dịch trong latest_first(txs, k)
    nếu "2": đọc nội dung, số tiền
             kiểm tra nội dung, rồi kiểm tra số tiền
             nếu sai: in lỗi
             ngược lại: sinh mã, append vào txs, in xác nhận
    nếu "3": đọc n
             nếu n ngoài 1..100: báo lỗi
             ngược lại: in capacity_steps(n)
    nếu "4": với n = 20000, 40000, 80000:
                 tạo lịch sử giả, đo statement_slow và latest_first
    nếu "5": thoát
    khác:    báo lỗi menu
```

`latest_first(txs, k)`:

```
k = min(k, số giao dịch)
result = []
với i đi từ chỉ số cuối, lùi k bước:
    result.append(txs[i])
trả về result
```

Hàm này chỉ đọc `txs` nên không làm đổi lịch sử.

 3. Phân tích độ phức tạp

 Số phần tử bị dịch trong statement_slow

`insert(0, x)` phải dịch toàn bộ phần tử đang có sang phải một ô. Ở lượt thứ i (i từ 0), list đang có i phần tử nên bị dịch i phần tử.

Tổng: 0 + 1 + 2 + ... + (n − 1) = **n(n − 1) / 2**

| n | Số phần tử bị dịch |
|---|---|
| 20.000 | 199.990.000 |
| 40.000 | 799.980.000 |
| 80.000 | 3.199.960.000 |

 Big-O

| Cách | Thời gian | Bộ nhớ thêm |
|---|---|---|
| `statement_slow` (insert đầu list) | O(n²) | O(n) |
| `latest_first` (đọc từ cuối, append) | O(n) khi lấy tất cả, O(k) khi lấy k giao dịch | O(k) |

 Bảng số đo chức năng 4

Máy đo: Linux x86_64, Python 3.13.

| n | insert(0) (ms) | đọc từ cuối (ms) |
|---|---|---|
| 20.000 | 30,1 | 0,36 |
| 40.000 | 122,3 | 0,75 |
| 80.000 | 481,0 | 1,63 |

| Khi n gấp đôi | insert(0) tăng | đọc từ cuối tăng |
|---|---|---|
| 20.000 → 40.000 | 4,1 lần | 2,1 lần |
| 40.000 → 80.000 | 3,9 lần | 2,2 lần |

Kết luận: n gấp đôi thì cách cũ tăng khoảng **4 lần** (đúng với O(n²)), cách mới tăng khoảng **2 lần** (đúng với O(n)).

 4. Dung lượng list (chức năng 3, n = 40)

Máy đo: Linux x86_64, Python 3.13.

| Số phần tử | getsizeof (byte) | Tăng thêm (byte) | Số ô chứa được |
|---|---|---|---|
| 0 | 56 | – | 0 |
| 1 | 88 | 32 | 4 |
| 5 | 120 | 32 | 8 |
| 9 | 184 | 64 | 16 |
| 17 | 248 | 64 | 24 |
| 25 | 312 | 64 | 32 |
| 33 | 376 | 64 | 40 |

Số ô = (getsizeof − 56) / 8, vì mỗi ô giữ một tham chiếu 8 byte.

Dung lượng đổi ở phần tử thứ 1, 5, 9, 17, 25, 33. Giữa hai mốc, `append` chỉ ghi vào ô còn trống.

 Vì sao append trung bình vẫn nhanh

- Khi hết chỗ, Python xin vùng nhớ **dư ra** chứ không chỉ thêm đúng 1 ô. Có trường hợp phải chép toàn bộ sang vùng mới, tốn O(n).
- Nhờ có ô dư, nhiều lần `append` tiếp theo chỉ tốn O(1).
- Khi list lớn, phần dư tỉ lệ với kích thước hiện tại (khoảng 1/8), nên list càng dài thì càng lâu mới phải chép lại.
- Vì vậy tổng số phần tử phải chép sau n lần `append` chỉ cỡ O(n). Chia đều cho n lần, mỗi lần là **O(1) trung bình** (amortized O(1)).

Khác với `insert(0, x)`: lần nào cũng phải dịch toàn bộ phần tử, dù list còn ô trống.
