def calculation(char, a, b):
    if b == 0 and char == '/':
        return "Error: Division by zero"
    if char == '+':
        return a + b
    elif char == '-':
        return a - b
    elif char == '*':
        return a * b
    elif char == '/':
        return a / b
    else:
        return "Invalid operator"
def main():
    a = float(input("Enter number a: "))
    operator = input("Enter operator (+, -, *, /): ")
    b = float(input("Enter number b: "))
    print(calculation(operator, a, b))
main()