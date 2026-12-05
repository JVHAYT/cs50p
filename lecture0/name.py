def main():
    input_name = input("What is your full name? ").strip().title()
    splitted_name = input_name.split()
    print("Name", splitted_name[0])
    print("Surname", splitted_name[-1])
    print("Hello " + input_name + "!")
    print("Hello ", input_name, "!", sep="")
    print(f"Hello, {input_name}")
main()
