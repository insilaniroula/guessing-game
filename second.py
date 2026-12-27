#take price of three product input eg(22.5,45.4,33.5)
#assaignment operator
#a = 4 + 2
# make a mini calculator.
a = float(input("Enter first number:"))
b = float (input("Enter second number:"))
op = (input("Enter operator(+,-,*,/,**)"))
if op == '+':
     print(a + b)
elif op == '-':
    print(a-b)
elif op == '*':
    print(a*b)
elif op == '/':
    print(a/b)
elif op == '**':
     print(a**b)
else:
    print("INVALID OPERATOR")
