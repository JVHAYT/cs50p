def calculation(x, y, z):
    if y == "+":
        return x + z
    elif y == "-":
        return x - z
    elif y == "*":
        return x * z
    elif y == "/":
        if z == 0:
            return "Not dividable"
        return x / z
def main():
    expression = input("Expression: ")
    x, y, z = expression.split()
    print(calculation(float(x), y, float(z)))
main()
