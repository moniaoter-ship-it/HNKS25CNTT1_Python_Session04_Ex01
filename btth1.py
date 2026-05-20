total = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

# Kiểm tra giảm giá
if total >= 500000:
    discount = total * 0.1
else:
    discount = 0

# Tính số tiền trả
pay = total - discount

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print("Số tiền được giảm giá:", int(discount), "VND")
print("Tổng tiền khách phải trả:", int(pay), "VND")