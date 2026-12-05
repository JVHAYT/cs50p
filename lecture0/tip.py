def bill(sum, tip):
    tip_amount = sum * (tip / 100)
    return sum + tip_amount
def main():
    sum_2 = float(input("Enter sum: "))
    tip_2 = float(input("Enter tip: "))
    print(f"Total amount: {bill(sum_2, tip_2):.2f}")

main()