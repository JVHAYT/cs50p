def main():
    total = 50
    while True:
        print("Amount Due:", total)
        coin_amount = int(input("Insert a coin: "))
        if coin_amount == 25 or coin_amount == 10 or coin_amount == 5:
            total = total - coin_amount
            if total <= 0:
                print("Change Owed: " + str(-total))
                break

main()
