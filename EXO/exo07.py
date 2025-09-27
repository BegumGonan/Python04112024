un = input("Donnez moi un chiffre entre 1 et 10: ")
un = int(un)

while (un > 10) or (un < 0):
    un = input("Donnez moi un chiffre ENTRE 1 et 10: ")
    un = int(un)