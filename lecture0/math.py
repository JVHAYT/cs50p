def number_ops(first, second):
    sum = first + second
    minus = first - second
    divide = first / second
    multiply = first * second
    return sum, minus, divide, multiply

def main():
    input_first = float(input("Enter a number: "))
    input_second = float(input("Enter another number: "))
    sum, minus, divide, multiply = number_ops(input_first, input_second)
    print(f"Sum: {sum:.02f}")
    print(f"Minus: {minus:.02f}")
    print(f"Divide: {divide:.02f}")
    print(f"Multiply: {multiply:.02f}")
main()