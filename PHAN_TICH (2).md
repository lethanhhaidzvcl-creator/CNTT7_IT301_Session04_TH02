# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **Chọn menu** | Chuỗi lựa chọn (`str`, kỳ vọng `'1'`–`'5'`) | Chuyển sang chức năng tương ứng; chọn `'5'` in `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` và kết thúc | Nhập ngoài `'1'`–`'5'`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| **1. Nhập tiền gửi và lãi suất** | Tiền gửi (`str` -> `int` từ `1.000.000` đến `10.000.000.000`), Lãi suất (`str` -> `int` điểm cơ bản từ `0` đến `2000`) | `Đã lưu: gửi <tiền>, lãi <lãi>%/năm.` (ví dụ: `Đã lưu: gửi 100.000.000đ, lãi 6.50%/năm.`) | Tiền sai: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`<br>Lãi sai: `Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân` |
| **2. Số dư sau n tháng** | Số tháng (`str` -> `int` từ `1` đến `600`) | `Sau <n> tháng: <số_dư>` | Chưa nhập chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`<br>Số tháng sai: `Lỗi: Số tháng phải là số nguyên từ 1 đến 600` |
| **3. Số tháng để đạt mục tiêu** | Số tiền mục tiêu (`str` -> `int` từ `1.000.000` đến `10.000.000.000`) | `Cần <k> tháng để đạt <tiền>.` (nếu mục tiêu <= tiền gửi thì `k = 0`) | Chưa nhập chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`<br>Tiền sai: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`<br>Lãi tháng = 0: `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`<br>Quá 600 tháng: `Lỗi: Cần hơn 600 tháng để đạt mục tiêu` |
| **4. Bảng số dư cuối mỗi năm** | Số năm (`str` -> `int` từ `1` đến `50`) | Nhiều dòng, mỗi năm một dòng: `Năm <i>: <tiền>` ($i$ từ $1$ đến số năm) | Chưa nhập chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`<br>Số năm sai: `Lỗi: Số năm phải là số nguyên từ 1 đến 50` |
| **5. Thoát** | Không nhập thêm | `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` | Không có |

## 2. Luồng chương trình

1. Khởi tạo trạng thái ban đầu: `principal = None`, `rate_bp = None`.
2. Bắt đầu vòng lặp vô hạn (`while True`):
   - Gọi `show_menu()` để hiển thị danh sách 5 chức năng.
   - Đọc chuỗi lựa chọn từ người dùng (`choice = input("Chọn chức năng (1-5): ").strip()`).
   - **Nếu `choice == "5"`**: In `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` và thoát vòng lặp (`break`).
   - **Nếu `choice == "1"`**:
     - Trong khối `try ... except ValueError as err`: đọc tiền gửi qua `parse_money(...)`, đọc lãi suất qua `parse_rate(...)`.
     - Nếu hợp lệ: cập nhật `principal`, `rate_bp` và in `Đã lưu: gửi <money(principal)>, lãi <rate_bp / 100:.2f>%/năm.`.
     - Nếu lỗi: in `Lỗi: {err}`.
   - **Nếu `choice` thuộc `{"2", "3", "4"}`**:
     - Kiểm tra nếu `principal is None` hoặc `rate_bp is None`: in `Chưa nhập tiền gửi và lãi suất (chức năng 1).` và quay lại đầu vòng lặp.
     - Trong khối `try ... except ValueError as err`:
       - **Chức năng 2**: Đọc số tháng (`1..600`), gọi `balance_after(principal, rate_bp, months)` và in kết quả.
       - **Chức năng 3**: Đọc mục tiêu qua `parse_money(...)`, gọi `months_to_reach(principal, rate_bp, target)` và in kết quả.
       - **Chức năng 4**: Đọc số năm (`1..50`), gọi `yearly_table(principal, rate_bp, years)` và in từng dòng `Năm <i>: <money(bal)>`.
     - Nếu phát sinh `ValueError`: in `Lỗi: {err}`.
   - **Trường hợp khác**: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `balance_after(principal, rate_bp, months)` | `months == 0`: trả về ngay `principal` | Tính số dư tháng kế tiếp: `next_balance = principal + (principal * rate_bp // 120000)`, sau đó gọi `balance_after(next_balance, rate_bp, months - 1)` | Tham số `months` là số nguyên không âm và giảm đi `1` sau mỗi lần gọi nên chắc chắn chạm mốc `0` sau đúng `months` bước. |
| `months_to_reach(principal, rate_bp, target, months=0)` | 1. `principal >= target`: trả về `months`<br>2. `months >= MAX_MONTHS` (`600`): ném `ValueError("Cần hơn 600 tháng để đạt mục tiêu")`<br>3. `interest = principal * rate_bp // 120000 == 0`: ném `ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")` | Gọi `months_to_reach(principal + interest, rate_bp, target, months + 1)` | Nếu `interest == 0` (kể cả khi lãi suất `0%` hoặc tiền gửi quá nhỏ so với lãi suất khiến phần nguyên tiền lãi bằng `0`), hàm dừng ngay lập tức ở lần kiểm tra đầu tiên mà không gọi đệ quy. Ngược lại, `months` tăng `1` mỗi bước và bị chặn trên bởi `MAX_MONTHS = 600`, nên luôn dừng sau tối đa `600` bước. |
| `yearly_table(principal, rate_bp, years)` | `years == 0`: trả về danh sách rỗng `[]` | Tính danh sách của `years - 1` năm đầu: `prev_years = yearly_table(principal, rate_bp, years - 1)`. Lấy số dư đầu năm hiện tại (`prev_years[-1]` nếu `years > 1`, ngược lại là `principal`), tính tiếp 12 tháng bằng `balance_after(..., rate_bp, 12)` và nối vào cuối danh sách. | Tham số `years` là số nguyên không âm giảm đi `1` sau mỗi tầng gọi nên chắc chắn chạm `0` sau đúng `years` bước. |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

- **Số tầng gọi tối đa của `months_to_reach`**: Hàm cần tối đa **601 tầng gọi** (tương ứng giá trị `months` chạy từ `0` đến `600`). Tại tầng thứ `601` (khi `months == 600`), nếu `principal < target`, hàm lập tức ném ngoại lệ `ValueError` và chấm dứt chuỗi đệ quy.
- **Vì sao giới hạn 600 tháng giúp tránh `RecursionError`**: Python mặc định giới hạn độ sâu ngăn xếp lời gọi hàm (`sys.getrecursionlimit()`) ở mức **1.000 tầng**. Khi người dùng đặt mục tiêu quá lớn so với lãi suất (ví dụ gửi `1.000.000đ` lãi `6,5%/năm` để đạt `10.000.000.000đ` cần hơn `1.700` tháng), nếu không có ngưỡng chặn `MAX_MONTHS = 600`, hàm sẽ gọi đệ quy vượt quá `1.000` tầng và gây sập chương trình với lỗi `RecursionError`. Ngưỡng `600` tầng giữ cho ngăn xếp luôn nằm trong vùng an toàn dưới giới hạn của Python.
