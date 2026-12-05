def compare(a, b):
    if a > b:
        return "a is greater than b"
    elif a < b:
        return "a is less than b"
    else:
        return "a is equal to b"
def main():
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    print(compare(a, b))
main()