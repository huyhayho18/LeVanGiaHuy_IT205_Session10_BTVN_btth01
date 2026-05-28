# Bắt đầu chương trình

# Lặp vô hạn:
#     Hiển thị menu:
#         1. Thêm đơn hàng
#         2. Xóa đơn hàng
#         3. Cập nhật đơn hàng
#         4. Hiển thị danh sách
#         5. Thoát

#     Nhập lựa chọn từ người dùng

#     Nếu lựa chọn không nằm trong [1, 2, 3, 4, 5]:
#         Hiển thị "Lựa chọn không hợp lệ"
#         Quay lại menu

#     Nếu lựa chọn = 1:
#         Thực hiện chức năng thêm đơn hàng

#     Ngược lại nếu lựa chọn = 2:
#         Thực hiện chức năng xóa đơn hàng

#     Ngược lại nếu lựa chọn = 3:
#         Thực hiện chức năng cập nhật đơn hàng

#     Ngược lại nếu lựa chọn = 4:
#         Thực hiện chức năng hiển thị danh sách

#     Ngược lại nếu lựa chọn = 5:
#         Hiển thị "Thoát chương trình"
#         Kết thúc vòng lặp

# Kết thúc chương trình

cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    choice = int(input("""
====================================================
           SHOPEE CART MANAGEMENT SYSTEM
====================================================
[1] Xem chi tiết giỏ hàng & Tính tổng tiền
[2] Thêm sản phẩm mới / Cộng dồn số lượng
[3] Cập nhật số lượng của một sản phẩm
[4] Xóa sản phẩm khỏi giỏ hàng
[5] Thoát chương trình
====================================================
Mời bạn chọn chức năng (1-5):
"""))

    if choice == 1:
        print("\n—— CHI TIẾT GIỎ HÀNG ——\n")

        print(
                f"{'STT':<3} | "
                f"{'Mã SP':<6} | "
                f"{'Tên Sản Phẩm':<28} | "
                f"{'SL':<3} | "
                f"{'Đơn Giá':<15} | "
                f"{'Thành Tiền'}"
            )

        print("-" * 90)

        total_quantity = 0
        total_payment = 0

        # Duyệt từng sản phẩm trong giỏ hàng
        for index, item in enumerate(cart_items, start=1):

                product_id = item[0]
                product_name = item[1]
                quantity = item[2]
                unit_price = item[3]

                subtotal = quantity * unit_price

                total_quantity += quantity
                total_payment += subtotal

                print(
                    f"{index:<3} | "
                    f"{product_id:<6} | "
                    f"{product_name:<28} | "
                    f"{quantity:<3} | "
                    f"{unit_price:>15,}đ | "
                    f"{subtotal:>15,}đ"
                )

        print("-" * 90)

        print(f"\n➜ Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
        print(f"➜ TỔNG TIỀN THANH TOÁN: {total_payment:,}đ\n")

    elif choice == 2:
        found = False
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        if product_id == "":
            print("Mã sản phẩm không được rỗng!")

        quantity =int(input("Nhập số lượng sản phẩm: "))
        if quantity <= 0:
            print("Số lượng sản phẩm không được nhỏ hơn hoặc bằng 0")

        for item in cart_items:
            if product_id == item[0]:
                item[2]+= quantity
                print("Đã cộng số thêm số lượng cho sản phẩm ID:", product_id)
                found = True

        if found == False: 
            product_name =input("Nhập tên sản phẩm: ").strip().upper()
            unit_price =int(input("Nhập đơn giá sản phẩm: "))

            if product_name == "":
                print("Tên sản phẩm không được rỗng!")

            if unit_price <= 0:
                print("Đơn giá sản phẩm không được nhỏ hơn hoặc bằng 0")

            cart_items.append([product_id,product_name,quantity,unit_price])
    elif choice == 3:
        found = False
        product_id = input("Nhập mã sản phẩm muốn cập nhật: ").strip().upper()
        if product_id == "":
            print("Mã sản phẩm không được rỗng!")

        quantity =int(input("Nhập số lượng sản phẩm mới: "))
        if quantity <= 0:
            print("Số lượng sản phẩm không được nhỏ hơn hoặc bằng 0")

        for item in cart_items:
            if product_id == item[0]:
                item[2] = quantity
                print("Đã cập nhật số lượng cho sản phẩm ID:", product_id)
                found = True

        if found == False:
            print("Không tìm thấy sản phẩm")

    elif choice == 4:
        found = False
        product_id = input("Nhập mã sản phẩm muốn xoá: ").strip().upper()
        if product_id == "":
            print("Mã sản phẩm không được rỗng!")

        for item in cart_items:
            if product_id == item[0]:
                cart_items.pop(cart_items.index(item[0] == product_id))
                print("Đã xoá sản phẩm ID:", product_id)
                found = True

        if found == False:
            print("Không tìm thấy sản phẩm")

    elif choice == 5:
        print("Thoát chương trình")
        break

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Lựa chọn không hợp lệ\n")
        continue
    