x = 100
y = 50
z = 30

print('--- AND Operator ---')
print(x > y and x > z)
print(x < y and x < z)
print(x > y and x < z)
print(x < y and x > z)

print('--- OR Operator ---')
x = 100
y = 50
z = 30
print(x > y or x > z) # True
print(x < y or x < z) # False
print(x > y or x < z) # True
print(x < y or x > z) # True

print('--- NOT Operator ---')
x = 100
y = 50
z = 30
print(not(x>y))
print(not(x<y))
print(not(x < y or x > z))
print(not(x < y) or not(x > z))
print(not(not(x < y) or not(x > z)))