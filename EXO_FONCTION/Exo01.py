# word = input("Veuillez rentrer un mot: ")
# reversed_word = ""

# for letter in word:
#     reversed_word = letter + reversed_word

# print(reversed_word)

# ------------------------------------------------------------------------------------

word = input("Veuillez rentrer un mot: ")

def reversing_word():
    reversed_word = ""
    for letter in word:
        reversed_word = letter + reversed_word
    return reversed_word

print(reversing_word())