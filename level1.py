total_bill = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if total_bill >= 500000:
    discount_amount = total_bill * 0.1  # Giảm 10%
else:
    discount_amount = 0  # Không giảm giá

final_amount = total_bill - discount_amount

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {int(discount_amount)} VND")
print(f"Tổng tiền khách phải trả: {int(final_amount)} VND")