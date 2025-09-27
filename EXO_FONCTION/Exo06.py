# def sans_voyelles(word):
#     voyelles = "aeiouyAEIOUY"
#     reponse = ""
#     for element in word:
#         if element not in voyelles:
#             reponse += element
#     return reponse

# word = input("Veuillez rentrez un mot: ")
# print(sans_voyelles(word))

# --------------------------------------------------------
# Correction

def remove_vowels(word):
    VOWELS = ["a", "e", "i", "o", "u", "y", "A", "E", "I", "O", "U", "Y"]
    new_word = ""
    for letter in word:
        if letter not in VOWELS:
            new_word += letter
    return new_word

print(f"Test --> {remove_vowels("test")}")
print(f"Test --> {remove_vowels("oui")}")
print(f"Test --> {remove_vowels("abricot")}")