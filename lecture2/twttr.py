def main():
    word = input("Input: ")
    print("Output:", changed(word))


def changed(word):
    final_word = ""
    vowels = ["a", "o", "e", "i", "u"]
    for letter in word:
        if letter.lower() not in vowels:
            final_word += letter
    return final_word
main()
