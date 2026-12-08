def main():
    camelCase = input("camelCase: ")
    print("snake_case:", snake_case(camelCase))

def snake_case(camel_case):
    final_word = ""
    for letter in camel_case:
        if letter.isupper():
            final_word += "_" + letter.lower()
        else:
            final_word += letter
    return final_word
main()
