x = int(input('Enter first number : '))
y = int(input('Enter second number : '))
z = int(input('Enter third number : '))

if x>y and x>z:
    print(f'{x} IS LARGER THAN {y} AND {z}')
elif y>x and y>z:
    print(f'{y} IS LARGER THAN {x} AND {z}')
elif z>x and z>y:
    print(f'{z} IS LARGER THAN {x} AND {y}')
else:
    print(f'Values are equal')