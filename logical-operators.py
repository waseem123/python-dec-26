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

print('--- Mixed Operators ---')
a = 25
b = 29
c = 88
print(a>b and a>c or c>b) # False and false or True
print((a>b and a>c) or c>b) # (False and false) or True
print(a>b and (a>c or c>b)) # False and (false or True)
print(not(a>b and a>c) or c>b) # not(False and false) or True
print(a>b and not(a>c or c>b)) # False and not(false or True)
print(not(a>b) and not(a>c) or not(c>b)) # True and True or False