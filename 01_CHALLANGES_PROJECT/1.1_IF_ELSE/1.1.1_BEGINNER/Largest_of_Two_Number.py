# Largest of Two – Input two numbers, print the bigger one.

num1 = float(input('Enter your first number:'))
num2 = float(input('Enter your second number:'))

if num1>num2:
    print(num1,'is the largest number')
elif num1<num2:
    print(num2,'is the largest number')
else:
    print('Both numbers are equal')