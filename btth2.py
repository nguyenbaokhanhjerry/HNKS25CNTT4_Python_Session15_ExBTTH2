# Phân tích và thiết kế
# Biến Global
# atm_vault_balance = 50000000
# user_account_balance = 10000000
# atm_vault_balance
# Lưu số tiền mặt hiện có trong ATM.
# Được cập nhật trong:
# deposit_money()
# execute_withdrawal()
# user_account_balance
# Lưu số dư tài khoản khách hàng.
# Được cập nhật trong:
# deposit_money()
# execute_withdrawal()
# Biến Local
# deposit_money()
# amount
# check_withdrawal_rules()
# amount
# fee
# total_deduction
# execute_withdrawal()
# total_deduction
# amount_to_dispense
# fee
# Khi nào dùng Arguments?
# Các dữ liệu người dùng nhập vào:
# amount
# total_deduction
# amount_to_dispense
# được truyền vào hàm thông qua tham số để tái sử dụng và dễ kiểm thử.
# Khi nào dùng Global?
# Khi cần thay đổi trạng thái chung của hệ thống:
# atm_vault_balance
# user_account_balance
# thì dùng từ khóa:
# global
# để cập nhật giá trị


atm_vault_balance = 50000000
user_account_balance = 10000000
def display_balances():
    """
    Hiển thị số dư tài khoản và số tiền mặt trong ATM.
    """
    print("=== SỐ DƯ TÀI KHOẢN ===")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")
def deposit_money(amount):
    """
    Nạp tiền vào tài khoản
    Parameters:
        amount (int): Số tiền muốn nạp
    Returns:
        bool: True nếu nạp thành công
    """
    global user_account_balance
    global atm_vault_balance
    user_account_balance += amount
    atm_vault_balance += amount
    return True
def check_withdrawal_rules(amount):
    """
    Kiểm tra điều kiện rút tiền
    Parameters:
        amount (int): Số tiền cần rút
    Returns:
        tuple:
        - status
        - total_deduction
        - fee
    """
    fee = 1100
    total_deduction = amount + fee
    if amount % 50000 != 0:
        return "INVALID_AMOUNT", 0, fee
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS", total_deduction, fee
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH", total_deduction, fee
    return "OK", total_deduction, fee
def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Thực hiện giao dịch rút tiền
    Parameters:
        total_deduction (int): Tổng tiền bị trừ
        amount_to_dispense (int): Tiền ATM trả ra
    """
    global user_account_balance
    global atm_vault_balance
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    fee = total_deduction - amount_to_dispense
    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: {fee:,} VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(
        f"Số dư tài khoản còn lại: "
        f"{user_account_balance:,} VND."
    )
def main():
    """
    Hàm điều khiển menu chính của ATM
    """
    while True:
        print("============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        choice = input("Vui lòng chọn giao dịch (1-4): ").strip()
        match choice:
            case "1":
                display_balances()
            case "2":
                print("=== NẠP TIỀN ===")
                amount = input("Nhập số tiền muốn nạp: ").strip()
                if not amount.isdigit():
                    print("Số tiền không hợp lệ")
                    continue
                amount = int(amount)
                if amount <= 0:
                    print("Số tiền không hợp lệ")
                    continue
                if deposit_money(amount):
                    print(
                        f"Giao dịch thành công! "
                        f"Số dư tài khoản hiện tại: "
                        f"{user_account_balance:,} VND."
                    )
            case "3":
                print("=== RÚT TIỀN ===")
                amount = input("Nhập số tiền cần rút: ").strip()
                if not amount.isdigit():
                    print("Số tiền không hợp lệ")
                    continue
                amount = int(amount)
                if amount <= 0:
                    print("Số tiền không hợp lệ")
                    continue
                status, total_deduction, fee = (
                    check_withdrawal_rules(amount)
                )
                if status == "INVALID_AMOUNT":
                    print("Số tiền rút phải là bội số của 50,000")
                elif status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: " "Số dư tài khoản không đủ.")
                elif status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: ""Máy ATM không đủ tiền mặt để phục vụ.")
                else:
                    execute_withdrawal(
                        total_deduction,
                        amount
                    )
            case "4":
                print("Cảm ơn quý khách đã sử dụng dịch vụ!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()