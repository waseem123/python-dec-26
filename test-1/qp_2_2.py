units = int(input('ENTER NUMBER OF UNITS CONSUMED - '))

if units>200:
    high = units-200
    med = 100
    low = 100
    total_bill = (high*10) + (med*7) + (low*5)

elif units>100:
    high = units-100
    low = 100
    total_bill = (high*10) + (low*5)

else:
    total_bill = units * 5

print(f'Energy Bill - {total_bill}')