def to_fahrenheit(celsius):
    Fahrenheit = (celsius * 9/5) + 32
    return Fahrenheit
def main():
    celsius_2 = float(input("Enter temperature in Celsius: "))
    print(f"Temperature in Fahrenheit: {to_fahrenheit(celsius_2):.2f}")
main()
