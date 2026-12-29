bill = int(input('ENTER total bill amount : '))
discount = 0
if bill >= 5000:
    discount = bill * (20/100)
elif bill >= 3000:
    discount = bill * (15/100)
elif bill >= 1000:
    discount = bill * (10/100)
else:
    discount = 0

print(f'Original Bill : {bill}')
print(f'Discount      : {discount}')
print(f'Final Payable Bill : {bill - discount}')

