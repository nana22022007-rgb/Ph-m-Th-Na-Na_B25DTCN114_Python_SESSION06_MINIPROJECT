# Khởi tạo tồn kho
laptop_stock = 0
phone_stock = 0
tablet_stock = 0

while True:

    print("\n========== MENU ==========")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("0. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":

        print("\n===== BÁO CÁO TỒN KHO =====")

        print(f"Laptop : {laptop_stock}")
        print(f"Phone   : {phone_stock}")
        print(f"Tablet  : {tablet_stock}")

        print("\n===== BIỂU ĐỒ TỒN KHO =====")

        print(f"Laptop ({laptop_stock}): ", end="")
        for i in range(laptop_stock):
            print("*", end="")
        print()

        print(f"Phone ({phone_stock}): ", end="")
        for i in range(phone_stock):
            print("*", end="")
        print()

        print(f"Tablet ({tablet_stock}): ", end="")
        for i in range(tablet_stock):
            print("*", end="")
        print()

    # 2. NHẬP KHO
    elif choice == "2":

        print("\n===== NHẬP KHO =====")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn mặt hàng: ")

        while True:
            quantity = int(input("Nhập số lượng cần thêm: "))

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break

        if product == "1":
            laptop_stock += quantity
            print("Đã nhập Laptop thành công!")

        elif product == "2":
            phone_stock += quantity
            print("Đã nhập Phone thành công!")

        elif product == "3":
            tablet_stock += quantity
            print("Đã nhập Tablet thành công!")

        else:
            print("Mặt hàng không hợp lệ!")

    # 3. XUẤT KHO
    elif choice == "3":

        print("\n===== XUẤT KHO =====")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn mặt hàng: ")

        # Kiểm tra số lượng hợp lệ
        while True:
            quantity = int(input("Nhập số lượng cần xuất: "))

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break

        # Laptop
        if product == "1":

            if quantity > laptop_stock:
                print("Không đủ hàng!")
            else:
                laptop_stock -= quantity
                print("Xuất Laptop thành công!")

        # Phone
        elif product == "2":

            if quantity > phone_stock:
                print("Không đủ hàng!")
            else:
                phone_stock -= quantity
                print("Xuất Phone thành công!")

        # Tablet
        elif product == "3":

            if quantity > tablet_stock:
                print("Không đủ hàng!")
            else:
                tablet_stock -= quantity
                print("Xuất Tablet thành công!")

        else:
            print("Mặt hàng không hợp lệ!")

    # 4. CẢNH BÁO TỒN KHO THẤP
    elif choice == "4":

        print("\n===== CẢNH BÁO TỒN KHO =====")

        if laptop_stock < 10:
            print(f"[CẢNH BÁO] Laptop sắp hết (Chỉ còn {laptop_stock} sản phẩm)")

        if phone_stock < 10:
            print(f"[CẢNH BÁO] Phone sắp hết (Chỉ còn {phone_stock} sản phẩm)")

        if tablet_stock < 10:
            print(f"[CẢNH BÁO] Tablet sắp hết (Chỉ còn {tablet_stock} sản phẩm)")

    # 0. THOÁT
    elif choice == "0":

        print("Đang thoát chương trình...")
        break

    # NHẬP SAI MENU
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")