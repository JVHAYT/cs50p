def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    return (
        correct_length(s)
        and starts_with_two_letters(s)
        and only_letters_and_digits(s)
        and numbers_at_end(s)
    )


def correct_length(s):
    return 2 <= len(s) <= 6


def starts_with_two_letters(s):
    return s[:2].isalpha()


def only_letters_and_digits(s):
    return s.isalnum()


def numbers_at_end(s):
    found_digit = False
    for letter in s:
        if letter.isdigit():
            if not found_digit and letter == "0":
                return False
            found_digit = True
        elif found_digit:
            return False
    return True


if __name__ == "__main__":
    main()
