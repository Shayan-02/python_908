num1 = int(input("enter num1: "))
op = input("enter an operator(+ - * /): ")
num2 = int(input("enter num2: "))

sum_numbers = num1 + num2
sub_numbers = num1 - num2
mul_numbers = num1 * num2
div_numbers = num1 / num2

if op == "+":
    print(f"{num1} + {num2} = {sum_numbers}")
elif op == "-":
    print(f"{num1} - {num2} = {sub_numbers}")
elif op == "*":
    print(f"{num1} * {num2} = {mul_numbers}")
elif op == "/":
    print(f"{num1} / {num2} = {div_numbers}")