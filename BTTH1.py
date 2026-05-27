total_bill = int(input("Nhập vào tổng số tiền ban đầu: "))
if total_bill > 500000:
    discount_amount = int(total_bill *0.1)
else:
    discount_amount = 0
final_amount = total_bill - discount_amount
print(f"Số tiền giảm giá:{discount_amount:,}VND")
print(f"Số tiền thực tế khách phải trả:{final_amount:,}VND")