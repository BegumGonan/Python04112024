# print("Hello world!")

# -------------------------------------------------------------------------------------

# name = input("Quel est ton prénom? ")
# print("Bonjour " + name)

# -------------------------------------------------------------------------------------

# nombre = input("Donne un nombre de 1 à 10: ")
# nombre = int(nombre)
# print("Nombre récupéré: " + str(nombre))

# -------------------------------------------------------------------------------------

# age = 18
# available_to_if3 = age >= 18
# print(available_to_if3)

# -------------------------------------------------------------------------------------

# mdp = input("Entrez le mot de passe: ")

# if mdp == "Pyth0n":
#     print("Code valide.")
# else:
#     print("Code erroné.")

# -------------------------------------------------------------------------------------

# from random import randint

# rn = randint(1, 10)
# # print(rn)
# un = input("Donnez moi un chiffre entre 1 et 10: ")
# un = int(un)
# tentative = 1

# while (rn != un) and (tentative < 3):
#     if un < rn:
#         print("Votre chiffre est trop petit.")
#     else:
#         print("Votre chiffre est trop grand.")

#     un = input("Donnez moi un chiffre entre 1 et 10: ")
#     un = int(un)
#     tentative = tentative + 1

# if (rn == un):
#     print("BRAVO! Vous avez gagner avec " + str(tentative) + " tentative(s)")
# else:
#     print("Vous avez perdue. La bonne réponse était: " + str(rn))

# -------------------------------------------------------------------------------------

# from random import randint

# liste = ["Harry", "Ron", "Hermione", "Draco", "Sirius", "Lupin", "Bellatrix", "Snape"]
# num = randint(0, len(liste)-1)
# print(liste)
# print(num)
# print(liste[num])

# -------------------------------------------------------------------------------------

#liste = ["Harry", "Ron", "Hermione", "Draco", "Sirius", "Lupin"]
#print(liste)
#num = input("Entrez un numero entre 0 et " + str(len(liste)-1) + ": ")
#num = int(num)
#while num > int(len(liste)-1) or num < int(len(liste)-1):
#    num = input("ERREUR! Entrez un numero entre 0 et " + str(len(liste)-1) + ": ")
#    num = int(num)
#print(liste[:int(num)])
#print(liste[int(num):])

# ------------------------------------------------------------------------------------

#liste = []
#stop = "stop"
#word = input("Veuillez saisir un mot: ")

#while word != stop:
#    liste.append(word)
#    word = input("Veuillez saisir un mot: ")

#print(liste)

# ------------------------------------------------------------------------------------

#liste = []
#STOP = "stop"
#word = input("Veuillez saisir un mot: ")
#number = input("Veuillez saisir un index: ")

#while word != STOP:
#    liste.insert(int(number), word)
#    word = input("Veuillez saisir un mot: ")
#    if word != STOP:
#        number = input("Veuillez saisir un index: ")

#print(liste)

# ------------------------------------------------------------------------------------

#liste = [1, 2, 3, 4, 5, 1, 2, 3, 4, 5]
#print(liste)
#remove = int(input("Vuillez saisir le nombre a enlevez: "))
#liste.remove(remove)
#print(liste)

# ------------------------------------------------------------------------------------

#liste = [1, 2, 3, 4, 5]
#print(liste)

#while len(liste) > 0:
#    removed = liste.pop(0)
#    print(removed)
#    print(liste)

# ------------------------------------------------------------------------------------

# from random import randint

# letters = ["a", "b", "c", "d", "e", "f"]
# code = []

# while len(code) < 4:
#     index = randint(0, len(letters) - 1)
#     letter = letters.pop(index)
#     code.append(letter)

# print(code)

# ------------------------------------------------------------------------------------

# chiffre = range(10, 0, -1)
# my_list = list(chiffre)
# print(my_list)

# ------------------------------------------------------------------------------------

# print(list(range(10)))

# ------------------------------------------------------------------------------------

# from random import randint

# nu = int(input("Entrez un nombre: "))
# ng = randint(1, 20)

# sum = nu + ng
# print(str(nu) + " + " + str(ng) + " = " + str(sum))

# ------------------------------------------------------------------------------------

# from random import randint

# nu = int(input("Entrez un nombre: "))
# nr = randint(1, 20)

# if nu >= nr:
#     print("Success! Nombre aléatoire: " + str(nr))
# else:
#     print("Failure... Nombre aléatoire: " + str(nr))

# ------------------------------------------------------------------------------------

# from random import randint

# un = int(input("Entrez un nombre entre 1 et 5: "))
# nr = randint(1, 5)

# while un < 1 or un > 5:
#     un = int(input("Nombre invalide. Entrez un nombre entre 1 et 5: "))

# dif = un - nr

# print(str(nr) + " (" + str(dif) + ")")

# ------------------------------------------------------------------------------------

# word = input("Entrez un mot ou stop pour arreter: ")
# wlist = []

# while word != "stop":
#     if word != "" and word[0] == "p":
#         wlist.append(word)
#     word = input("Entrez un mot ou stop pour arreter: ")

# print(wlist)

# ------------------------------------------------------------------------------------

# flist = [2, 3, 5, 7, 11, 13, 17, 19, 23]
# slist = []

# print(f"Avant: \nPremière liste : {flist} \nDeuxiéme liste: {slist}")

# for index in range(len(flist)):
#     removed = flist.pop()
#     slist.append(removed)
# print(f"Après: \nPremière liste : {flist} \nDeuxiéme liste: {slist}")

# ------------------------------------------------------------------------------------

# grid = [
#     ["a", "b", "c"],
#     ["d", "e", "f"],
#     ["g", "h", "i"]
# ]

# print(grid[2])
# print(grid[2][2])

# ------------------------------------------------------------------------------------

# grid = [
#     ["a", "b", "c"],
#     ["d", "e", "f"],
#     ["g", "h", "i"],
#     ["j", "k", "l"]
# ]

# for line in range(len(grid)):
#     print(grid[line])

# OU

# for line in grid:
#     print(line)

# OU

# for line in range(len(grid)):
#     msg = ""
#     for colomn in range(len(grid[line])):
#         msg += grid[line][colomn] + " "
#     print(msg)

# ------------------------------------------------------------------------------------

# grid = [
#     [1, 2, 3, 4],
#     [5, 6, 7, 8],
#     [9, 10, 11, 12]
# ]

# for line in range(len(grid)):
#     msg = ""
#     for colomn in range(len(grid[line])):
#         msg += str(grid[line][colomn]/2) + "  "
#     print(msg)

# ------------------------------------------------------------------------------------

# from random import randint

# def salutation():
#     words = ["Hello", "Ola", "Bonjour", "Ciao"]
#     index = randint(0, len(words) - 1)
#     print(words[index])

# for _ in range(100):
#     salutation()

# ------------------------------------------------------------------------------------

# from random import randint

# def letter():
#     letters = ["a", "b", "c", "d", "e"]
#     index = randint(0, len(letters) - 1)
#     return (letters[index])

# word = ""

# for _ in range(5):
#     word += letter()

# print(word)