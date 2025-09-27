# from random import randint

# def letter():
#     letters = ["a", "i", "l", "n", "o", "r", "s", "t"]
#     msg = ""
#     for _ in range(5):
#         index = randint(0, len(letters) - 1)
#         letter = letters.pop(index)
#         msg += letter
#     return (msg)

# print(letter())

# ------------------------------------------------------------------------------------
# Correction 1

# from random import randint

# def random_word():
#     letters = ["a", "i", "l", "n", "o", "r", "s", "t"]
#     word = ""
#     while len(word) != 5:
#         index = randint(0, len(letters)-1)
#         if letters[index] not in word:
#             word += letters[index]
#     return word

# print(random_word())

# ------------------------------------------------------------------------------------

# from random import randint

# def letter():
#     letters = ["a", "i", "l", "n", "o", "r", "s", "t"]
#     msg = ""
#     n = input("Vuillez rentrez un nombre entre 1 et 8: ")
#     for _ in range(int(n)):
#         index = randint(0, len(letters) - 1)
#         letter = letters.pop(index)
#         msg += letter
#     return (msg)

# print(letter())

# ------------------------------------------------------------------------------------
# Correction 2

# from random import randint

# def random_word(length):
#     letters = ["a", "i", "l", "n", "o", "r", "s", "t"]
#     word = ""
#     while len(word) != length:
#         index = randint(0, len(letters)-1)
#         if letters[index] not in word:
#             word += letters[index]
#     return word

# print(random_word(3))
# print(random_word(7))

# ------------------------------------------------------------------------------------

# from random import randint

# def letter():
#     letter = input("Entrez une lettre ou stop pour arreter: ")
#     letters = []
#     while letter != "stop":
#         if letter != "":
#             letters.append(letter)
#         letter = input("Entrez une lettre ou stop pour arreter: ")
#     num = len(letters)
#     msg = ""
#     n = int(input(f"Vuillez rentrez un nombre entre 1 et {num}: "))
#     while n > int(num) or n < int(1):
#         n = int(input(f"Erreur! Vuillez rentrez un nombre entre 1 et {num}: "))
#     for _ in range(int(n)):
#         index = randint(0, len(letters) - 1)
#         letter = letters.pop(index)
#         msg += letter
#     return (msg)

# print(letter())

# ------------------------------------------------------------------------------------
# Correction 3

# from random import randint

# def random_word(length, letters):
#     word = ""
#     while len(word) != length:
#         index = randint(0, len(letters)-1)
#         if letters[index] not in word:
#             word += letters[index]
#     return word

# print(random_word(3, ["a", "b", "c", "d", "e"]))
# print(random_word(7, ["a", "z", "e", "r", "t", "y", "u"]))
