"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return
    # in từng hóa đơn kèm số thứ tự bắt đầu từ 1
    for number, bill in enumerate(bills, start=1):
        print(f"{number}. {money(bill)}")
    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def add_menu(bills):
    """Chức năng 2: hỏi số tiền, thêm hóa đơn, in điểm mới (sai thì in lỗi)."""
    amount_text = input("Số tiền hóa đơn (đồng): ")
    try:
        amount = add_bill(bills, amount_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {total_points(bills)}.")


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    text = input("Ngưỡng (đồng): ").strip()
    # ngưỡng phải toàn chữ số và lớn hơn 0
    if not text.isdecimal() or int(text) <= 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    threshold = int(text)
    print(f"Có {count_big(bills, threshold)} hóa đơn từ {money(threshold)} trở lên.")


def largest_menu(bills):
    """Chức năng 4: in hóa đơn lớn nhất (rỗng thì báo chưa có hóa đơn)."""
    biggest = largest(bills)
    if biggest is None:
        print("Chưa có hóa đơn nào.")
    else:
        print(f"Hóa đơn lớn nhất: {money(biggest)}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:  # hết dữ liệu nhập thì thoát cho êm
            break
        if choice == "1":
            show_history(bills)
        elif choice == "2":
            add_menu(bills)
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            largest_menu(bills)
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
