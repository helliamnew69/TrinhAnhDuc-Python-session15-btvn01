inventory_stock = 100
total_revenue = 0.0


def add_stock(amount):
    """
    Them hang vao kho.

    Parameters:
        amount (int): So luong hang muon them.

    Returns:
        None
    """
    global inventory_stock

    inventory_stock += amount

    print(f"Da nhap thanh cong {amount} san pham.")
    print(f"Ton kho hien tai: {inventory_stock}")


def process_sale(quantity):
    """
    Kiem tra ton kho truoc khi ban.

    Parameters:
        quantity (int): So luong khach muon mua.

    Returns:
        bool:
            True neu du hang.
            False neu khong du hang.
    """
    if quantity > inventory_stock:
        print(
            f"Loi: Khong du hang trong kho. "
            f"Ton kho hien tai chi con {inventory_stock}."
        )
        return False

    return True


def calculate_final_price(quantity, price):
    """
    Tinh tong tien hoa don sau giam gia va VAT.

    Parameters:
        quantity (int): So luong mua.
        price (float): Don gia.

    Returns:
        float: Tong tien cuoi cung.
    """

    subtotal = quantity * price

    discount = 0

    if subtotal >= 1000:
        discount = subtotal * 0.10

    after_discount = subtotal - discount

    vat = after_discount * 0.08

    final_total = after_discount + vat

    return final_total


def print_report():
    """
    In bao cao kinh doanh hien tai.

    Hien thi:
    - So luong ton kho.
    - Tong doanh thu.
    """

    print("\n--- BAO CAO KINH DOANH ---")
    print(f"Ton kho hien tai: {inventory_stock} san pham")
    print(f"Tong doanh thu: ${total_revenue:.2f}")


def main():
    global inventory_stock
    global total_revenue

    while True:

        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhap them hang vao kho")
        print("2. Ban hang (Tinh toan hoa don)")
        print("3. Xem bao cao tong quan")
        print("4. Thoat chuong trinh")
        print("=================================================")

        choice = input("Chon chuc nang (1-4): ")

        match choice:

            case "1":
                print("\n--- NHAP HANG ---")

                try:
                    amount = int(input("Nhap so luong san pham muon them: "))

                    if amount <= 0:
                        print("Du lieu nhap vao phai lon hon 0.")
                        continue

                    add_stock(amount)

                except ValueError:
                    print("Vui long nhap so hop le!")

            case "2":
                print("\n--- BAN HANG ---")

                try:
                    quantity = int(input("Nhap so luong mua: "))
                    price = float(input("Nhap don gia ($): "))

                    if quantity <= 0 or price <= 0:
                        print("Du lieu nhap vao phai lon hon 0.")
                        continue

                    if not process_sale(quantity):
                        continue

                    subtotal = quantity * price

                    discount = 0

                    if subtotal >= 1000:
                        discount = subtotal * 0.10

                    after_discount = subtotal - discount
                    vat = after_discount * 0.08

                    final_total = calculate_final_price(
                        quantity,
                        price
                    )

                    inventory_stock -= quantity
                    total_revenue += final_total

                    print("\n-> Hoa don chi tiet:")
                    print(f"So luong: {quantity}")
                    print(f"Don gia: ${price}")

                    print(f"Tam tinh: ${subtotal}")

                    print(f"Giam gia (10%): ${discount}")

                    print(f"Thue VAT (8%): ${vat}")

                    print(f"Tong thanh toan: ${final_total}")

                    print("Da ban thanh cong!")

                except ValueError:
                    print("Vui long nhap dung dinh dang so!")

            case "3":
                print_report()

            case "4":
                print("Da luu du lieu. Tam biet!")
                break

            case _:
                print("Lua chon khong hop le!")


if __name__ == "__main__":
    main()