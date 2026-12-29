emp_name = input('Enter employee name: ')
emp_ID = input('Enter employee ID  : ')
emp_salary = int(input('Enter basic salary : '))
emp_department = input('Enter department   : ')

HRA = emp_salary * 0.2
DA = emp_salary * 0.1
GROSS = emp_salary + HRA + DA

print(f'Employee Name : {emp_name}')
print(f'Employee ID   : {emp_ID}')
print(f'Department    : {emp_department}')
print(f'Basic Salary  : {emp_salary}')
print(f'HRA           : {HRA}')
print(f'DA            : {DA}')
print(f'Gross Salary  : {GROSS}')