class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.__account_number = account_number
        self.__account_name = BankAccount.format_account_name(account_name)
        self.__balance = 0

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            return False

        cls.transaction_fee = new_fee
        return True

    @staticmethod
    def validate_account_number(account_number):
        return (
            isinstance(account_number, str)
            and account_number.isdigit()
            and len(account_number) == 10
        )

    @staticmethod
    def format_account_name(account_name):
        return " ".join(account_name.split()).upper()

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, name):
        if not name.strip():
            print("Tên tài khoản không được để trống")
            return

        self.__account_name = BankAccount.format_account_name(name)

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        total = amount + BankAccount.transaction_fee

        if self.__balance < total:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False

        self.__balance -= total
        return True

    def display_info(self):
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.__account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def show_menu():
    print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
    print("1. Mở tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Giao dịch Nạp / Rút tiền")
    print("4. Cập nhật Tên chủ tài khoản")
    print("5. Đổi phí giao dịch hệ thống")
    print("6. Thoát chương trình")
    print("==========================================")


current_account = None

while True:
    show_menu()

    choice = input("Chọn chức năng (1-6): ")

    match choice:
        case "1":
            print("\n--- MỞ TÀI KHOẢN MỚI ---")

            while True:
                account_number = input(
                    "Nhập số tài khoản 10 chữ số: "
                )

                if BankAccount.validate_account_number(
                    account_number
                ):
                    break

                print("Số tài khoản không hợp lệ!")
                print("Số tài khoản phải gồm đúng 10 chữ số.")

            account_name = input(
                "Nhập tên chủ tài khoản: "
            )

            current_account = BankAccount(
                account_number,
                account_name
            )

            print("Mở tài khoản thành công!")
            print(
                f"Số tài khoản: {account_number}"
            )
            print(
                f"Tên chủ tài khoản: {current_account.account_name}"
            )

        case "2":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print(
                    "Vui lòng mở tài khoản ở Chức năng 1 trước."
                )
            else:
                print("\n--- THÔNG TIN TÀI KHOẢN ---")
                current_account.display_info()

        case "3":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                continue

            print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
            print("1. Nạp tiền")
            print("2. Rút tiền")

            transaction_choice = input(
                "Chọn loại giao dịch (1-2): "
            )

            amount = int(
                input("Nhập số tiền giao dịch: ")
            )

            if transaction_choice == "1":
                if current_account.deposit(amount):
                    print(
                        f"Nạp tiền thành công: +{amount:,} VND"
                    )
                    print(
                        f"Số dư mới: {current_account.balance:,} VND"
                    )

            elif transaction_choice == "2":
                if current_account.withdraw(amount):
                    print(
                        f"Rút tiền thành công: -{amount:,} VND"
                    )
                    print(
                        f"Phí giao dịch: {BankAccount.transaction_fee:,} VND"
                    )
                    print(
                        f"Số dư mới: {current_account.balance:,} VND"
                    )

        case "4":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                continue

            print(
                "\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---"
            )

            new_name = input("Nhập tên mới: ")

            old_name = current_account.account_name

            current_account.account_name = new_name

            if old_name != current_account.account_name:
                print(
                    f"Cập nhật thành công. Tên mới: {current_account.account_name}"
                )

        case "5":
            print(
                "\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---"
            )

            print(
                f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND"
            )

            new_fee = int(
                input("Nhập phí giao dịch mới: ")
            )

            if BankAccount.update_transaction_fee(
                new_fee
            ):
                print(
                    f"Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,} VND"
                )

        case "6":
            print(
                "Cảm ơn bạn đã sử dụng Vietcombank Digibank!"
            )
            break

        case _:
            print("Lựa chọn không hợp lệ")