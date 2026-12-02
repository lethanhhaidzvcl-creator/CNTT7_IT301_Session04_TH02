# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Lựa chọn 1-5 (chuỗi, đổi sang so sánh với "1".."5") | Chạy chức năng tương ứng | Nhập sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại |
| 1. Xem lịch sử và điểm | Không nhập | Mỗi hóa đơn một dòng `1. 45.000đ`, ..., cuối cùng `Điểm: 51 - Hạng: Bạc` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 2. Thêm hóa đơn | Số tiền (chuỗi, đổi sang số nguyên) | `Đã thêm hóa đơn 95.000đ. Điểm mới: 60.` | Ngoài 1.000-5.000.000, số thập phân, số âm, chữ, để trống: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000` (lịch sử giữ nguyên) |
| 3. Đếm hóa đơn lớn | Ngưỡng (chuỗi, đổi sang số nguyên dương) | `Có 4 hóa đơn từ 60.000đ trở lên.` (bằng ngưỡng cũng tính) | Không phải số nguyên dương: `Lỗi: Ngưỡng phải là số nguyên dương`; lịch sử rỗng thì đếm ra 0 |
| 4. Hóa đơn lớn nhất | Không nhập | `Hóa đơn lớn nhất: 210.000đ` | Lịch sử rỗng: `Chưa có hóa đơn nào.` (hàm `largest` trả `None`) |
| 5. Thoát | Không nhập | `Cảm ơn quý khách. Hẹn gặp lại!` | Không có |

Các bẫy khác: hóa đơn dưới 10.000đ được 0 điểm, đúng 10.000đ được 1 điểm (nhờ phép chia lấy phần nguyên `// 10000`).

## 2. Luồng chương trình

```
bills = bản sao lịch sử mẫu
lặp mãi:
    in menu
    đọc lựa chọn
    nếu là 1: in lịch sử + điểm + hạng
    nếu là 2: hỏi số tiền
              thử thêm vào lịch sử
              nếu lỗi: in "Lỗi: ..."
              nếu được: in "Đã thêm hóa đơn ..., Điểm mới: ..."
    nếu là 3: hỏi ngưỡng
              nếu không phải số nguyên dương: in lỗi
              nếu đúng: in số hóa đơn từ ngưỡng trở lên
    nếu là 4: in hóa đơn lớn nhất (hoặc "Chưa có hóa đơn nào.")
    nếu là 5: in lời chào, thoát vòng lặp
    ngược lại: in "Lựa chọn không hợp lệ..." rồi quay lại đầu vòng lặp
```

Chương trình không dừng vì lỗi: dữ liệu sai chỉ in thông báo rồi quay về menu.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | Danh sách rỗng thì trả 0 | `bills[0] // 10000 + total_points(bills[1:])` | Mỗi lần gọi, danh sách ngắn đi 1 phần tử nên cuối cùng sẽ rỗng |
| count_big | Danh sách rỗng thì trả 0 | (1 nếu `bills[0] >= threshold`, ngược lại 0) `+ count_big(bills[1:], threshold)` | Mỗi lần gọi, danh sách ngắn đi 1 phần tử nên cuối cùng sẽ rỗng |
| largest | Rỗng trả `None`; còn đúng 1 phần tử thì trả chính nó | So `bills[0]` với `largest(bills[1:])`, lấy số lớn hơn | Mỗi lần gọi, danh sách ngắn đi 1 phần tử nên cuối cùng còn 1 phần tử |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

```
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + (12 + total_points([59000]))
= 4 + (12 + (5 + total_points([])))
= 4 + (12 + (5 + 0))     <- trường hợp cơ sở, bắt đầu trả kết quả về
= 4 + (12 + 5)
= 4 + 17
= 21
```

## 4. Hội viên có 5.000 hóa đơn

Các hàm đệ quy này sẽ bị lỗi `RecursionError` (vượt quá độ sâu đệ quy). Python mặc định chỉ cho phép khoảng 1.000 lời gọi lồng nhau. Với 5.000 hóa đơn, hàm phải gọi lại chính nó khoảng 5.000 lần mà chưa lần nào trả về, nên vượt giới hạn và Python dừng chương trình để tránh tràn bộ nhớ. Ngoài ra, mỗi lần cắt `bills[1:]` tạo thêm một danh sách mới nên cũng tốn bộ nhớ và chậm hơn.

Với 500 hóa đơn thì vẫn chạy được vì chưa chạm giới hạn. Nếu thật sự cần xử lý danh sách rất dài, nên dùng vòng lặp (hoặc chia danh sách thành các đoạn nhỏ rồi cộng lại).
