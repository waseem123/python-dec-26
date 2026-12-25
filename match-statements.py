print('WELCOME TO Ajinkya Restaurant')

print('1. Idli - Rs. 40')
print('2. Dosa - Rs. 80')
print('3. Samosa - Rs. 20')
print('4. Tea - Rs. 20')
print('5. Coffee - Rs. 30')
choice = int(input('ENTER YOUR DISH NO - '))

match choice:
    case 1:
        quantity = int(input('ENTER THE QUANTITY OF IDLIs - '))
        bill = quantity * 40
        print(f'YOUR BILL FOR {quantity} IDLIs IS RS. {bill}')

    
    case 2:
        quantity = int(input('ENTER THE QUANTITY OF DOSAs - '))
        bill = quantity * 80
        print(f'YOUR BILL FOR {quantity} DOSas IS RS. {bill}')

    
    case 3:
        quantity = int(input('ENTER THE QUANTITY OF SAMOSAs - '))
        bill = quantity * 20
        print(f'YOUR BILL FOR {quantity} SAMOSAs IS RS. {bill}')
        
    case 4:
        quantity = int(input('ENTER THE QUANTITY OF TEAs - '))
        bill = quantity * 20
        print(f'YOUR BILL FOR {quantity} TEAs IS RS. {bill}')

    case 5:
        quantity = int(input('ENTER THE QUANTITY OF COFFEEs - '))
        bill = quantity * 30
        print(f'YOUR BILL FOR {quantity} COFFEEs IS RS. {bill}')

    case _:
        print(f'YOU HAVE SELECTED THE WRONG OPTION. PLEASE SELECT FROM 1 TO 5.')


print('THANKS! VISIT AGAIN.')    